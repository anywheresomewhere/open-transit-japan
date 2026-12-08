# Open Transit Japan — v0.1.0-alpha

**Early alpha:** an offline Python toolkit for small transit-data processing tasks. APIs may change and this software is not suitable as a complete transit-data pipeline. No server or runtime dependency is required.

## Available now

- Convert a GTFS service-day time, including values after midnight, to seconds.
- Determine whether a GTFS service runs on a date using calendar and exception rows supplied by the caller.
- Read a caller-provided ODPT JSON array and extract a minimal station view while retaining its source record.
- Convert CSV rows to JSON and use the time and conversion commands from a terminal.

## Install and run

Python 3.10 or newer is required. From a local checkout:

```sh
python -m pip install .
python examples/time.py
python examples/odpt_station.py
open-transit-japan time 25:30:00
```

The examples contain only invented records. CSV conversion is available as `open-transit-japan csv-to-json input.csv output.json`; it overwrites the destination, retains cell values as strings and does not preserve original CSV formatting. Keep input and output data private. These utilities load whole inputs into memory; process only trusted, appropriately sized inputs.

## Limitations and plans

GTFS validation is **disabled** because the earlier limited checks could flag valid feeds. Use the [MobilityData GTFS Validator](https://github.com/MobilityData/gtfs-validator) instead. ODPT API authentication and downloading, timetable search, full GTFS-JP extensions, and comprehensive validation are not implemented and are possible future work, not release promises. Calendar inputs must already be parsed and malformed or incomplete data is not comprehensively validated. ODPT normalization covers only the identifier and title fields; the source object is retained.

No real API response, transit dataset, key, cache or derived data is distributed. Each dataset has its own license and may restrict use or redistribution; the MIT license applies to this repository's code only. No external users or contributions have been verified. PyPI distribution and package-name availability are not confirmed.

Run `python -m unittest discover -s tests -v` after installing the package. See [Japanese](docs/README.ja.md) and [Korean](docs/README.ko.md), and [CONTRIBUTING.md](CONTRIBUTING.md).
