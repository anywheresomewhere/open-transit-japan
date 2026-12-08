"""GTFS table checks and lossless CSV/JSON conversion."""

import csv
import io
import json
import re
import zipfile
from pathlib import Path

# Required columns for the deliberately limited checks, not a full GTFS validator.
TABLES = {
    "agency.txt": ("agency_name", "agency_url", "agency_timezone"),
    "stops.txt": ("stop_id", "stop_name"),
    "routes.txt": ("route_id", "route_type"),
    "trips.txt": ("route_id", "service_id", "trip_id"),
    "stop_times.txt": ("trip_id", "stop_id", "stop_sequence"),
}
IDS = {"stops.txt": "stop_id", "routes.txt": "route_id", "trips.txt": "trip_id"}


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


def validate_gtfs(path):
    """Return issues from a small subset of GTFS checks; no data is extracted."""
    issues = []
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        for name, required in TABLES.items():
            if names.count(name) != 1:
                issues.append(f"{name}: missing or duplicate file")
                continue
            with archive.open(name) as raw, io.TextIOWrapper(raw, encoding="utf-8-sig", newline="") as stream:
                reader = csv.DictReader(stream)
                header = reader.fieldnames or []
                if len(header) != len(set(header)):
                    issues.append(f"{name}: duplicate column")
                    continue
                missing = [col for col in required if col not in header]
                if missing:
                    issues.append(f"{name}: missing columns: {', '.join(missing)}")
                    continue
                seen = set()
                for line, row in enumerate(reader, 2):
                    if None in row or None in row.values():
                        issues.append(f"{name}:{line}: wrong number of fields")
                        continue
                    for col in required:
                        if not row[col].strip():
                            issues.append(f"{name}:{line}: empty {col}")
                    key = IDS.get(name)
                    if key and row[key]:
                        if row[key] in seen:
                            issues.append(f"{name}:{line}: duplicate {key}")
                        seen.add(row[key])
                    if name == "stop_times.txt":
                        for col in ("arrival_time", "departure_time"):
                            if row.get(col):
                                try:
                                    gtfs_seconds(row[col])
                                except ValueError:
                                    issues.append(f"{name}:{line}: invalid {col}")
    return issues
