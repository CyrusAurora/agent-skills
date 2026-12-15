#!/usr/bin/env python3
"""Calculate elapsed time inside confirmed weekday work windows."""

from __future__ import annotations

import argparse
import json
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def parse_window(raw: str) -> tuple[time, time]:
    try:
        start_raw, end_raw = raw.split("-", 1)
        start = time.fromisoformat(start_raw)
        end = time.fromisoformat(end_raw)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("window must look like 08:30-12:00") from exc
    if start >= end:
        raise argparse.ArgumentTypeError("window start must be earlier than end")
    return start, end


def business_hours(
    start: datetime,
    end: datetime,
    windows: list[tuple[time, time]],
    weekdays: set[int],
    excluded_dates: set[date],
    timezone_name: str | None = None,
) -> float:
    if start.tzinfo is None or end.tzinfo is None:
        raise ValueError("start and end must include timezone offsets")
    if timezone_name:
        try:
            local_timezone = ZoneInfo(timezone_name)
        except ZoneInfoNotFoundError as exc:
            raise ValueError(f"unknown IANA timezone: {timezone_name}") from exc
        start = start.astimezone(local_timezone)
        end = end.astimezone(local_timezone)
    else:
        local_timezone = start.tzinfo
        if start.utcoffset() != end.utcoffset():
            raise ValueError("timezone_name is required when UTC offsets change")
        if start.tzinfo != end.tzinfo:
            end = end.astimezone(local_timezone)
    if end < start:
        raise ValueError("end must not be earlier than start")

    total_seconds = 0.0
    current = start.date()
    while current <= end.date():
        if current.weekday() in weekdays and current not in excluded_dates:
            for window_start, window_end in windows:
                lower = datetime.combine(current, window_start, tzinfo=local_timezone)
                upper = datetime.combine(current, window_end, tzinfo=local_timezone)
                overlap = min(end, upper) - max(start, lower)
                total_seconds += max(0.0, overlap.total_seconds())
        current += timedelta(days=1)
    return round(total_seconds / 3600, 2)


def main() -> int:
    parser = argparse.ArgumentParser(description="Calculate work-window duration for one ticket.")
    parser.add_argument("--start", required=True, help="ISO-8601 timestamp with timezone")
    parser.add_argument("--end", required=True, help="ISO-8601 timestamp with timezone")
    parser.add_argument(
        "--timezone", required=True,
        help="IANA business timezone, for example Asia/Shanghai or America/New_York",
    )
    parser.add_argument(
        "--window", action="append", type=parse_window, required=True,
        help="Daily work window; repeat for split shifts, for example 08:30-12:00",
    )
    parser.add_argument(
        "--weekday", action="append", type=int, default=None,
        help="Included weekday, Monday=0 through Sunday=6; defaults to 0-4",
    )
    parser.add_argument(
        "--exclude-date", action="append", type=date.fromisoformat, default=[],
        help="Excluded local date in YYYY-MM-DD; repeat as needed",
    )
    args = parser.parse_args()
    try:
        start = datetime.fromisoformat(args.start.replace("Z", "+00:00"))
        end = datetime.fromisoformat(args.end.replace("Z", "+00:00"))
        weekdays = set(args.weekday if args.weekday is not None else range(5))
        if not weekdays <= set(range(7)):
            raise ValueError("weekday values must be between 0 and 6")
        hours = business_hours(
            start, end, args.window, weekdays, set(args.exclude_date), args.timezone
        )
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps({"work_hours": hours}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
