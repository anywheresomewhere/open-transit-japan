import csv
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from open_transit_japan.core import csv_to_json, gtfs_seconds, validate_gtfs


class TestTransit(unittest.TestCase):
    def test_time(self):
        self.assertEqual(gtfs_seconds("25:30:00"), 91800)
        with self.assertRaises(ValueError):
            gtfs_seconds("25:60:00")

    def test_csv_json(self):
        with tempfile.TemporaryDirectory() as d:
            source, target = Path(d) / "in.csv", Path(d) / "out.json"
            source.write_text('id,name\n01,"駅, A"\n', encoding="utf-8")
            csv_to_json(source, target)
            self.assertEqual(json.loads(target.read_text(encoding="utf-8")), [{"id": "01", "name": "駅, A"}])

    def test_gtfs_checks(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "synthetic.zip"
            with zipfile.ZipFile(path, "w") as z:
                z.writestr("agency.txt", "agency_name,agency_url,agency_timezone\nExample,https://example.com,Asia/Tokyo\n")
                z.writestr("stops.txt", "stop_id,stop_name\na,One\na,Two\n")
                z.writestr("routes.txt", "route_id,route_type\nr,3\n")
                z.writestr("trips.txt", "route_id,service_id,trip_id\nr,s,t\n")
                z.writestr("stop_times.txt", "trip_id,stop_id,stop_sequence,arrival_time\nt,a,1,25:70:00\n")
            issues = validate_gtfs(path)
            self.assertTrue(any("duplicate stop_id" in x for x in issues))
            self.assertTrue(any("invalid arrival_time" in x for x in issues))
            self.assertEqual(len(issues), 2)

    def test_missing_files(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "empty.zip"
            with zipfile.ZipFile(path, "w"):
                pass
            self.assertEqual(len(validate_gtfs(path)), 5)


if __name__ == "__main__":
    unittest.main()
