# Open Transit Japan

An early-stage, offline-first Python toolkit for working with transit data. It has no connection to any private project and has no runtime dependencies. It currently provides a few GTFS ZIP checks, service-day time and calendar functions, ODPT JSON parsing and station normalization, and CSV-to-JSON conversion. It is not a complete GTFS or GTFS-JP validator: optional and conditional requirements, references, service calendars and Japanese extensions are not fully checked. The checks assume conventional fixed-route stop IDs and stop names and can report false positives for other GTFS configurations. Use the [canonical GTFS validator](https://github.com/MobilityData/gtfs-validator) for comprehensive validation.

## Install

Requires Python 3.10 or newer. From a local checkout:

```sh
python -m pip install .
```

PyPI publication has not happened; package name availability has not been verified.

## Use

```sh
open-transit-japan time 25:30:00
open-transit-japan validate path/to/feed.zip
open-transit-japan csv-to-json input.csv output.json
```

Validation exits 0 when its limited checks find no issues, 1 when they do, and 2 on an input error. A clean result is not proof of validity. CSV conversion preserves values as strings but is not a reversible representation of CSV formatting. The destination is overwritten. Process only ZIP/CSV data you trust; large inputs can consume substantial memory or time.

```python
from open_transit_japan.core import gtfs_seconds, validate_gtfs

assert gtfs_seconds("25:30:00") == 91800
issues = validate_gtfs("feed.zip")

from open_transit_japan.odpt import normalize_odpt_station
station = normalize_odpt_station({"owl:sameAs": "example:station", "odpt:stationTitle": {"ja": "架空駅"}})
```

## Data and privacy

No transit feeds, keys, API calls or servers are included. Code is MIT licensed; each transit dataset has its own terms. Verify permission before using or sharing data. Tests use synthetic data. This project has no verified external users or contributions yet.

## Status and contributing

This is a local pre-release. ODPT API access, JSON-to-CSV, full GTFS-JP normalization and comprehensive validation are not implemented. ODPT JSON parsing accepts files supplied by the user and makes no network request. Please evaluate the existing ecosystem and discuss a concrete need before adding features. Run tests with `python -m unittest discover -s tests -v` after installation. See [Japanese](docs/README.ja.md) and [Korean](docs/README.ko.md).
