import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

from open_transit_japan.calendar import service_runs
from open_transit_japan.odpt import normalize_odpt_station, read_odpt


class TransitDataTest(unittest.TestCase):
    def test_odpt(self):
        record = {"owl:sameAs": "synthetic:station", "odpt:stationTitle": {"ja": "架空駅"}, "extra": 1}
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "station.json"
            path.write_text(json.dumps([record]), encoding="utf-8")
            self.assertEqual(normalize_odpt_station(read_odpt(path)[0])["source"], record)
            path.write_text("{}", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_odpt(path)
        with self.assertRaises(ValueError):
            normalize_odpt_station({})

    def test_calendar_exceptions(self):
        row = {"service_id": "s", "start_date": "20261201", "end_date": "20261231", "monday": "1", "tuesday": "1", "wednesday": "1", "thursday": "1", "friday": "1", "saturday": "0", "sunday": "0"}
        monday = date(2026, 12, 7)
        self.assertTrue(service_runs("s", monday, [row], []))
        exception = {"service_id": "s", "date": "20261207", "exception_type": "2"}
        self.assertFalse(service_runs("s", monday, [row], [exception]))
        self.assertTrue(service_runs("s", monday, [], [{**exception, "exception_type": "1"}]))
        with self.assertRaises(ValueError):
            service_runs("s", monday, [], [exception, exception])
