import csv
import unittest
from pathlib import Path

from timeline import timeline


class TimelineTests(unittest.TestCase):
    def test_reversed_lab_records(self):
        with Path(__file__).with_name("alerts.csv").open(encoding="utf-8") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual([(ms, r["rule"]) for ms, r in timeline(reversed(rows))],
                         [(0, "110100"), (560, "60122")])

    def test_minute_boundary(self):
        rows = [{"utc": "10:59:59.990"}, {"utc": "11:00:00.005"}]
        self.assertEqual([ms for ms, _ in timeline(rows)], [0, 15])

    def test_invalid_time(self):
        for stamp in ("24:00:00.000", "10:00", ""):
            with self.assertRaises(ValueError):
                list(timeline([{"utc": stamp}]))

    def test_empty(self):
        self.assertEqual(list(timeline([])), [])
