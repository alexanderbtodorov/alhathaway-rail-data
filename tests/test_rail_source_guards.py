import datetime as dt
import io
import unittest
from types import SimpleNamespace
import urllib.error
from unittest.mock import patch
import zipfile

from scripts import refresh_gtfs as refresh


class NewSourceGuardTests(unittest.TestCase):
    def test_swedish_keyless_archive_handles_month_boundary(self):
        class Clock(dt.datetime):
            @classmethod
            def now(cls, tz=None):
                return cls(2027, 1, 2, tzinfo=tz)

        base = "https://data.samtrafiken.se/trafiklab/gtfs-sverige-2/"
        january, december = base + "2027/01/", base + "2026/12/"
        previous = b'<a href="sweden-20261230.zip"><a href="sweden-20261231.zip"><a href="sweden-20270109.zip">'
        with patch.object(refresh, "dt", SimpleNamespace(datetime=Clock, timezone=dt.timezone, timedelta=dt.timedelta)), patch.object(
            refresh, "fetch_bytes", side_effect=[urllib.error.HTTPError(january, 404, "", None, None), (previous, december, None)]
        ) as fetch:
            source = {"resolver":"samtrafiken_sverige2_archive"}
            self.assertEqual(refresh.resolve_url({"source": source}), (december + "sweden-20261231.zip", "2026-12-31"))
            self.assertEqual(fetch.call_count, 2)

    def test_calendar_cap_excludes_placeholder_and_late_exceptions(self):
        stream = io.BytesIO()
        rows = {
            "agency.txt": "agency_id,agency_name,agency_url,agency_timezone\n4,Example,https://example.test,Europe/Istanbul\n",
            "routes.txt": "route_id,agency_id,route_type\nr,4,2\n",
            "trips.txt": "route_id,service_id,trip_id\nr,s,t\n",
            "stops.txt": "stop_id,stop_name,stop_lat,stop_lon\na,A,37,37\nb,B,38,38\n",
            "stop_times.txt": "trip_id,stop_id,stop_sequence,arrival_time,departure_time\nt,a,1,10:00:00,10:00:00\nt,b,2,10:15:00,10:15:00\n",
            "calendar.txt": "service_id,monday,tuesday,wednesday,thursday,friday,saturday,sunday,start_date,end_date\ns,1,1,1,1,1,1,1,20170101,21000101\n",
            "calendar_dates.txt": "service_id,date,exception_type\ns,20270105,2\ns,20270118,2\n",
            "feed_info.txt": "feed_publisher_name,feed_publisher_url,feed_lang,feed_end_date\nDemo,https://example.test,tr,21000101\n",
        }
        with zipfile.ZipFile(stream, "w") as archive:
            for name, body in rows.items():
                archive.writestr(name, body)
        data, _ = refresh.filter_rail_gtfs(stream.getvalue(), service_end_cap="2027-01-17", service_start_floor="2026-12-24")
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            self.assertIn(b"20270117", archive.read("calendar.txt"))
            self.assertIn(b"20270117", archive.read("feed_info.txt"))
            self.assertIn(b"20270105", archive.read("calendar_dates.txt"))
            self.assertNotIn(b"20270118", archive.read("calendar_dates.txt"))
        self.assertEqual(refresh.validate_gtfs(data)["service_end"], "2027-01-17")
        self.assertEqual(refresh.validate_gtfs(data)["service_start"], "2026-12-24")


if __name__ == "__main__":
    unittest.main()
