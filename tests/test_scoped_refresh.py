import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import refresh_gtfs as refresh


class ScopedRefreshTests(unittest.TestCase):
    def choose(self, message, event="push"):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "event.json"
            file.write_text(json.dumps({"head_commit": {"message": message}}))
            with patch.dict(os.environ, {"GITHUB_EVENT_NAME": event, "GITHUB_EVENT_PATH": str(file)}):
                return refresh.selected_push_countries()

    def test_scoped_push_preserves_priority_and_removes_duplicates(self):
        self.assertEqual(self.choose("Deploy verified sources\n\nRail-Refresh-Countries: HU, AT, IT, LU, AT"),
                         ("HU", "AT", "IT", "LU"))

    def test_normal_push_and_schedule_keep_regular_refresh(self):
        self.assertIsNone(self.choose("Normal refresh"))
        self.assertIsNone(self.choose("Rail-Refresh-Countries: LU", "schedule"))

    def test_malformed_and_repeated_trailer_fail_closed(self):
        for message in (
            "Rail-Refresh-Countries:", "Rail-Refresh-Countries: LU, *",
            "Rail-Refresh-Countries: LU\nRail-Refresh-Countries: AT",
        ):
            with self.subTest(message=message), self.assertRaises(ValueError):
                self.choose(message)

    def test_scope_keeps_other_manifest_metadata_and_requires_enabled_country(self):
        manifest = {"schema_version": 1, "datasets": [
            {"country_code": "CA", "enabled_for_mirroring": True},
            {"country_code": "LU", "enabled_for_mirroring": True},
            {"country_code": "IT", "enabled_for_mirroring": True},
            {"country_code": "HU", "enabled_for_mirroring": False},
        ]}
        with self.assertRaises(ValueError):
            refresh.limit_manifest_datasets(manifest, ("IT", "HU"))
        refresh.limit_manifest_datasets(manifest, ("IT", "LU"))
        self.assertEqual([x["country_code"] for x in manifest["datasets"]], ["IT", "LU"])
        self.assertEqual(manifest["schema_version"], 1)


if __name__ == "__main__":
    unittest.main()
