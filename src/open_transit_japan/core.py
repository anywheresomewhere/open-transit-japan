"""Service-day time and CSV-to-JSON utilities."""

import csv
import json
import re
from pathlib import Path

def gtfs_seconds(value):
    """Convert a GTFS service-day time to seconds, including times past midnight."""
    if not re.fullmatch(r"[0-9]+:[0-5][0-9]:[0-5][0-9]", value):
        raise ValueError("invalid GTFS time")
    hours, minutes, seconds = map(int, value.split(":"))
    return hours * 3600 + minutes * 60 + seconds


def read_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError("CSV requires unique column names")
        rows = list(reader)
        if any(None in row or None in row.values() for row in rows):
            raise ValueError("CSV row has a different number of fields")
        return rows


def csv_to_json(source, destination):
    Path(destination).write_text(json.dumps(read_csv(source), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


