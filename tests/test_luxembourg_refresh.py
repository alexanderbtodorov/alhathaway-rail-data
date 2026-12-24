"""Offline regression tests for the Luxembourg GTFS rollover."""

import copy
import csv
import datetime as dt
import hashlib
import io
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import zipfile

from scripts import refresh_gtfs as refresh

NEW_URL = "https://download.data.public.lu/resources/horaires-et-arrets-des-transport-publics-gtfs/20261224-060736/gtfs-20261223-20270702.zip"
NEW_TAG = "gtfs-LU-20261224-12345678"
OLD_TAG = "gtfs-LU-20261202-57003323"
OLDER_TAG = "gtfs-LU-20261202-6064cd17"


class LuxembourgRefreshTests(unittest.TestCase):
    def setUp(self):
        self.original = {
            "country_code": "LU",
            "country_name": "Luxembourg",
            "enabled_for_mirroring": True,
            "licence": {"identifier": "CC-BY-4.0"},
            "attribution": "Administration des transports publics",
            "transport_scope": "Passenger rail",
            "status": "published",
            "source": {
                "resolver": "data_public_lu_latest",
                "catalogue_url": "https://data.public.lu/api/1/datasets/horaires-et-arrets-des-transport-publics-gtfs/",
                "download_url": "https://download.data.public.lu/resources/horaires-et-arrets-des-transport-publics-gtfs/20261126-054921/gtfs-20261125-20261231.zip",
                "source_updated": "2026-11-26T05:49:23Z",
                "service_start": "2026-11-25",
                "service_end": "2026-12-31",
                "transform": "rail_only",
            },
            "release_asset": {"tag": OLD_TAG, "service_end": "2026-12-31"},
            "previous_release_asset": {"tag": OLDER_TAG},
        }
        self.latest = {"datasets": [copy.deepcopy(self.original)]}
        self.run = copy.deepcopy(self.latest)
        updated = refresh.luxembourg_dataset(self.run)
        updated["source"].update(
            download_url=NEW_URL, source_updated="2026-12-24T06:07:36Z",
            service_start="2026-12-23", service_end="2027-07-02",
        )
        updated["previous_release_asset"] = copy.deepcopy(self.original["release_asset"])
        updated["release_asset"] = {"tag": NEW_TAG}
        updated["last_attempt"] = {"result": "published"}

    def merge(self):
        return refresh.luxembourg_dataset(
            refresh.merge_runtime_manifest(self.latest, self.run, self.original)
        )

    def test_rolls_forward_resolver_dates_and_both_pins(self):
        result = self.merge()
        self.assertEqual(refresh.release_pins(result), (NEW_TAG, OLD_TAG))
        self.assertEqual(result["source"]["download_url"], NEW_URL)
        self.assertEqual(result["source"]["service_start"], "2026-12-23")
        self.assertEqual(result["source"]["service_end"], "2027-07-02")
        self.assertEqual(result["licence"], self.original["licence"])

    def test_does_not_overwrite_concurrent_configuration_or_newer_release(self):
        edits = (
            ("source date", lambda d: d["source"].update(service_end="2027-08-03")),
            ("resolved URL", lambda d: d["source"].update(download_url="https://example.test/other.zip")),
            ("licence", lambda d: d["licence"].update(identifier="changed")),
            ("transport scope", lambda d: d.update(transport_scope="changed")),
            ("attribution", lambda d: d.update(attribution="changed")),
            ("disabled", lambda d: d.update(enabled_for_mirroring=False)),
            ("newer release", lambda d: d["release_asset"].update(tag="gtfs-LU-20261225-abcdef12")),
            ("rollback metadata", lambda d: d["previous_release_asset"].update(sha256="new-checksum")),
        )
        for field, edit in edits:
            with self.subTest(field=field):
                expected = copy.deepcopy(self.original)
                edit(expected)
                self.latest["datasets"] = [copy.deepcopy(expected)]
                self.assertEqual(self.merge(), expected)

    def test_failed_zip_keeps_source_dates_and_rollback(self):
        result = refresh.luxembourg_dataset(self.run)
        result["release_asset"] = copy.deepcopy(self.original["release_asset"])
        result["previous_release_asset"] = copy.deepcopy(self.original["previous_release_asset"])
        result["last_attempt"] = {"result": "failed"}
        merged = self.merge()
        self.assertEqual(refresh.release_pins(merged), (OLD_TAG, OLDER_TAG))
        self.assertEqual(merged["source"], self.original["source"])
        self.assertEqual(merged["last_attempt"]["result"], "failed")

    def test_non_luxembourg_merge_still_rejects_source_date_change(self):
        latest = copy.deepcopy(self.original)
        latest["country_code"] = "AT"
        update = copy.deepcopy(latest)
        update["source"]["service_end"] = "2027-02-01"
        update["release_asset"] = {"tag": "replacement"}
        result = refresh.merge_runtime_manifest({"datasets": [copy.deepcopy(latest)]}, {"datasets": [update]}, None)
        self.assertEqual(result["datasets"][0], latest)

    def test_pruning_keeps_new_pin_and_rollback(self):
        merged = refresh.merge_runtime_manifest(self.latest, self.run, self.original)
        data = [dict(tagName=t, createdAt=str(i)) for i, t in enumerate((OLDER_TAG, OLD_TAG, NEW_TAG))]
        with patch.object(refresh, "run_gh", return_value=SimpleNamespace(stdout=json.dumps(data))) as gh:
            refresh.prune_releases(merged, skip_countries={"LU"})
            self.assertEqual(gh.call_count, 1)
            refresh.prune_synced_luxembourg(merged, self.run)
            deletions = [c.args[0][2] for c in gh.call_args_list if c.args[0][1] == "delete"]
        self.assertEqual(deletions, [OLDER_TAG])

    def test_push_retries_do_not_prune_lu_until_success(self):
        def simulate(codes):
            calls = []
            with tempfile.TemporaryDirectory() as tmp:
                manifest = Path(tmp) / "manifest.json"
                def git(args, **kwargs):
                    if args[1] == "reset":
                        manifest.write_text(json.dumps({"datasets": [self.original]}))
                    if args[1] == "push":
                        code = next(codes)
                        calls.append(("push", code))
                        return SimpleNamespace(returncode=code, stdout="", stderr="race")
                    return SimpleNamespace(returncode=int(args[1] == "diff"))
                def prune(_, **kwargs):
                    calls.append(("prune", kwargs))
                with patch.object(refresh, "MANIFEST_PATH", manifest), patch.object(
                    refresh.subprocess, "run", side_effect=git
                ), patch.object(refresh, "prune_releases", side_effect=prune):
                    try:
                        refresh.sync_manifest_to_main(self.run, self.original)
                    except RuntimeError as err:
                        self.assertIn("three concurrent-update retries", str(err))
            return calls
        self.assertEqual(simulate(iter([1, 0])), [
            ("prune", {"skip_countries": {"LU"}}), ("push", 1),
            ("prune", {"skip_countries": {"LU"}}), ("push", 0),
            ("prune", {"only_countries": {"LU"}}),
        ])
        self.assertFalse(any("only_countries" in v for k, v in simulate(iter([1, 1, 1])) if k == "prune"))

    def test_prune_skips_unpromoted_candidate(self):
        with patch.object(refresh, "prune_releases") as prune:
            refresh.prune_synced_luxembourg(self.latest, self.run)
        prune.assert_not_called()

    @unittest.skipUnless(os.environ.get("LU_GTFS_ZIP"), "set LU_GTFS_ZIP to the official 24 Dec 2026 archive")
    def test_official_zip_through_publisher_without_github_writes(self):
        vendor = Path(os.environ["LU_GTFS_ZIP"]).read_bytes()
        self.assertEqual(hashlib.sha256(vendor).hexdigest(),
                         "d7ffe53db945587644a0dd9a5e5b1b4a4cd853b7e3a69b260fa5297575b8c832")
        catalogue = {"resources": [{"url": NEW_URL, "title": NEW_URL.rsplit("/", 1)[-1],
                                    "created_at": "2026-12-24T06:07:36Z", "filesize": len(vendor)}]}
        payloads = [(json.dumps(catalogue).encode(), "catalogue", None), (vendor, NEW_URL, None)]
        result = copy.deepcopy(self.original)

        class FrozenDateTime(dt.datetime):
            @classmethod
            def now(cls, tz=None):
                return cls(2026, 12, 24, 11, 0, tzinfo=tz)

        with tempfile.TemporaryDirectory() as tmp, patch.object(
            refresh, "dt", SimpleNamespace(datetime=FrozenDateTime, timezone=dt.timezone, date=dt.date)
        ), patch.object(refresh, "DIST", Path(tmp)), patch.object(
            refresh, "release_asset_exists", return_value=True
        ), patch.object(refresh, "fetch_bytes", side_effect=payloads), patch.object(
            refresh.subprocess, "run", return_value=SimpleNamespace(returncode=1)
        ), patch.object(refresh, "run_gh") as gh:
            self.assertTrue(refresh.publish_dataset(result, "20261224"))
            gh.assert_called_once()
            self.assertEqual(gh.call_args.args[0][:2], ["release", "create"])
            asset = result["release_asset"]
            self.assertEqual(asset["rail_route_count"], 5)
            self.assertEqual(asset["service_end"], "2027-07-02")
            self.assertEqual(asset["source_url"], NEW_URL)
            with zipfile.ZipFile(Path(tmp) / asset["name"]) as archive:
                def rows(name):
                    return list(csv.DictReader(io.TextIOWrapper(archive.open(name + ".txt"), encoding="utf-8-sig")))
                service_date = "20270104"
                active = {r["service_id"] for r in rows("calendar")
                          if r["start_date"] <= service_date <= r["end_date"] and r["monday"] == "1"}
                for r in rows("calendar_dates"):
                    if r["date"] == service_date:
                        (active.add if r["exception_type"] == "1" else active.discard)(r["service_id"])
                trips = {t["trip_id"] for t in rows("trips")
                         if t["service_id"] in active and t["trip_short_name"] == "05115"}
                stops = {(s["trip_id"], s["stop_id"]): s for s in rows("stop_times")
                         if s["trip_id"] in trips}
                self.assertTrue(any(
                    stops.get((t, "000200405060"), {}).get("departure_time") == "10:33:00"
                    and stops.get((t, "000180703009"), {}).get("arrival_time") == "11:02:00"
                    for t in trips
                ))
        merged = refresh.merge_runtime_manifest(self.latest, {"datasets": [result]}, self.original)
        lu = refresh.luxembourg_dataset(merged)
        self.assertEqual(refresh.release_pins(lu), (asset["tag"], OLD_TAG))
        self.assertEqual(lu["source"]["service_end"], "2027-07-02")


if __name__ == "__main__":
    unittest.main()
