"""Filter normalized Jira issue records by an inclusive reporting period.

Date-only event values are treated as local calendar dates. Timestamp values
must include an explicit UTC offset; naive timestamps are rejected rather than
being assigned an assumed time zone. Non-UTC IANA zones require time-zone data
to be available to the Python installation.
"""

import argparse
import json
import os
import sys
from datetime import date, datetime, timezone, tzinfo
from pathlib import Path
from typing import Any, Sequence
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


class ReportingDataError(ValueError):
    """Raised when reporting dates, time zones, or input data are invalid."""


EVENT_DATE_FIELDS = (
    ("created_at", "creation"),
    ("updated_at", "update"),
    ("resolved_at", "resolution"),
)


def parse_reporting_date(value: str, argument_name: str) -> date:
    """Parse a CLI reporting boundary in the required YYYY-MM-DD format."""
    try:
        parsed = date.fromisoformat(value)
    except ValueError as error:
        raise ReportingDataError(
            f"{argument_name} must be a valid date in YYYY-MM-DD format"
        ) from error

    if parsed.isoformat() != value:
        raise ReportingDataError(
            f"{argument_name} must be in YYYY-MM-DD format"
        )
    return parsed


def get_reporting_timezone(name: str) -> tzinfo:
    """Return an IANA time zone, with a built-in fallback for UTC."""
    if name == "UTC":
        return timezone.utc

    try:
        return ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError) as error:
        raise ReportingDataError(
            f"Time zone {name!r} is invalid or unavailable. "
            "Use an installed IANA time zone; this Python installation may "
            "require system time-zone data."
        ) from error


def parse_event_reporting_date(
    value: Any, reporting_timezone: tzinfo, context: str
) -> date:
    """Validate an event date and return its local reporting calendar date."""
    if not isinstance(value, str):
        raise ReportingDataError(f"{context} must be an ISO 8601 string")

    try:
        parsed_date = date.fromisoformat(value)
    except ValueError:
        parsed_date = None

    if parsed_date is not None and parsed_date.isoformat() == value:
        return parsed_date

    timestamp_value = value[:-1] + "+00:00" if value.endswith("Z") else value
    try:
        parsed_timestamp = datetime.fromisoformat(timestamp_value)
    except ValueError as error:
        raise ReportingDataError(
            f"{context} must be a valid ISO 8601 date or timestamp"
        ) from error

    if (
        parsed_timestamp.tzinfo is None
        or parsed_timestamp.utcoffset() is None
    ):
        raise ReportingDataError(
            f"{context} is a timezone-naive timestamp; include an explicit "
            "UTC offset (for example, +00:00 or Z)"
        )

    return parsed_timestamp.astimezone(reporting_timezone).date()


def _matched_event(
    event_type: str,
    field: str,
    source_value: str,
    event_date: date,
    **details: Any,
) -> dict[str, Any]:
    """Build a JSON-serializable audit record for a matched event."""
    return {
        "event_type": event_type,
        "field": field,
        "event_date": event_date.isoformat(),
        "source_value": source_value,
        **details,
    }


def filter_issues(
    issues: Sequence[Any],
    start_date: date,
    end_date: date,
    reporting_timezone: tzinfo,
) -> list[dict[str, Any]]:
    """Return validated issues with at least one event in the period."""
    if start_date > end_date:
        raise ReportingDataError("start date must be on or before end date")

    matching_issues: list[dict[str, Any]] = []
    for issue_index, issue in enumerate(issues):
        if not isinstance(issue, dict):
            raise ReportingDataError(f"issues[{issue_index}] must be an object")

        issue_key = issue.get("key")
        if not isinstance(issue_key, str) or not issue_key.strip():
            raise ReportingDataError(
                f"issues[{issue_index}].key must be a non-empty string"
            )

        matched_events: list[dict[str, Any]] = []
        for field, event_type in EVENT_DATE_FIELDS:
            source_value = issue.get(field)
            if source_value is None:
                continue

            event_date = parse_event_reporting_date(
                source_value,
                reporting_timezone,
                f"issue {issue_key!r}.{field}",
            )
            if start_date <= event_date <= end_date:
                matched_events.append(
                    _matched_event(
                        event_type, field, source_value, event_date
                    )
                )

        changes = issue.get("sprint_membership_changes")
        if changes is not None:
            if not isinstance(changes, list):
                raise ReportingDataError(
                    f"issue {issue_key!r}.sprint_membership_changes "
                    "must be an array"
                )

            for change_index, change in enumerate(changes):
                if not isinstance(change, dict):
                    raise ReportingDataError(
                        f"issue {issue_key!r}.sprint_membership_changes"
                        f"[{change_index}] must be an object"
                    )
                if "changed_at" not in change or change["changed_at"] is None:
                    raise ReportingDataError(
                        f"issue {issue_key!r}.sprint_membership_changes"
                        f"[{change_index}].changed_at is required"
                    )

                source_value = change["changed_at"]
                event_date = parse_event_reporting_date(
                    source_value,
                    reporting_timezone,
                    f"issue {issue_key!r}.sprint_membership_changes"
                    f"[{change_index}].changed_at",
                )
                if start_date <= event_date <= end_date:
                    metadata = {
                        key: value for key, value in change.items()
                        if key != "changed_at"
                    }
                    matched_events.append(
                        _matched_event(
                            "sprint_membership_change",
                            "sprint_membership_changes",
                            source_value,
                            event_date,
                            change_index=change_index,
                            sprint_metadata=metadata,
                        )
                    )

        if matched_events:
            matching_issues.append(
                {"issue": issue, "matched_events": matched_events}
            )

    return matching_issues


