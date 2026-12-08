"""Read and normalize ODPT JSON already obtained by the caller."""

import json
from pathlib import Path


def read_odpt(path):
    """Read a JSON array of ODPT objects without discarding source fields."""
    with Path(path).open(encoding="utf-8-sig") as stream:
        data = json.load(stream)
    if not isinstance(data, list) or any(not isinstance(item, dict) for item in data):
        raise ValueError("ODPT response must be an array of objects")
    return data


def normalize_odpt_station(record):
    """Return a minimal station view and retain the complete source record."""
    identifier = record.get("owl:sameAs")
    title = record.get("odpt:stationTitle", {})
    if not isinstance(identifier, str) or not identifier:
        raise ValueError("station is missing owl:sameAs")
    if not isinstance(title, dict):
        raise ValueError("station title must be a language map")
    return {"id": identifier, "names": dict(title), "source": dict(record)}
