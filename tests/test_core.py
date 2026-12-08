import json
import tempfile
import unittest
from pathlib import Path
from open_transit_japan.core import csv_to_json, gtfs_seconds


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

    def test_invalid_csv(self):
        with tempfile.TemporaryDirectory() as d:
            source, target = Path(d) / "in.csv", Path(d) / "out.json"
            source.write_text("id,id\n1,2\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                csv_to_json(source, target)

    def test_validator_disabled(self):
        import open_transit_japan.core as core
        self.assertFalse(hasattr(core, "validate_gtfs"))


if __name__ == "__main__":
    unittest.main()