def load_input(path: Path) -> dict[str, Any]:
    """Load a JSON object containing an issues array from the given path."""
    try:
        with path.open("r", encoding="utf-8-sig") as input_file:
            data = json.load(input_file)
    except OSError as error:
        raise ReportingDataError(f"cannot read input file {path}: {error}") from error
    except UnicodeError as error:
        raise ReportingDataError(f"input file {path} is not valid UTF-8") from error
    except json.JSONDecodeError as error:
        raise ReportingDataError(
            f"invalid JSON in {path} at line {error.lineno}, "
            f"column {error.colno}: {error.msg}"
        ) from error

    if not isinstance(data, dict):
        raise ReportingDataError("input JSON must contain an object")
    if "issues" not in data or not isinstance(data["issues"], list):
        raise ReportingDataError("input JSON must contain an 'issues' array")
    return data


def build_report(
    data: dict[str, Any],
    start_date: date,
    end_date: date,
    timezone_name: str,
) -> dict[str, Any]:
    """Build the deterministic report object from validated input data."""
    if start_date > end_date:
        raise ReportingDataError("start date must be on or before end date")

    reporting_timezone = get_reporting_timezone(timezone_name)
    matching_issues = filter_issues(
        data["issues"], start_date, end_date, reporting_timezone
    )
    return {
        "reporting_period": {
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
        },
        "timezone": timezone_name,
        "input_issue_count": len(data["issues"]),
        "matching_issue_count": len(matching_issues),
        "matching_issues": matching_issues,
    }


def ensure_output_is_not_input(input_path: Path, output_path: Path) -> None:
    """Prevent an output path from replacing or truncating the input file."""
    if input_path.resolve() == output_path.resolve():
        raise ReportingDataError("output path must not be the input file")
    if output_path.exists() and os.path.samefile(input_path, output_path):
        raise ReportingDataError("output path must not be the input file")


def main(argv: Sequence[str] | None = None) -> int:
    """Run the reporting-period filter CLI."""
    parser = argparse.ArgumentParser(
        description="Filter normalized Jira issues by reporting-period events."
    )
    parser.add_argument("--input", required=True, type=Path, help="input JSON path")
    parser.add_argument(
        "--start-date",
        required=True,
        help="inclusive reporting start date (YYYY-MM-DD)",
    )
    parser.add_argument(
        "--end-date",
        required=True,
        help="inclusive reporting end date (YYYY-MM-DD)",
    )
    parser.add_argument(
        "--timezone",
        default="UTC",
        help="IANA time zone for reporting dates (default: UTC)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="output JSON path (default: write to stdout)",
    )
    args = parser.parse_args(argv)

    try:
        start_date = parse_reporting_date(args.start_date, "--start-date")
        end_date = parse_reporting_date(args.end_date, "--end-date")
        if start_date > end_date:
            raise ReportingDataError(
                "--start-date must be on or before --end-date"
            )
        data = load_input(args.input)
        report = build_report(
            data, start_date, end_date, args.timezone
        )
        output = json.dumps(report, indent=2, ensure_ascii=False) + "\n"

        if args.output is None:
            sys.stdout.write(output)
        else:
            ensure_output_is_not_input(args.input, args.output)
            with args.output.open("w", encoding="utf-8", newline="\n") as output_file:
                output_file.write(output)
    except (OSError, ReportingDataError) as error:
        parser.error(str(error))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
