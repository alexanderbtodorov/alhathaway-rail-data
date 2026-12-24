"""Protect verified ZIP members without depending on trailing NUL bytes."""

import copy
import hashlib
import io
import os
from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from scripts import refresh_gtfs as refresh


class RailZipDeliveryTests(unittest.TestCase):
    def test_delivery_comment_keeps_original_member_and_metadata(self):
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as z:
            z.writestr("trips.txt", b"route_id,trip_id,service_id\n1,2,3\n")
        original = buffer.getvalue()
        self.assertNotEqual(original.rstrip(b"\x00"), original)
        updated = refresh.transport_safe_zip(original)
        self.assertEqual(updated.rstrip(b"\x00"), updated)
        self.assertEqual(refresh.transport_safe_zip(updated), updated)
        with zipfile.ZipFile(io.BytesIO(original)) as a, zipfile.ZipFile(io.BytesIO(updated)) as b:
            self.assertEqual(a.namelist(), b.namelist())
            self.assertEqual(a.read("trips.txt"), b.read("trips.txt"))
            self.assertEqual(b.comment, refresh.DELIVERY_ZIP_COMMENT)
            self.assertIsNone(b.testzip())

    def test_repack_rejects_bad_hash_without_fabricating_bytes(self):
        asset = {
            "url": "https://github.com/alexanderbtodorov/alhathaway-rail-data/releases/download/gtfs-LU-20261224-12345678/gtfs-LU-20261224.zip",
            "size_bytes": 4,
            "sha256": hashlib.sha256(b"good").hexdigest(),
        }
        with patch.object(refresh, "fetch_bytes", return_value=(b"evil", asset["url"], None)):
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                refresh.pull_verified_release_for_repack(asset, 5000)

    @unittest.skipUnless(os.environ.get("LU_RELEASE_ZIP"), "set LU_RELEASE_ZIP to a validated Luxembourg release")
    def test_repack_reuses_verified_asset_and_preserves_backup_and_source_time(self):
        payload = Path(os.environ["LU_RELEASE_ZIP"]).read_bytes()
        asset = {
            "tag": "gtfs-LU-20261224-12345678",
            "url": "https://github.com/alexanderbtodorov/alhathaway-rail-data/releases/download/gtfs-LU-20261224-12345678/gtfs-LU-20261224.zip",
            "name": "gtfs-LU-20261224.zip",
            "source_url": "https://download.data.public.lu/source.zip",
            "service_end": "2027-07-02",
            "size_bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
        }
        source={"last_checked_at":"2026-12-24T11:31:37Z",
                "max_download_bytes": 50000000,"check_interval_days":1}
        dataset={"country_code":"LU","country_name":"Luxembourg","release_asset":copy.deepcopy(asset),
                 "source":copy.deepcopy(source)}
        with tempfile.TemporaryDirectory() as tmp, patch.object(refresh, "DIST", Path(tmp)), patch.object(
            refresh, "release_asset_exists", return_value=True
        ), patch.object(
            refresh, "fetch_bytes", return_value=(payload, asset["url"], None)
        ) as fetch, patch.object(
            refresh.subprocess, "run", return_value=SimpleNamespace(returncode=1)
        ), patch.object(refresh, "run_gh") as gh, patch.object(refresh,"resolve_url") as resolver:
            self.assertTrue(refresh.publish_dataset(dataset, "20261224"))
            resolver.assert_not_called()
            fetch.assert_called_once_with(asset["url"], 50000000)
            self.assertEqual(gh.call_args.args[0][:2], ["release", "create"])
            self.assertEqual(dataset["source"], source)
            self.assertEqual(dataset["previous_release_asset"], asset)
            self.assertEqual(dataset["release_asset"]["source_url"], asset["source_url"])
            self.assertTrue(dataset["release_asset"]["archive_transport_comment"])


if __name__ == "__main__":
    unittest.main()
