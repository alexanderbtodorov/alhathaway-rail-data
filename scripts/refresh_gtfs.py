#!/usr/bin/env python3
"""Download, validate and publish licensed international GTFS feeds as immutable releases."""

import copy
import csv
import datetime as dt
import hashlib
import gzip
import zlib
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "manifest.json"
DIST = ROOT / "dist"
USER_AGENT = "AlHathaway-Rail-Data/1.0 (+https://alhathaway.net/trains/)"
# Standard and extended passenger-rail route classes. Metro/subway, monorail,
# aerial lift, funicular, tram and bus are excluded unless a source explicitly
# supplies an additional rail-only route type in its own manifest entry.
RAIL_TYPES = {2, *range(100, 118)}
REQUIRED = ("agency.txt", "stops.txt", "routes.txt", "trips.txt", "stop_times.txt")
MAX_DEFAULT = 100 * 1024 * 1024


def fetch_bytes(url, limit):
    request = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/zip, application/octet-stream, application/json, */*",
        "Accept-Encoding": "gzip, deflate",
    })
    with urllib.request.urlopen(request, timeout=600) as response:
        chunks, total = [], 0
        while True:
            chunk = response.read(1024 * 1024)
            if not chunk:
                break
            total += len(chunk)
            if total > limit:
                raise ValueError(f"Download exceeded configured limit ({limit} bytes)")
            chunks.append(chunk)
        payload = b"".join(chunks)
        encoding = (response.headers.get("Content-Encoding") or "").lower()
        if encoding == "gzip":
            payload = gzip.decompress(payload)
        elif encoding == "deflate":
            payload = zlib.decompress(payload)
        if len(payload) > limit:
            raise ValueError(f"Decompressed download exceeded configured limit ({limit} bytes)")
        return payload, response.geturl(), response.headers.get("Last-Modified")


def localized_text(value):
    """Return a usable string from CKAN multilingual metadata fields."""
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        for language in ("en", "de", "fr", "it"):
            candidate = value.get(language)
            if isinstance(candidate, str) and candidate.strip():
                return candidate
        for candidate in value.values():
            if isinstance(candidate, str) and candidate.strip():
                return candidate
        return ""
    return "" if value is None else str(value)


def resolve_url(dataset):
    source = dataset["source"]
    resolver = source.get("resolver")
    if resolver == "ckan_switching_gtfs":
        today_date = dt.datetime.now(dt.timezone.utc).date()
        today = today_date.isoformat()
        catalogues = source.get("catalogues", [])
        eligible = [item for item in catalogues if item.get("effective_from", "") <= today]
        upcoming = sorted(
            (item for item in catalogues if item.get("effective_from", "") > today),
            key=lambda item: item.get("effective_from", ""),
        )
        if eligible:
            selected = max(eligible, key=lambda item: item.get("effective_from", ""))
        elif upcoming:
            selected = upcoming[0]
        else:
            raise ValueError("No Swiss timetable catalogue is available for today's date or a future effective period")

        # Prefer the next officially published timetable shortly before the annual
        # changeover, rather than publishing an almost-expired feed for a few days.
        # The upcoming feed's own GTFS calendar is still validated below, including
        # its service start/end dates and minimum remaining service window.
        if upcoming:
            next_start = dt.date.fromisoformat(upcoming[0]["effective_from"])
            days_to_changeover = (next_start - today_date).days
            minimum_window = int(source.get("min_service_days", 0))
            if 0 <= days_to_changeover < minimum_window:
                selected = upcoming[0]
                print(
                    f"CH: selecting upcoming official timetable {selected.get('name')} "
                    f"{days_to_changeover} days before its effective date",
                    flush=True,
                )
        raw, catalogue_final_url, catalogue_last_modified = fetch_bytes(selected["catalogue_url"], 10 * 1024 * 1024)
        try:
            catalogue = json.loads(raw.decode("utf-8-sig"))
        except json.JSONDecodeError:
            html = raw.decode("utf-8-sig", errors="replace")
            marker = html.find("GTFS_FP")
            snippet = html[max(0, marker - 700):marker + 1400] if marker >= 0 else html[:1800]
            hrefs = re.findall(r"href=[\"']([^\"']+)[\"']", html, flags=re.I)
            candidates = [href for href in hrefs if ".zip" in href.lower() or "resource/" in href.lower()]
            print(f"CH: Swiss catalogue returned HTML at {catalogue_final_url}; last-modified={catalogue_last_modified}; candidate links={candidates[:20]!r}; snippet={snippet[:2200]!r}", flush=True)
            raise
        if not catalogue.get("success"):
            raise ValueError(f"Swiss CKAN metadata request failed for {selected.get('name', 'selected timetable')}")
        resources = catalogue.get("result", {}).get("resources", [])
        prefix = selected.get("name_prefix", "")
        candidates = []
        for item in resources:
            name = localized_text(item.get("name")) or localized_text(item.get("url"))
            match = re.search(re.escape(prefix) + r"(\d{8})\.zip$", name, re.I)
            url = item.get("url", "")
            if not match or not url.startswith("https://data.opentransportdata.swiss/"):
                continue
            date = match.group(1)
            size = item.get("size")
            if size and int(size) > int(source.get("max_download_bytes", MAX_DEFAULT)):
                continue
            candidates.append((date, str(item.get("last_modified") or item.get("created") or ""), url))
        if not candidates:
            raise ValueError(f"No Swiss GTFS resource found for {prefix}")
        candidates.sort(reverse=True)
        date, updated, url = candidates[0]
        source["selected_timetable"] = selected.get("name")
        source["selected_resource_date"] = date
        source["source_updated"] = updated or date
        return url, source["source_updated"]

    if resolver == "ckan_latest_gtfs":
        raw, _, _ = fetch_bytes(source["catalogue_url"], 10 * 1024 * 1024)
        catalogue = json.loads(raw.decode("utf-8"))
        if not catalogue.get("success"):
            raise ValueError("CKAN package metadata request failed")
        resources = catalogue.get("result", {}).get("resources", [])
        prefix = source.get("name_prefix", "")
        candidates = []
        for item in resources:
            name = localized_text(item.get("name")) or localized_text(item.get("url"))
            match = re.search(re.escape(prefix) + r"(\d{8})\.zip$", name, re.I)
            url = item.get("url", "")
            if not match or not url.startswith("https://data.opentransportdata.swiss/"):
                continue
            date = match.group(1)
            size = item.get("size")
            if size and int(size) > int(source.get("max_download_bytes", MAX_DEFAULT)):
                continue
            candidates.append((date, str(item.get("last_modified") or item.get("created") or ""), url))
        if not candidates:
            raise ValueError("No current Swiss GTFS resource found in CKAN metadata")
        candidates.sort(reverse=True)
        date, updated, url = candidates[0]
        source["source_updated"] = updated or date
        return url, source["source_updated"]

    if resolver == "samtrafiken_sverige2_archive":
        return resolve_sverige2_archive(source)
    if resolver != "data_public_lu_latest":
        url = source.get("download_url")
        if not url:
            raise ValueError("No download URL configured")
        return url, source.get("source_updated")
    raw, _, _ = fetch_bytes(source["catalogue_url"], 5 * 1024 * 1024)
    catalogue = json.loads(raw.decode("utf-8"))
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d")
    candidates = []
    for item in catalogue.get("resources", []):
        url = item.get("url", "")
        title = item.get("title", "") or urllib.parse.urlparse(url).path.rsplit("/", 1)[-1]
        match = re.search(r"gtfs-(\d{8})-(\d{8})\.zip$", title, re.I)
        if not match or not url.startswith("https://download.data.public.lu/"):
            continue
        start, end = match.groups()
        if end < today:
            continue
        size = item.get("filesize")
        if size and int(size) > int(source.get("max_download_bytes", MAX_DEFAULT)):
            continue
        candidates.append((start, str(item.get("created_at", "")), url, end))
    if not candidates:
        raise ValueError("No current Luxembourg GTFS archive found")
    candidates.sort(reverse=True)
    start, created, url, end = candidates[0]
    source["source_updated"] = created or start
    source["service_start"] = f"{start[:4]}-{start[4:6]}-{start[6:]}"
    source["service_end"] = f"{end[:4]}-{end[4:6]}-{end[6:]}"
    return url, source["source_updated"]


def resolve_sverige2_archive(source):
    base = "https://data.samtrafiken.se/trafiklab/gtfs-sverige-2/"
    today = dt.datetime.now(dt.timezone.utc).date()
    # The latest keyless file can be in the preceding month at rollover.
    max_age = dt.timedelta(days=14)
    lookback = today - max_age
    candidates = []
    for month in dict.fromkeys((today.strftime("%Y/%m"), lookback.strftime("%Y/%m"))):
        listing = f"{base}{month}/"
        try:
            html, final_url, _ = fetch_bytes(listing, 2 * 1024 * 1024)
        except urllib.error.HTTPError as error:
            if error.code == 404:
                continue
            raise
        if final_url != listing:
            raise ValueError("Unexpected redirect for the official Swedish GTFS archive index")
        for value in re.findall(rb'href="sweden-([0-9]{8})[.]zip"', html):
            date_code = value.decode("ascii")
            try:
                date = dt.datetime.strptime(date_code, "%Y%m%d").date()
            except ValueError:
                continue
            if lookback <= date <= today and date.strftime("%Y/%m") == month:
                candidates.append((date, f"{listing}sweden-{date_code}.zip"))
    if not candidates:
        raise ValueError("No current official Swedish GTFS archive found")
    date, url = max(candidates)
    source["source_updated"] = date.isoformat()
    return url, source["source_updated"]


def find_file(names, target):
    target = target.lower()
    for name in names:
        if name.lower().split("/")[-1] == target:
            return name
    return None


def read_csv_rows(zf, name, limit=None):
    with zf.open(name) as raw:
        wrapper = io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace", newline="")
        reader = csv.DictReader(wrapper)
        rows = []
        for row in reader:
            rows.append(row)
            if limit is not None and len(rows) >= limit:
                break
        return rows


def validate_gtfs(payload):
    with zipfile.ZipFile(io.BytesIO(payload)) as zf:
        bad = zf.testzip()
        if bad:
            raise ValueError(f"ZIP CRC check failed at {bad}")
        names = zf.namelist()
        files = {base: find_file(names, base) for base in REQUIRED}
        if any(value is None for value in files.values()):
            missing = [key for key, value in files.items() if value is None]
            raise ValueError("Missing required GTFS file(s): " + ", ".join(missing))
        calendar = find_file(names, "calendar.txt")
        calendar_dates = find_file(names, "calendar_dates.txt")
        if not calendar and not calendar_dates:
            raise ValueError("Missing calendar.txt and calendar_dates.txt")
        for key, filename in files.items():
            if zf.getinfo(filename).file_size <= 0:
                raise ValueError(f"Empty required GTFS file: {key}")
        routes = read_csv_rows(zf, files["routes.txt"])
        if not routes:
            raise ValueError("routes.txt has no data rows")
        rail_routes = 0
        for row in routes:
            try:
                route_type = int(float(row.get("route_type", "")))
            except (TypeError, ValueError):
                continue
            if route_type in RAIL_TYPES:
                rail_routes += 1
        if rail_routes == 0:
            raise ValueError("No standard or extended railway route_type found")
        for target in ("stops.txt", "trips.txt", "stop_times.txt", "agency.txt"):
            if not read_csv_rows(zf, files[target], limit=1):
                raise ValueError(f"{target} has no data rows")
        dates = []
        feed_info = find_file(names, "feed_info.txt")
        if feed_info:
            rows = read_csv_rows(zf, feed_info, limit=1)
            if rows:
                for key in ("feed_start_date", "feed_end_date"):
                    value = rows[0].get(key, "")
                    if re.fullmatch(r"\d{8}", value or ""):
                        dates.append(value)
        if calendar:
            for row in read_csv_rows(zf, calendar):
                for key in ("start_date", "end_date"):
                    value = row.get(key, "")
                    if re.fullmatch(r"\d{8}", value or ""):
                        dates.append(value)
        if calendar_dates:
            for row in read_csv_rows(zf, calendar_dates):
                value = row.get("date", "")
                if re.fullmatch(r"\d{8}", value or ""):
                    dates.append(value)
        service_start = min(dates) if dates else None
        service_end = max(dates) if dates else None
        return {
            "zip_entries": len(names),
            "route_count": len(routes),
            "rail_route_count": rail_routes,
            "service_start": f"{service_start[:4]}-{service_start[4:6]}-{service_start[6:]}" if service_start else None,
            "service_end": f"{service_end[:4]}-{service_end[4:6]}-{service_end[6:]}" if service_end else None,
        }


def run_gh(args, capture=False):
    return subprocess.run(
        ["gh", *args],
        cwd=ROOT,
        check=True,
        text=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
    )



def filter_rail_gtfs(payload, extra_rail_types=None, include_agency_ids=None,
                     include_agency_names=None, service_end_cap=None, service_start_floor=None):
    """Reduce a multimodal GTFS archive to rail-only data without holding stop_times in memory."""
    cutoff = dt.date.fromisoformat(service_end_cap).strftime("%Y%m%d") if service_end_cap else None
    floor = dt.date.fromisoformat(service_start_floor).strftime("%Y%m%d") if service_start_floor else None
    if floor and cutoff and floor > cutoff:
        raise ValueError("GTFS service start floor exceeds the configured end cap")
    with zipfile.ZipFile(io.BytesIO(payload)) as source_zip:
        names = source_zip.namelist()
        lookup = {name.lower().split("/")[-1]: name for name in names}
        required = ("agency.txt", "stops.txt", "routes.txt", "trips.txt", "stop_times.txt")
        if any(name not in lookup for name in required):
            raise ValueError("Cannot rail-filter source: missing core GTFS files")

        def read_rows(filename):
            with source_zip.open(lookup[filename]) as raw:
                return list(csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace", newline="")))

        routes = read_rows("routes.txt")
        agency_rows = read_rows("agency.txt")
        rail_types = set(RAIL_TYPES) | {int(value) for value in (extra_rail_types or [])}
        included_agencies = {str(value) for value in (include_agency_ids or [])}
        included_agency_names = {
            str(value).strip().casefold() for value in (include_agency_names or [])
        }
        if included_agency_names:
            included_agencies.update(
                row.get("agency_id")
                for row in agency_rows
                if row.get("agency_name", "").strip().casefold() in included_agency_names
                and row.get("agency_id")
            )
            if not included_agencies:
                raise ValueError(
                    "None of the configured agency names were found in agency.txt: "
                    + ", ".join(sorted(included_agency_names))
                )
        rail_routes = set()
        route_type_counts = {}
        for row in routes:
            if included_agencies and row.get("agency_id") not in included_agencies:
                continue
            try:
                route_type = int(float(row.get("route_type", "")))
            except (TypeError, ValueError):
                continue
            route_type_counts[str(route_type)] = route_type_counts.get(str(route_type), 0) + 1
            if route_type in rail_types and row.get("route_id"):
                rail_routes.add(row["route_id"])
        if not rail_routes:
            raise ValueError("Multimodal source contains no rail routes")

        DIST.mkdir(exist_ok=True)
        output = io.BytesIO()
        with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as target:
            # Write only rail routes.
            target.writestr("routes.txt", csv_text(routes, lambda row: row.get("route_id") in rail_routes))

            trip_ids, service_ids = set(), set()
            trip_count = 0
            with source_zip.open(lookup["trips.txt"]) as raw:
                reader = csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace", newline=""))
                if not reader.fieldnames:
                    raise ValueError("trips.txt has no header")
                with target.open("trips.txt", "w") as member:
                    text = io.TextIOWrapper(member, encoding="utf-8", newline="")
                    writer = csv.DictWriter(text, fieldnames=reader.fieldnames, lineterminator="\n")
                    writer.writeheader()
                    for row in reader:
                        if row.get("route_id") not in rail_routes:
                            continue
                        writer.writerow(row)
                        trip_ids.add(row.get("trip_id"))
                        service_ids.add(row.get("service_id"))
                        trip_count += 1
                    text.close()
            trip_ids.discard(None)
            service_ids.discard(None)
            if not trip_ids:
                raise ValueError("Rail filtering produced no trips")

            # First pass collects rail stop IDs; second pass writes the filtered stop_times.
            stop_ids = set()
            stop_time_count = 0
            with source_zip.open(lookup["stop_times.txt"]) as raw:
                reader = csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace", newline=""))
                for row in reader:
                    if row.get("trip_id") in trip_ids:
                        stop_ids.add(row.get("stop_id"))
                        stop_time_count += 1
            stop_ids.discard(None)
            if not stop_ids:
                raise ValueError("Rail filtering produced no stop times")

            all_stops = read_rows("stops.txt")
            stop_by_id = {row.get("stop_id"): row for row in all_stops}
            pending = list(stop_ids)
            while pending:
                row = stop_by_id.get(pending.pop())
                parent = row.get("parent_station") if row else None
                if parent and parent not in stop_ids:
                    stop_ids.add(parent)
                    pending.append(parent)
            stops = [row for row in all_stops if row.get("stop_id") in stop_ids]
            target.writestr("stops.txt", csv_text(stops))

            with source_zip.open(lookup["stop_times.txt"]) as raw:
                reader = csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace", newline=""))
                if not reader.fieldnames:
                    raise ValueError("stop_times.txt has no header")
                with target.open("stop_times.txt", "w") as member:
                    text = io.TextIOWrapper(member, encoding="utf-8", newline="")
                    writer = csv.DictWriter(text, fieldnames=reader.fieldnames, lineterminator="\n")
                    writer.writeheader()
                    for row in reader:
                        if row.get("trip_id") in trip_ids:
                            writer.writerow(row)
                    text.close()

            target.writestr(
                "agency.txt",
                csv_text(
                    agency_rows,
                    (lambda row: row.get("agency_id") in included_agencies) if included_agencies else None,
                ),
            )
            for filename in ("calendar.txt", "calendar_dates.txt"):
                if filename in lookup:
                    rows = read_rows(filename)
                    if floor or cutoff:
                        if filename == "calendar.txt":
                            rows = [row for row in rows if (not cutoff or row["start_date"] <= cutoff)
                                    and (not floor or row["end_date"] >= floor)]
                            for row in rows:
                                if cutoff:
                                    row["end_date"] = min(row["end_date"], cutoff)
                                if floor:
                                    row["start_date"] = max(row["start_date"], floor)
                        else:
                            rows = [row for row in rows if (not floor or row["date"] >= floor)
                                    and (not cutoff or row["date"] <= cutoff)]
                    target.writestr(filename, csv_text(rows, lambda row: row.get("service_id") in service_ids))
            if "feed_info.txt" in lookup:
                rows = read_rows("feed_info.txt")
                if floor or cutoff:
                    for row in rows:
                        if cutoff and row.get("feed_end_date"):
                            row["feed_end_date"] = min(row["feed_end_date"], cutoff)
                        if floor and row.get("feed_start_date"):
                            row["feed_start_date"] = max(row["feed_start_date"], floor)
                target.writestr("feed_info.txt", csv_text(rows))
            if "frequencies.txt" in lookup:
                rows = read_rows("frequencies.txt")
                target.writestr("frequencies.txt", csv_text(rows, lambda row: row.get("trip_id") in trip_ids))
            if "transfers.txt" in lookup:
                rows = read_rows("transfers.txt")
                target.writestr("transfers.txt", csv_text(rows, lambda row: row.get("from_stop_id") in stop_ids and row.get("to_stop_id") in stop_ids))
            if "attributions.txt" in lookup:
                target.writestr("attributions.txt", csv_text(read_rows("attributions.txt")))

        return output.getvalue(), {
            "rail_route_count": len(rail_routes),
            "route_type_counts": route_type_counts,
            "included_route_types": sorted(rail_types),
            "included_agency_ids": sorted(included_agencies),
            "included_agency_names": sorted(included_agency_names),
            "trip_count": trip_count,
            "stop_count": len(stops),
            "stop_time_count": stop_time_count,
        }


def csv_text(records, predicate=None):
    if not records:
        return ""
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(records[0].keys()), lineterminator="\n")
    writer.writeheader()
    for row in records:
        if predicate is None or predicate(row):
            writer.writerow(row)
    return buffer.getvalue().encode("utf-8")

def extract_nested_gtfs(payload, member_paths):
    """Extract one or more nested GTFS ZIPs from a publisher's outer bundle."""
    extracted = []
    with zipfile.ZipFile(io.BytesIO(payload)) as outer:
        entries = {
            name.replace("\\", "/").lower(): name
            for name in outer.namelist()
            if not name.endswith("/")
        }
        for member_path in member_paths:
            wanted = member_path.replace("\\", "/").strip("/").lower()
            matches = [
                original for normalized, original in entries.items()
                if normalized == wanted or normalized.endswith("/" + wanted)
            ]
            if len(matches) != 1:
                raise ValueError(
                    f"Expected exactly one nested GTFS archive for {member_path!r}; "
                    f"found {len(matches)}"
                )
            nested = outer.read(matches[0])
            if len(nested) < 22 or nested[:2] != b"PK":
                raise ValueError(f"Nested member {matches[0]!r} is not a valid ZIP archive")
            extracted.append(nested)
    return extracted


def merge_gtfs_feeds(payloads):
    """Merge several standard GTFS ZIP feeds, namespace IDs, and deduplicate identical stops."""
    if len(payloads) < 2:
        return payloads[0], {"input_feeds": len(payloads), "deduplicated_stop_rows": 0}

    table_names = (
        "agency.txt", "stops.txt", "routes.txt", "trips.txt", "stop_times.txt",
        "calendar.txt", "calendar_dates.txt", "shapes.txt", "frequencies.txt",
        "transfers.txt", "pathways.txt", "levels.txt", "attributions.txt",
    )
    required = ("agency.txt", "stops.txt", "routes.txt", "trips.txt", "stop_times.txt")
    zips = [zipfile.ZipFile(io.BytesIO(payload)) for payload in payloads]
    feeds = []
    try:
        for index, zf in enumerate(zips):
            lookup = {name.lower().split("/")[-1]: name for name in zf.namelist()}
            missing = [name for name in required if name not in lookup]
            if missing:
                raise ValueError(f"GTFS source {index + 1} is missing: {', '.join(missing)}")
            if "calendar.txt" not in lookup and "calendar_dates.txt" not in lookup:
                raise ValueError(f"GTFS source {index + 1} has no service calendar")
            tables = {}
            for name in table_names:
                if name not in lookup:
                    continue
                with zf.open(lookup[name]) as raw:
                    reader = csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace", newline=""))
                    headers = list(reader.fieldnames or [])
                    rows = None if name == "stop_times.txt" else list(reader)
                tables[name] = {"headers": headers, "rows": rows}
            feeds.append({"lookup": lookup, "tables": tables, "prefix": f"de{index}_", "maps": {}})

        def collect(feed, table, column):
            data = feed["tables"].get(table)
            if not data or data["rows"] is None:
                return set()
            return {str(row.get(column)) for row in data["rows"] if row.get(column)}

        combined_stop_rows = {}
        deduplicated_stop_rows = 0
        for feed in feeds:
            stop_map = {}
            for row in collect_rows(feed, "stops.txt"):
                original = row.get("stop_id")
                if not original:
                    continue
                existing = combined_stop_rows.get(original)
                if existing is None:
                    mapped = original
                    combined_stop_rows[mapped] = row
                elif existing == row:
                    mapped = original
                    deduplicated_stop_rows += 1
                else:
                    mapped = f"{feed['prefix']}{original}"
                    suffix = 2
                    while mapped in combined_stop_rows:
                        mapped = f"{feed['prefix']}{original}_{suffix}"
                        suffix += 1
                    combined_stop_rows[mapped] = row
                stop_map[original] = mapped
            feed["maps"]["stop_id"] = stop_map

        entity_tables = {
            "agency_id": [("agency.txt", "agency_id")],
            "route_id": [("routes.txt", "route_id")],
            "trip_id": [("trips.txt", "trip_id")],
            "service_id": [("trips.txt", "service_id"), ("calendar.txt", "service_id"), ("calendar_dates.txt", "service_id")],
            "shape_id": [("trips.txt", "shape_id"), ("shapes.txt", "shape_id")],
            "block_id": [("trips.txt", "block_id")],
            "zone_id": [("stops.txt", "zone_id")],
            "level_id": [("stops.txt", "level_id"), ("levels.txt", "level_id")],
            "pathway_id": [("pathways.txt", "pathway_id")],
            "attribution_id": [("attributions.txt", "attribution_id")],
            "network_id": [("routes.txt", "network_id")],
        }
        for feed in feeds:
            for entity, sources in entity_tables.items():
                values = set()
                for table, column in sources:
                    values.update(collect(feed, table, column))
                feed["maps"][entity] = {value: f"{feed['prefix']}{value}" for value in values}

        column_entities = {
            "agency_id": "agency_id",
            "route_id": "route_id",
            "trip_id": "trip_id",
            "service_id": "service_id",
            "shape_id": "shape_id",
            "block_id": "block_id",
            "zone_id": "zone_id",
            "level_id": "level_id",
            "pathway_id": "pathway_id",
            "attribution_id": "attribution_id",
            "network_id": "network_id",
            "stop_id": "stop_id",
            "parent_station": "stop_id",
            "from_stop_id": "stop_id",
            "to_stop_id": "stop_id",
            "from_route_id": "route_id",
            "to_route_id": "route_id",
            "from_trip_id": "trip_id",
            "to_trip_id": "trip_id",
        }

        def remap_row(row, feed):
            result = dict(row)
            for column, entity in column_entities.items():
                value = result.get(column)
                if value:
                    result[column] = feed["maps"].get(entity, {}).get(value, f"{feed['prefix']}{value}")
            return result

        headers_by_table = {}
        for table in table_names:
            headers = []
            for feed in feeds:
                data = feed["tables"].get(table)
                if data:
                    for column in data["headers"]:
                        if column not in headers:
                            headers.append(column)
            if headers:
                headers_by_table[table] = headers

        output = io.BytesIO()
        rows_by_table = {}
        with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as target:
            for table, headers in headers_by_table.items():
                buffer = io.StringIO(newline="")
                writer = csv.DictWriter(buffer, fieldnames=headers, lineterminator="\n", extrasaction="ignore")
                writer.writeheader()
                count = 0
                seen_stops = set()
                for feed_index, feed in enumerate(feeds):
                    data = feed["tables"].get(table)
                    if not data:
                        continue
                    if table == "stop_times.txt":
                        with zips[feed_index].open(feed["lookup"][table]) as raw:
                            reader = csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace", newline=""))
                            for row in reader:
                                writer.writerow(remap_row(row, feed))
                                count += 1
                    else:
                        for row in data["rows"] or []:
                            mapped = remap_row(row, feed)
                            if table == "stops.txt":
                                stop_id = mapped.get("stop_id")
                                if stop_id in seen_stops:
                                    continue
                                seen_stops.add(stop_id)
                            writer.writerow(mapped)
                            count += 1
                target.writestr(table, buffer.getvalue().encode("utf-8"))
                rows_by_table[table] = count
        return output.getvalue(), {
            "input_feeds": len(payloads),
            "deduplicated_stop_rows": deduplicated_stop_rows,
            "rows_by_table": rows_by_table,
        }
    finally:
        for zf in zips:
            zf.close()


def collect_rows(feed, table):
    data = feed["tables"].get(table)
    return data["rows"] if data and data["rows"] is not None else []


def release_asset_exists(asset):
    if not asset or not asset.get("tag") or not asset.get("name"):
        return False
    result = subprocess.run(
        ["gh", "release", "view", asset["tag"], "--json", "assets"],
        cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if result.returncode != 0:
        return False
    try:
        assets = json.loads(result.stdout or "{}").get("assets", [])
        return any(item.get("name") == asset["name"] for item in assets)
    except (json.JSONDecodeError, TypeError):
        return False


DELIVERY_ZIP_COMMENT = b"Al Hathaway GTFS archive"
# European feeds served by the affected proxy; the independent BG feed is not in this workflow.
TRANSPORT_SAFE_ZIP_COUNTRIES = frozenset("RO TR HR HU SK AT IT LU CZ FR SE".split())


def transport_safe_zip(payload):
    """Keep ZIP bytes intact through transports that strip trailing NULs."""
    with io.BytesIO(payload) as output:
        with zipfile.ZipFile(output, "a") as archive:
            if not archive.comment.endswith(DELIVERY_ZIP_COMMENT):
                previous = archive.comment
                comment = previous + (b" | " if previous else b"") + DELIVERY_ZIP_COMMENT
                if len(comment) > 65535:
                    raise ValueError("ZIP comment is too long to add the delivery marker")
                archive.comment = comment
        return output.getvalue()


def pull_verified_release_for_repack(asset, limit):
    url = asset.get("url") or ""
    if not re.fullmatch(
        r"https://github[.]com/alexanderbtodorov/alhathaway-rail-data/releases/download/"
        r"gtfs-[A-Z]{2}-[0-9]{8}-[a-f0-9]{8}/gtfs-[A-Z]{2}-[0-9]{8}[.]zip", url
    ):
        raise ValueError("Invalid existing GTFS release URL")
    payload, _, _ = fetch_bytes(url, limit)
    if len(payload) != asset.get("size_bytes") or hashlib.sha256(payload).hexdigest() != asset.get("sha256"):
        raise ValueError("Existing release failed manifest size or SHA-256 verification")
    return payload


def publish_dataset(dataset, today):
    code = dataset["country_code"]
    source = dataset["source"]
    current = dataset.get("release_asset")
    previous = dataset.get("previous_release_asset")
    current_asset_exists = release_asset_exists(current)
    use_transport_comment = code in TRANSPORT_SAFE_ZIP_COUNTRIES
    upgrade_delivery = use_transport_comment and not (current or {}).get("archive_transport_comment")

    interval_days = int(source.get("check_interval_days", 0))
    last_checked = source.get("last_checked_at")
    if interval_days and last_checked and not upgrade_delivery:
        checked_at = dt.datetime.fromisoformat(last_checked.replace("Z", "+00:00"))
        elapsed = (dt.datetime.now(dt.timezone.utc) - checked_at).total_seconds()
        today_for_interval = dt.datetime.now(dt.timezone.utc).date().isoformat()
        current_end = (current or {}).get("service_end")
        current_not_expired = not current_end or current_end >= today_for_interval
        # Apply the interval to failed/unpublished sources too. If a published
        # asset has expired, bypass the interval and attempt an immediate refresh.
        if elapsed < interval_days * 86400 and (not current_asset_exists or current_not_expired):
            print(f"{code}: skipped; source was checked {elapsed / 86400:.1f} days ago (interval {interval_days} days)", flush=True)
            return False

    limit = int(source.get("max_download_bytes", MAX_DEFAULT))
    transform_stats = {}
    download_urls = source.get("download_urls") or []
    nested_members = source.get("nested_gtfs_members") or []
    repacked = False
    if upgrade_delivery and current_asset_exists and (
        (current or {}).get("service_end", "") >= dt.date.fromisoformat(
            f"{today[:4]}-{today[4:6]}-{today[6:]}"
        ).isoformat()
    ):
        try:
            if not current.get("source_url"):
                raise ValueError("Existing release has no source attribution")
            payload = pull_verified_release_for_repack(current, limit)
            final_url = current["source_url"]
            last_modified = current.get("source_last_modified")
            source_update = current.get("source_updated")
            transform_stats = current.get("transform_stats") or {
                "merge": current.get("merge"), "rail_filter": current.get("rail_filter", {}),
            }
            repacked = True
            print(f"{code}: repacking existing validated release for ZIP delivery", flush=True)
        except Exception as exc:
            print(f"{code}: verified repack unavailable ({exc}); refreshing the official source", flush=True)
    if not repacked:
        if download_urls:
            source_payloads, resolved_urls, modified_headers = [], [], []
            nested_source_index = int(source.get("nested_gtfs_source_index", 0))
            if nested_members and not (0 <= nested_source_index < len(download_urls)):
                raise ValueError("nested_gtfs_source_index is outside the configured download_urls list")
            for source_index, source_url in enumerate(download_urls):
                print(f"{code}: downloading {source_url}", flush=True)
                source_payload, resolved_url, modified = fetch_bytes(source_url, limit)
                if nested_members and source_index == nested_source_index:
                    nested_payloads = extract_nested_gtfs(source_payload, nested_members)
                    source_payloads.extend(nested_payloads)
                    resolved_urls.append(
                        resolved_url + " [members: " + ", ".join(nested_members) + "]"
                    )
                    print(f"{code}: extracted {len(nested_payloads)} nested GTFS source(s)", flush=True)
                else:
                    source_payloads.append(source_payload)
                    resolved_urls.append(resolved_url)
                modified_headers.append(modified or "not supplied")
            if len(source_payloads) > 1:
                payload, merge_stats = merge_gtfs_feeds(source_payloads)
                transform_stats["merge"] = merge_stats
            else:
                payload = source_payloads[0]
            final_url = "; ".join(resolved_urls)
            last_modified = "; ".join(modified_headers)
            source_update = None
            print(f"{code}: downloaded and assembled {len(source_payloads)} GTFS source(s); merged size {len(payload)} bytes", flush=True)
        else:
            url, source_update = resolve_url(dataset)
            print(f"{code}: downloading {url}", flush=True)
            payload, final_url, last_modified = fetch_bytes(url, limit)
            print(f"{code}: downloaded {len(payload)} bytes; validating", flush=True)
        if nested_members and not download_urls:
            nested_payloads = extract_nested_gtfs(payload, nested_members)
            if len(nested_payloads) > 1:
                payload, merge_stats = merge_gtfs_feeds(nested_payloads)
                transform_stats["merge"] = merge_stats
            else:
                payload = nested_payloads[0]
            print(
                f"{code}: extracted {len(nested_payloads)} nested GTFS feed(s); "
                f"merged size {len(payload)} bytes",
                flush=True,
            )
        if source.get("transform") == "rail_only":
            payload, rail_stats = filter_rail_gtfs(
                payload, source.get("extra_rail_types", []), source.get("include_agency_ids", []),
                source.get("include_agency_names", []), service_end_cap=source.get("service_end_cap"),
                service_start_floor=source.get("service_start_floor"),
            )
            transform_stats["rail_filter"] = rail_stats
    if use_transport_comment:
        payload = transport_safe_zip(payload)
    if len(payload) < 1000 or payload[:2] != b"PK":
        raise ValueError("Source did not return a ZIP archive")
    stats = validate_gtfs(payload)
    today_date = dt.datetime.now(dt.timezone.utc).date()
    today_iso = today_date.isoformat()
    if stats.get("service_end") and stats["service_end"] < today_iso:
        raise ValueError(f"GTFS service period already ended on {stats['service_end']}")
    service_start_floor = source.get("service_start_floor")
    if service_start_floor and (not stats.get("service_start") or stats["service_start"] < service_start_floor):
        raise ValueError(f"Unable to validate the service window starting {service_start_floor}")
    service_end_cap = source.get("service_end_cap")
    if service_end_cap and (not stats.get("service_end") or stats["service_end"] > service_end_cap):
        raise ValueError(f"Unable to validate the service window through {service_end_cap}")
    min_service_days = int(source.get("min_service_days", 0))
    if min_service_days:
        service_end = stats.get("service_end")
        if not service_end:
            raise ValueError(f"GTFS service_end is missing; at least {min_service_days} days of validity are required")
        days_remaining = (dt.date.fromisoformat(service_end) - today_date).days
        if days_remaining < min_service_days:
            raise ValueError(
                f"GTFS has only {days_remaining} days of service remaining; "
                f"at least {min_service_days} days are required before publication"
            )
    digest = hashlib.sha256(payload).hexdigest()

    if current and current.get("sha256") == digest and current_asset_exists:
        if previous and not release_asset_exists(previous):
            dataset["previous_release_asset"] = None
        dataset["status"] = "published"
        if use_transport_comment:
            current["archive_transport_comment"] = True
        dataset["last_attempt"] = {"at": dt.datetime.now(dt.timezone.utc).isoformat(), "result": "unchanged", "sha256": digest}
        if not repacked:
            source["last_checked_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
        print(f"{code}: unchanged; keeping {current.get('tag')}")
        return False

    DIST.mkdir(exist_ok=True)
    asset_name = f"gtfs-{code}-{today}.zip"
    asset_path = DIST / asset_name
    asset_path.write_bytes(payload)
    tag = f"gtfs-{code}-{today}-{digest[:8]}"
    licence = dataset.get("licence", {}).get("identifier") or "licence-pending"
    attribution = dataset.get("attribution", "")
    notes = "\n".join([
        f"Country: {dataset['country_name']} ({code})",
        f"Source: {source.get('publisher', 'Unknown')}",
        f"Source URL: {final_url}",
        f"Source page: {source.get('page_url', '')}",
        f"Licence: {licence}",
        f"Attribution: {attribution}",
        f"SHA-256: {digest}",
        f"Retrieved: {dt.datetime.now(dt.timezone.utc).isoformat()}",
        f"Last-Modified: {last_modified or 'not supplied'}",
        f"Rail routes validated: {stats['rail_route_count']}",
        "Archive passed ZIP CRC and core GTFS structural checks.",
    ])
    existing_release = subprocess.run(
        ["gh", "release", "view", tag, "--json", "assets"],
        cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if existing_release.returncode == 0:
        existing_assets = json.loads(existing_release.stdout or "{}").get("assets", [])
        if not any(asset.get("name") == asset_name for asset in existing_assets):
            run_gh(["release", "upload", tag, str(asset_path), "--clobber"])
            print(f"{code}: restored missing asset in release {tag}", flush=True)
        else:
            print(f"{code}: reusing existing immutable release {tag}", flush=True)
    else:
        run_gh(["release", "create", tag, str(asset_path), "--title", f"{dataset['country_name']} GTFS {today}", "--notes", notes])

    release_url = f"https://github.com/{os.environ.get('GITHUB_REPOSITORY', 'alexanderbtodorov/alhathaway-rail-data')}/releases/download/{tag}/{asset_name}"
    if current and current_asset_exists:
        dataset["previous_release_asset"] = current
    elif previous and release_asset_exists(previous):
        dataset["previous_release_asset"] = previous
    else:
        dataset["previous_release_asset"] = None
    dataset["release_asset"] = {
        "tag": tag, "name": asset_name, "url": release_url, "sha256": digest,
        "size_bytes": len(payload), "retrieved_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "source_url": final_url, "source_last_modified": last_modified,
        "source_updated": source_update, **stats,
        "merge": transform_stats.get("merge"), "rail_filter": transform_stats.get("rail_filter", {}),
        "transform_stats": transform_stats,
    }
    dataset["sha256"] = digest
    dataset["validated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    dataset["status"] = "published"
    dataset["last_attempt"] = {"at": dt.datetime.now(dt.timezone.utc).isoformat(), "result": "published", "sha256": digest}
    # Publisher redirects for these stable URLs are release metadata, not manual configuration.
    if use_transport_comment:
        dataset["release_asset"]["archive_transport_comment"] = True
    if not repacked:
        if not download_urls and code not in {"IT", "FR"}:
            source["download_url"] = final_url
        source["last_checked_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
        source["last_modified"] = last_modified
    print(f"{code}: published {tag} ({len(payload)} bytes; {stats['rail_route_count']} rail routes)")
    return True


def prune_releases(manifest, *, only_countries=None, skip_countries=()):
    result = run_gh(["release", "list", "--limit", "200", "--json", "tagName,createdAt,publishedAt"], capture=True)
    releases = json.loads(result.stdout or "[]")
    protected_by_country = {}
    for dataset in manifest.get("datasets", []):
        code = dataset.get("country_code")
        if not code:
            continue
        protected = protected_by_country.setdefault(code, set())
        for field in ("release_asset", "previous_release_asset"):
            tag = (dataset.get(field) or {}).get("tag")
            if tag:
                protected.add(tag)

    by_country = {}
    for item in releases:
        tag = item.get("tagName", "")
        match = re.match(r"^gtfs-([A-Z]{2})-[0-9]{8}-", tag)
        if match:
            by_country.setdefault(match.group(1), []).append(item)

    for code, country_releases in by_country.items():
        if code in skip_countries or (only_countries is not None and code not in only_countries):
            continue
        country_releases.sort(
            key=lambda item: (item.get("createdAt") or item.get("publishedAt") or "", item.get("tagName", "")),
            reverse=True,
        )
        available = {item.get("tagName", "") for item in country_releases}
        keep = protected_by_country.get(code, set()) & available
        for item in country_releases:
            if len(keep) >= 2:
                break
            keep.add(item.get("tagName", ""))
        for item in country_releases:
            tag = item.get("tagName", "")
            if tag and tag not in keep:
                print(f"Pruning old release {tag}")
                run_gh(["release", "delete", tag, "--yes"])


def source_configuration(source):
    runtime_fields = {
        "last_checked_at", "last_modified", "source_updated",
        "selected_timetable", "selected_resource_date",
    }
    source = source or {}
    # Resolver-based sources write their resolved download URL back into the
    # run manifest. It is runtime state, not a manual source configuration.
    if source.get("resolver"):
        runtime_fields.add("download_url")
    return {key: value for key, value in source.items() if key not in runtime_fields}


def merge_runtime_manifest(latest_manifest, run_manifest, original_lu):
    """
    Preserve manual source/licence/catalogue edits made while a refresh was running,
    while merging only the run's validation and release results into unchanged sources.
    """
    runtime_dataset_fields = (
        "status", "release_asset", "previous_release_asset",
        "sha256", "validated_at", "last_attempt",
    )
    runtime_source_fields = (
        "last_checked_at", "last_modified", "source_updated",
        "selected_timetable", "selected_resource_date",
    )
    run_by_code = {
        item.get("country_code"): item
        for item in run_manifest.get("datasets", [])
        if item.get("country_code")
    }
    for latest in latest_manifest.get("datasets", []):
        code = latest.get("country_code")
        result = run_by_code.get(code)
        if not result or not latest.get("enabled_for_mirroring"):
            continue
        # Luxembourg's resolver changes its own dates and URL during the run.
        # Compare latest main with the pre-run input, not these derived values.
        # For other datasets the existing comparison is unchanged.
        is_lu = code == "LU"
        if is_lu and not (original_lu and original_lu.get("enabled_for_mirroring")):
            continue
        original = original_lu if is_lu else result
        latest_source = latest.get("source") or {}
        original_source = original.get("source") or {}
        latest_source_config = source_configuration(latest_source)
        original_source_config = source_configuration(original_source)
        if is_lu:
            # Even a concurrent change to LU's resolved URL can represent a
            # newer refresh; fail closed rather than overwrite its data.
            latest_source_config["download_url"] = latest_source.get("download_url")
            original_source_config["download_url"] = original_source.get("download_url")
        source_diff_keys = sorted(
            key for key in set(latest_source_config) | set(original_source_config)
            if latest_source_config.get(key) != original_source_config.get(key)
        )
        same_source = not source_diff_keys
        same_licence = latest.get("licence") == original.get("licence")
        same_attribution = latest.get("attribution") == original.get("attribution")
        same_scope = latest.get("transport_scope") == original.get("transport_scope")
        same_pins = not is_lu or all(
            latest.get(field) == original.get(field)
            for field in ("release_asset", "previous_release_asset")
        )
        if not (same_source and same_licence and same_attribution and same_scope and same_pins):
            mismatches = []
            if source_diff_keys:
                mismatches.append("source fields: " + ", ".join(source_diff_keys))
            if not same_licence:
                mismatches.append("licence")
            if not same_attribution:
                mismatches.append("attribution")
            if not same_scope:
                mismatches.append("transport_scope")
            if not same_pins:
                mismatches.append("release pins")
            print(
                f"{code}: preserved newer manual source/licence configuration during manifest merge "
                f"({'; '.join(mismatches)})",
                flush=True,
            )
            continue
        for field in runtime_dataset_fields:
            if field in result:
                latest[field] = result[field]
            else:
                latest.pop(field, None)
        target_source = latest.setdefault("source", {})
        result_source = result.get("source") or {}
        source_fields = runtime_source_fields
        if is_lu:
            # Only a successfully published new asset may move the
            # catalogue URL/dates; a rejected ZIP must not advance them.
            new_asset = result.get("release_asset")
            if (
                new_asset and new_asset != original.get("release_asset")
                and (result.get("last_attempt") or {}).get("result") == "published"
            ):
                source_fields += ("download_url", "service_start", "service_end")
            else:
                source_fields = tuple(field for field in source_fields if field != "source_updated")
        for field in source_fields:
            if field in result_source:
                target_source[field] = result_source[field]
            else:
                target_source.pop(field, None)
    latest_manifest["generated_at"] = run_manifest.get("generated_at") or dt.datetime.now(dt.timezone.utc).isoformat()
    return latest_manifest


def release_pins(dataset):
    return tuple(
        (dataset.get(field) or {}).get("tag")
        for field in ("release_asset", "previous_release_asset")
    )


def luxembourg_dataset(manifest):
    return next((d for d in manifest.get("datasets", []) if d.get("country_code") == "LU"), None)


def prune_synced_luxembourg(merged, run_manifest):
    published = luxembourg_dataset(merged)
    candidate = luxembourg_dataset(run_manifest)
    if (
        published and published.get("enabled_for_mirroring") and candidate
        and release_pins(published)[0]
        and release_pins(published) == release_pins(candidate)
    ):
        prune_releases(merged, only_countries={"LU"})


def sync_manifest_to_main(run_manifest, original_lu, selected=None):
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], cwd=ROOT, check=True)
    subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], cwd=ROOT, check=True)

    for attempt in range(1, 4):
        subprocess.run(["git", "fetch", "origin", "main"], cwd=ROOT, check=True)
        # Discard only this runner's local manifest commit, if any. The validated
        # run results remain in memory and are merged into the newest remote manifest.
        subprocess.run(["git", "reset", "--hard", "origin/main"], cwd=ROOT, check=True)
        latest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        merged = merge_runtime_manifest(latest, run_manifest, original_lu)
        # Keep LU releases until its manifest update is durable. A rejected
        # push must not remove either the existing fallback or the candidate.
        prune_scope = {"only_countries": selected} if selected is not None else {}
        prune_releases(merged, skip_countries={"LU"}, **prune_scope)
        MANIFEST_PATH.write_text(json.dumps(merged, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        subprocess.run(["git", "add", "manifest.json"], cwd=ROOT, check=True)
        diff = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT)
        if diff.returncode == 0:
            print("Manifest is already current; no commit is needed.", flush=True)
            prune_synced_luxembourg(merged, run_manifest)
            return
        subprocess.run(["git", "commit", "-m", "Update verified GTFS release manifest"], cwd=ROOT, check=True)
        pushed = subprocess.run(
            ["git", "push", "origin", "HEAD:main"],
            cwd=ROOT, text=True, capture_output=True,
        )
        if pushed.returncode == 0:
            print("Updated the main manifest successfully.", flush=True)
            prune_synced_luxembourg(merged, run_manifest)
            return
        print(
            f"Manifest push attempt {attempt} raced with another update; retrying against latest main. "
            f"{(pushed.stderr or pushed.stdout)[-500:]}",
            file=sys.stderr, flush=True,
        )
    raise RuntimeError("Could not update manifest after three concurrent-update retries")


def selected_push_countries():
    """Limit a maintenance push with a Rail-Refresh-Countries commit trailer."""
    if os.environ.get("GITHUB_EVENT_NAME") != "push":
        return None
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if not event_path:
        raise ValueError("Missing Actions push payload (GITHUB_EVENT_PATH)")
    event = json.loads(pathlib.Path(event_path).read_text(encoding="utf-8"))
    message = (event.get("head_commit") or {}).get("message") or ""
    matches = re.findall(r"^Rail-Refresh-Countries:[ 	]*(.*)$", message, re.MULTILINE)
    if not matches:
        return None
    if len(matches) != 1 or not re.fullmatch(r"[A-Z]{2}(?:[ 	]*,[ 	]*[A-Z]{2})*", matches[0].strip()):
        raise ValueError("Rail-Refresh-Countries must be a comma-separated list of country codes")
    return tuple(dict.fromkeys(code.strip() for code in matches[0].split(",")))


def limit_manifest_datasets(manifest, selected):
    if selected is None:
        return
    by_code = {dataset["country_code"]: dataset for dataset in manifest.get("datasets", [])}
    invalid = [code for code in selected if not by_code.get(code, {}).get("enabled_for_mirroring")]
    if invalid:
        raise ValueError("No enabled GTFS source for " + ", ".join(invalid))
    manifest["datasets"] = [by_code[code] for code in selected]


def main():
    if not os.environ.get("GH_TOKEN"):
        raise SystemExit("GH_TOKEN is required")
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    selected = selected_push_countries()
    limit_manifest_datasets(manifest, selected)
    original_lu = copy.deepcopy(luxembourg_dataset(manifest))
    if selected is not None:
        print(f"Scoped refresh: {', '.join(selected)}", flush=True)
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d")
    for dataset in manifest.get("datasets", []):
        if not dataset.get("enabled_for_mirroring"):
            continue
        try:
            publish_dataset(dataset, today)
        except Exception as exc:
            attempt_at = dt.datetime.now(dt.timezone.utc).isoformat()
            dataset["last_attempt"] = {"at": attempt_at, "result": "failed", "error": str(exc)[:1000]}
            dataset.setdefault("source", {})["last_checked_at"] = attempt_at
            asset = dataset.get("release_asset") or {}
            today_iso = dt.datetime.now(dt.timezone.utc).date().isoformat()
            if asset.get("service_end") and asset["service_end"] < today_iso:
                dataset["status"] = "stale"
            elif not asset:
                dataset["status"] = "source_verified_not_published"
            print(f"{dataset.get('country_code')}: FAILED - {exc}", file=sys.stderr)
    manifest["generated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    run_gh(["release", "list", "--limit", "1"])
    sync_manifest_to_main(manifest, original_lu, selected)
    print("GTFS refresh completed. Existing published datasets remain available when an upstream source fails.")


if __name__ == "__main__":
    main()
