"""GTFS service-date rules for caller-provided calendar records."""

from datetime import date, datetime


def service_runs(service_id, day, calendar_rows, exception_rows):
    """Check a service on a date; exception rows override the weekly calendar."""
    if not isinstance(day, date) or isinstance(day, datetime):
        raise ValueError("day must be a date")
    matching = [r for r in exception_rows if r.get("service_id") == service_id and r.get("date") == day.strftime("%Y%m%d")]
    if len(matching) > 1:
        raise ValueError("duplicate service date exception")
    if matching:
        kind = matching[0].get("exception_type")
        if kind not in ("1", "2"):
            raise ValueError("invalid exception type")
        return kind == "1"
    rules = [r for r in calendar_rows if r.get("service_id") == service_id]
    if len(rules) > 1:
        raise ValueError("duplicate calendar service")
    if not rules:
        return False
    row = rules[0]
    try:
        start = datetime.strptime(row["start_date"], "%Y%m%d").date()
        end = datetime.strptime(row["end_date"], "%Y%m%d").date()
        flag = row[("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")[day.weekday()]]
    except (KeyError, ValueError) as exc:
        raise ValueError("invalid calendar row") from exc
    if flag not in ("0", "1") or start > end:
        raise ValueError("invalid calendar row")
    return start <= day <= end and flag == "1"
