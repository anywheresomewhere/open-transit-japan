"""Command-line interface."""
import argparse
import sys
import zipfile
from .core import csv_to_json, gtfs_seconds, validate_gtfs


def main():
    parser = argparse.ArgumentParser(description="Offline transit data utilities")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate", help="Run limited GTFS ZIP checks")
    validate.add_argument("zip")
    time = sub.add_parser("time", help="Convert a GTFS time to seconds")
    time.add_argument("value")
    convert = sub.add_parser("csv-to-json", help="Convert CSV rows to JSON")
    convert.add_argument("source")
    convert.add_argument("destination")
    args = parser.parse_args()
    try:
        if args.command == "validate":
            issues = validate_gtfs(args.zip)
            print("\n".join(issues) if issues else "No issues found by the limited checks.")
            return bool(issues)
        if args.command == "time":
            print(gtfs_seconds(args.value))
        else:
            csv_to_json(args.source, args.destination)
    except (OSError, ValueError, UnicodeError, zipfile.BadZipFile) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
