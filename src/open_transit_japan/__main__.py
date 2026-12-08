"""Command-line interface."""
import argparse
import sys
from .core import csv_to_json, gtfs_seconds


def main():
    parser = argparse.ArgumentParser(description="Offline transit data utilities")
    sub = parser.add_subparsers(dest="command", required=True)
    time = sub.add_parser("time", help="Convert a GTFS time to seconds")
    time.add_argument("value")
    convert = sub.add_parser("csv-to-json", help="Convert CSV rows to JSON")
    convert.add_argument("source")
    convert.add_argument("destination")
    args = parser.parse_args()
    try:
        if args.command == "time":
            print(gtfs_seconds(args.value))
        else:
            csv_to_json(args.source, args.destination)
    except (OSError, ValueError, UnicodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
