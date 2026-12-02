#!/usr/bin/env python3
"""Download, validate and publish licensed international GTFS feeds as immutable releases."""

import csv
import datetime as dt
import hashlib
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.parse
import urllib.request
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "manifest.json"
DIST = ROOT / "dist"
USER_AGENT = "AlHathaway-Rail-Data/1.0 (+https://alhathaway.net/trains/)"
RAIL_TYPES = {2, *range(100, 118)}
REQUIRED = ("agency.txt", "stops.txt", "routes.txt", "trips.txt", "stop_times.txt")
MAX_DEFAULT = 100 * 1024 * 1024


def fetch_bytes(url, limit):
    request = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/zip, application/octet-stream, application/json, */*",
    })
    with urllib.request.urlopen(request, timeout=90) as response:
        chunks, total = [], 0
        while True:
            chunk = response.read(1024 * 1024)
            if not chunk:
                break
            total += len(chunk)
            if total > limit:
                raise ValueError(f"Download exceeded configured limit ({limit} bytes)")
            chunks.append(chunk)
        return b"".join(chunks), response.geturl(), response.headers.get("Last-Modified")


def resolve_url(dataset):
    source = dataset["source"]
    if source.get("resolver") != "data_public_lu_latest":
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



def filter_rail_gtfs(payload):
    """Reduce a multimodal GTFS archive to rail routes and their referenced timetable rows."""
    with zipfile.ZipFile(io.BytesIO(payload)) as source_zip:
        names = source_zip.namelist()
        lookup = {name.lower().split("/")[-1]: name for name in names}
        required = ("agency.txt", "stops.txt", "routes.txt", "trips.txt", "stop_times.txt")
        if any(name not in lookup for name in required):
            raise ValueError("Cannot rail-filter source: missing core GTFS files")
        def rows(filename):
            with source_zip.open(lookup[filename]) as raw:
                return list(csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace", newline="")))
        routes = rows("routes.txt")
        rail_routes = set()
        for row in routes:
            try:
                route_type = int(float(row.get("route_type", "")))
            except (TypeError, ValueError):
                continue
            if route_type in RAIL_TYPES:
                rail_routes.add(row.get("route_id", ""))
        rail_routes.discard("")
        if not rail_routes:
            raise ValueError("Multimodal source contains no rail routes")
        trips = [row for row in rows("trips.txt") if row.get("route_id") in rail_routes]
        trip_ids = {row.get("trip_id") for row in trips}
        trip_ids.discard(None)
        if not trips:
            raise ValueError("Rail filtering produced no trips")
        stop_times = [row for row in rows("stop_times.txt") if row.get("trip_id") in trip_ids]
        stop_ids = {row.get("stop_id") for row in stop_times}
        stop_ids.discard(None)
        all_stops = rows("stops.txt")
        stop_by_id = {row.get("stop_id"): row for row in all_stops}
        # Retain parent stations referenced by rail platforms.
        pending = list(stop_ids)
        while pending:
            row = stop_by_id.get(pending.pop())
            parent = row.get("parent_station") if row else None
            if parent and parent not in stop_ids:
                stop_ids.add(parent)
                pending.append(parent)
        stops = [row for row in all_stops if row.get("stop_id") in stop_ids]
        service_ids = {row.get("service_id") for row in trips}
        service_ids.discard(None)
        shapes = {row.get("shape_id") for row in trips if row.get("shape_id")}
        filtered = {
            "agency.txt": rows("agency.txt"),
            "stops.txt": stops,
            "routes.txt": [row for row in routes if row.get("route_id") in rail_routes],
            "trips.txt": trips,
            "stop_times.txt": stop_times,
        }
        for filename in ("calendar.txt", "calendar_dates.txt"):
            if filename in lookup:
                filtered[filename] = [row for row in rows(filename) if row.get("service_id") in service_ids]
        if "feed_info.txt" in lookup:
            filtered["feed_info.txt"] = rows("feed_info.txt")
        if "frequencies.txt" in lookup:
            filtered["frequencies.txt"] = [row for row in rows("frequencies.txt") if row.get("trip_id") in trip_ids]
        if "transfers.txt" in lookup:
            filtered["transfers.txt"] = [
                row for row in rows("transfers.txt")
                if row.get("from_stop_id") in stop_ids and row.get("to_stop_id") in stop_ids
            ]
        if "shapes.txt" in lookup and shapes:
            filtered["shapes.txt"] = [row for row in rows("shapes.txt") if row.get("shape_id") in shapes]
        if "attributions.txt" in lookup:
            filtered["attributions.txt"] = rows("attributions.txt")
        output = io.BytesIO()
        with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as target:
            for filename, records in filtered.items():
                if not records:
                    continue
                buffer = io.StringIO(newline="")
                writer = csv.DictWriter(buffer, fieldnames=list(records[0].keys()), lineterminator="\n")
                writer.writeheader()
                writer.writerows(records)
                target.writestr(filename, buffer.getvalue().encode("utf-8"))
        return output.getvalue(), {
            "rail_route_count": len(rail_routes),
            "trip_count": len(trips),
            "stop_count": len(stops),
            "stop_time_count": len(stop_times),
        }


def publish_dataset(dataset, today):
    code = dataset["country_code"]
    source = dataset["source"]
    limit = int(source.get("max_download_bytes", MAX_DEFAULT))
    url, source_update = resolve_url(dataset)
    payload, final_url, last_modified = fetch_bytes(url, limit)
    transform_stats = {}
    if source.get('transform') == 'rail_only':
        payload, transform_stats = filter_rail_gtfs(payload)
    if len(payload) < 1000 or payload[:2] != b"PK":
        raise ValueError("Source did not return a ZIP archive")
    stats = validate_gtfs(payload)
    digest = hashlib.sha256(payload).hexdigest()
    current = dataset.get("release_asset")
    if current and current.get("sha256") == digest:
        dataset["status"] = "published"
        dataset["last_attempt"] = {"at": dt.datetime.now(dt.timezone.utc).isoformat(), "result": "unchanged", "sha256": digest}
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
    run_gh(["release", "create", tag, str(asset_path), "--title", f"{dataset['country_name']} GTFS {today}", "--notes", notes])
    release_url = f"https://github.com/{os.environ.get('GITHUB_REPOSITORY', 'alexanderbtodorov/alhathaway-rail-data')}/releases/download/{tag}/{asset_name}"
    old = dataset.get("release_asset")
    dataset["previous_release_asset"] = old
    dataset["release_asset"] = {
        "tag": tag, "name": asset_name, "url": release_url, "sha256": digest,
        "size_bytes": len(payload), "retrieved_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "source_url": final_url, "source_last_modified": last_modified,
        "source_updated": source_update, **stats, "rail_filter": transform_stats,
    }
    dataset["sha256"] = digest
    dataset["validated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    dataset["status"] = "published"
    dataset["last_attempt"] = {"at": dt.datetime.now(dt.timezone.utc).isoformat(), "result": "published", "sha256": digest}
    source["download_url"] = final_url
    source["last_checked_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    source["last_modified"] = last_modified
    print(f"{code}: published {tag} ({len(payload)} bytes; {stats['rail_route_count']} rail routes)")
    return True


def prune_releases():
    result = run_gh(["release", "list", "--limit", "200", "--json", "tagName"], capture=True)
    releases = json.loads(result.stdout or "[]")
    tags = [item.get("tagName", "") for item in releases]
    for code in ("LU", "BE", "NL", "FI", "GR", "MK"):
        country_tags = sorted([tag for tag in tags if tag.startswith(f"gtfs-{code}-")], reverse=True)
        for tag in country_tags[2:]:
            print(f"Pruning old release {tag}")
            run_gh(["release", "delete", tag, "--yes"])


def main():
    if not os.environ.get("GH_TOKEN"):
        raise SystemExit("GH_TOKEN is required")
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d")
    changed = False
    for dataset in manifest.get("datasets", []):
        if not dataset.get("enabled_for_mirroring"):
            continue
        try:
            changed = publish_dataset(dataset, today) or changed
        except Exception as exc:
            dataset["last_attempt"] = {"at": dt.datetime.now(dt.timezone.utc).isoformat(), "result": "failed", "error": str(exc)[:1000]}
            if not dataset.get("release_asset"):
                dataset["status"] = "source_verified_not_published"
            print(f"{dataset.get('country_code')}: FAILED - {exc}", file=sys.stderr)
    manifest["generated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    run_gh(["release", "list", "--limit", "1"])
    prune_releases()
    subprocess.run(["git", "config", "user.name", "github-actions[bot]"], cwd=ROOT, check=True)
    subprocess.run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], cwd=ROOT, check=True)
    subprocess.run(["git", "add", "manifest.json"], cwd=ROOT, check=True)
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT)
    if diff.returncode != 0:
        subprocess.run(["git", "commit", "-m", "Update verified GTFS release manifest"], cwd=ROOT, check=True)
        subprocess.run(["git", "push"], cwd=ROOT, check=True)
    print("GTFS refresh completed. Existing published datasets remain available when an upstream source fails.")


if __name__ == "__main__":
    main()
