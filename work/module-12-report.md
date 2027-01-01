# Module 12 Completion Report

## Instruction File
- Filename: instructions/use-filter-reporting-period.agent.md

- Apply the shared rules in [validate-reporting-data.agent.md](validate-reporting-data.agent.md) to source integrity, provenance, missing data, conflicting facts, supplemental input, and privacy.
- Use `tools/filter_reporting_period.py` when the user asks to identify normalized Jira issues with creation, update, resolution, or sprint-membership events within a specified reporting period.

- Require an input JSON file containing an `issues` array.
- Require an inclusive start date and end date in `YYYY-MM-DD` format.
- Accept an optional IANA reporting timezone; default to `UTC`.
- If the input file or reporting-period boundaries are unavailable, ask the user for the missing information rather than fabricating records or dates.

- Run this command from the repository root:
  `python tools/filter_reporting_period.py --input <input.json> --start-date <YYYY-MM-DD> --end-date <YYYY-MM-DD> --timezone <IANA_TIMEZONE> --output <output.json>`
- `--output` is optional; when omitted, the script writes the JSON report to stdout.
- If a non-UTC IANA timezone is unavailable on Windows, install timezone data with:
  `python -m pip install tzdata`

- Use the script rather than manually filtering records.
- Include an issue when at least one supported event falls within the inclusive reporting period.
- Supported events are `created_at`, `updated_at`, `resolved_at`, and `sprint_membership_changes[].changed_at`.
- Interpret date-only values as local reporting calendar dates.
- Require timestamps to include an explicit UTC offset.
- Convert offset-bearing timestamps into the configured reporting timezone before comparing calendar dates.
- Reject timezone-naive timestamps and ask for corrected source data; do not assume a timezone.
- Do not infer missing event dates or interpret missing history as zero events.
- Preserve the original issue data in the output and report matched event details.
- Do not claim that an issue was completed merely because it was updated or currently has a completed status; the tool filters events and does not independently establish completion.

- Verify that the script completes successfully before reporting results.
- Inspect the output JSON and report the reporting period, timezone, input issue count, matching issue count, and matched issues.
- Explain validation or execution failures clearly.
- Never report success if the script exits with an error.
- Never modify the source JSON.

- Keep source data read-only.
- Do not make Jira API calls or network requests and do not use credentials or LLM-based date inference.
- Do not rank or compare individual employee performance.

## Script File
- Filename: tools/filter_reporting_period.py
- Language: Python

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

## Script Execution Output
Command: python tools/filter_reporting_period.py --help

```text
usage: filter_reporting_period.py [-h] --input INPUT --start-date START_DATE
                                  --end-date END_DATE [--timezone TIMEZONE]
                                  [--output OUTPUT]

Filter normalized Jira issues by reporting-period events.

options:
  -h, --help            show this help message and exit
  --input INPUT         input JSON path
  --start-date START_DATE
                        inclusive reporting start date (YYYY-MM-DD)
  --end-date END_DATE   inclusive reporting end date (YYYY-MM-DD)
  --timezone TIMEZONE   IANA time zone for reporting dates (default: UTC)
  --output OUTPUT       output JSON path (default: write to stdout)
```

Exit code: 0

## Instruction File
- Filename: instructions/use-calculate-sprint-metrics.agent.md

- Apply the shared rules in [validate-reporting-data.agent.md](validate-reporting-data.agent.md) and [sprint-health-analysis.agent.md](sprint-health-analysis.agent.md).
- Use `tools/calculate_sprint_metrics.py` rather than manually calculating sprint metrics when the user supplies normalized JSON sprint and issue data.
- Require a JSON input file containing a `sprint` object and an `issues` array.
- If required source data or the input file is unavailable, ask for it rather than fabricating metrics or values.

- Accept these sprint fields:
  + `name`: non-empty string.
  + `committed_points`: non-negative number or null.
  + `completed_points`: non-negative number or null.
- Accept these issue fields:
  + `key`: non-empty string.
  + `issue_type`: non-empty string; `Bug` is counted case-insensitively.
  + `status_category`: string equal to `completed`, `in_progress`, or `pending`.
  + `blocked`: Boolean.
  + `story_points`: non-negative number or null.
  + `completed_in_period`: Boolean or null.
  + `completion_evidence`: non-empty string required when `completed_in_period` is true.
- Reject negative, Boolean, and non-finite numbers where numbers are required.

- Count issue status only from explicit `status_category` values; do not infer categories from arbitrary Jira statuses.
- Completion during the reporting period requires `completed_in_period: true` plus non-empty `completion_evidence`; never infer period completion from a current completed status.
- Missing or unverified `completed_in_period` information makes issue completion percentage `Unavailable`.
- Calculate issue completion percentage as completed-in-period count divided by total issue count; return `Unavailable` if the issue count denominator is missing or zero.
- Calculate story-point completion from sprint-level `completed_points` divided by sprint-level `committed_points`; do not sum individual issue story points.
- Return story-point completion percentage `Unavailable` when committed or completed points are missing or when committed points are zero.
- Reject input if completed points exceed committed points.

- Run this command from the repository root:
  `python tools/calculate_sprint_metrics.py --input <input.json> --output <output.json>`
- `--output` is optional and defaults to stdout.
- `--input` is required.
- Read UTF-8 JSON with or without a BOM and keep source JSON read-only.
- Do not modify or overwrite the input file.

- Inspect the JSON output and report:
  + `sprint_name`
  + `total_issue_count`
  + `completed_count`, `in_progress_count`, and `pending_count`
  + `bug_count` and `blocked_count`
  + `completed_in_period_count`
  + `issue_completion_percentage`
  + `committed_points`, `completed_points`, and `story_point_completion_percentage`
  + `warnings`
- Report numeric percentages when available and the string `Unavailable` otherwise.
- Verify the script exits successfully before reporting results.
- Explain malformed JSON, invalid field types or values, inconsistent completed-versus-committed points, and other validation failures clearly.
- Never report success when the script exits with an error.

- Apply [use-filter-reporting-period.agent.md](use-filter-reporting-period.agent.md) when period filtering is needed before this calculation.
- Do not make Jira API calls or network requests and do not use credentials or LLM-based metric inference.
- Do not rank or compare individual employee performance.

- Treat `completed_in_period: null` as unverified information, not as false or zero; it makes issue completion percentage `Unavailable`.
- Distinguish `completed_count` (current explicit status category) from `completed_in_period_count` (verified completion during the reporting period); do not assume these counts are equal.

## Script File
- Filename: tools/calculate_sprint_metrics.py
- Language: Python

"""Calculate deterministic sprint metrics from normalized JSON issue data."""

import argparse
import json
import math
import os
import sys
from pathlib import Path
from typing import Any, Sequence


class SprintMetricsError(ValueError):
    """Raised when sprint metric input data is malformed or inconsistent."""


def _require_object(value: Any, context: str) -> dict[str, Any]:
    """Validate and return an object value."""
    if not isinstance(value, dict):
        raise SprintMetricsError(f"{context} must be an object")
    return value


def _require_non_empty_string(value: Any, context: str) -> str:
    """Validate and return a non-empty string value."""
    if not isinstance(value, str) or not value.strip():
        raise SprintMetricsError(f"{context} must be a non-empty string")
    return value


def _require_boolean_or_null(value: Any, context: str) -> bool | None:
    """Validate and return a Boolean or null value."""
    if value is not None and not isinstance(value, bool):
        raise SprintMetricsError(f"{context} must be a Boolean or null")
    return value


def _require_boolean(value: Any, context: str) -> bool:
    """Validate and return a Boolean value."""
    if not isinstance(value, bool):
        raise SprintMetricsError(f"{context} must be a Boolean")
    return value


def _validate_number_or_null(value: Any, context: str) -> int | float | None:
    """Validate and return a finite, non-negative number or null."""
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise SprintMetricsError(f"{context} must be a non-negative number or null")
    if not math.isfinite(value):
        raise SprintMetricsError(f"{context} must be a finite number or null")
    if value < 0:
        raise SprintMetricsError(f"{context} must be non-negative")
    return value


def load_input(path: Path) -> dict[str, Any]:
    """Load a UTF-8 JSON object, including a UTF-8 BOM."""
    try:
        with path.open("r", encoding="utf-8-sig") as input_file:
            data = json.load(input_file)
    except OSError as error:
        raise SprintMetricsError(
            f"cannot read input file {path}: {error}"
        ) from error
    except UnicodeError as error:
        raise SprintMetricsError(
            f"input file {path} is not valid UTF-8"
        ) from error
    except json.JSONDecodeError as error:
        raise SprintMetricsError(
            f"invalid JSON in {path} at line {error.lineno}, "
            f"column {error.colno}: {error.msg}"
        ) from error

    if not isinstance(data, dict):
        raise SprintMetricsError("input JSON must contain an object")
    return data


def ensure_output_is_not_input(input_path: Path, output_path: Path) -> None:
    """Prevent an output path from replacing or truncating the input file."""
    if input_path.resolve() == output_path.resolve():
        raise SprintMetricsError("output path must not be the input file")
    if output_path.exists() and os.path.samefile(input_path, output_path):
        raise SprintMetricsError("output path must not be the input file")


def calculate_metrics(data: dict[str, Any]) -> dict[str, Any]:
    """Validate normalized sprint data and calculate its metrics."""
    sprint = _require_object(data.get("sprint"), "sprint")
    issues = data.get("issues")
    if not isinstance(issues, list):
        raise SprintMetricsError("issues must be an array")

    sprint_name = _require_non_empty_string(
        sprint.get("name"), "sprint.name"
    )
    committed_points = _validate_number_or_null(
        sprint.get("committed_points"), "sprint.committed_points"
    )
    completed_points = _validate_number_or_null(
        sprint.get("completed_points"), "sprint.completed_points"
    )

    if (
        committed_points is not None
        and completed_points is not None
        and completed_points > committed_points
    ):
        raise SprintMetricsError(
            "sprint.completed_points must not exceed "
            "sprint.committed_points"
        )

    status_counts = {
        "completed": 0,
        "in_progress": 0,
        "pending": 0,
    }
    bug_count = 0
    blocked_count = 0
    completed_in_period_count = 0
    has_unverified_completion_status = False

    for issue_index, issue_value in enumerate(issues):
        context = f"issues[{issue_index}]"
        issue = _require_object(issue_value, context)

        _require_non_empty_string(issue.get("key"), f"{context}.key")

        issue_type = _require_non_empty_string(
            issue.get("issue_type"), f"{context}.issue_type"
        )
        if issue_type.casefold() == "bug":
            bug_count += 1

        status_category = issue.get("status_category")
        if not isinstance(status_category, str):
            raise SprintMetricsError(
                f"{context}.status_category must be a string: "
                "completed, in_progress, or pending"
            )
        if status_category not in status_counts:
            raise SprintMetricsError(
                f"{context}.status_category must be one of: "
                "completed, in_progress, pending"
            )
        status_counts[status_category] += 1

        if _require_boolean(issue.get("blocked"), f"{context}.blocked"):
            blocked_count += 1

        story_points = _validate_number_or_null(
            issue.get("story_points"), f"{context}.story_points"
        )
        del story_points

        completed_in_period = _require_boolean_or_null(
            issue.get("completed_in_period"),
            f"{context}.completed_in_period",
        )
        if completed_in_period is None:
            has_unverified_completion_status = True
        if completed_in_period is True:
            completion_evidence = issue.get("completion_evidence")
            _require_non_empty_string(
                completion_evidence,
                f"{context}.completion_evidence",
            )
            completed_in_period_count += 1

    warnings: list[str] = []
    total_issue_count = len(issues)

    if total_issue_count == 0:
        issue_completion_percentage: int | float | str = "Unavailable"
        warnings.append(
            "Issue completion percentage is Unavailable because total "
            "issue count is zero."
        )
    elif has_unverified_completion_status:
        issue_completion_percentage = "Unavailable"
        warnings.append(
            "Issue completion percentage is Unavailable because "
            "completed_in_period is unverified for one or more issues."
        )
    else:
        issue_completion_percentage = (
            completed_in_period_count / total_issue_count * 100
        )

    if committed_points is None:
        story_point_completion_percentage: int | float | str = "Unavailable"
        warnings.append(
            "Story-point completion percentage is Unavailable because "
            "committed_points is missing."
        )
    elif completed_points is None:
        story_point_completion_percentage = "Unavailable"
        warnings.append(
            "Story-point completion percentage is Unavailable because "
            "completed_points is missing."
        )
    elif committed_points == 0:
        story_point_completion_percentage = "Unavailable"
        warnings.append(
            "Story-point completion percentage is Unavailable because "
            "committed_points is zero."
        )
    else:
        story_point_completion_percentage = (
            completed_points / committed_points * 100
        )

    return {
        "sprint_name": sprint_name,
        "total_issue_count": total_issue_count,
        "completed_count": status_counts["completed"],
        "in_progress_count": status_counts["in_progress"],
        "pending_count": status_counts["pending"],
        "bug_count": bug_count,
        "blocked_count": blocked_count,
        "completed_in_period_count": completed_in_period_count,
        "issue_completion_percentage": issue_completion_percentage,
        "committed_points": committed_points,
        "completed_points": completed_points,
        "story_point_completion_percentage": (
            story_point_completion_percentage
        ),
        "warnings": warnings,
    }


def main(argv: Sequence[str] | None = None) -> int:
    """Run the sprint-metrics CLI."""
    parser = argparse.ArgumentParser(
        description="Calculate metrics from normalized sprint issue JSON."
    )
    parser.add_argument(
        "--input", required=True, type=Path, help="input JSON path"
    )
    parser.add_argument(
        "--output", type=Path, help="output JSON path (default: stdout)"
    )
    args = parser.parse_args(argv)

    try:
        data = load_input(args.input)
        report = calculate_metrics(data)
        output = json.dumps(report, indent=2, ensure_ascii=False) + "\n"

        if args.output is None:
            sys.stdout.write(output)
        else:
            ensure_output_is_not_input(args.input, args.output)
            with args.output.open(
                "w", encoding="utf-8", newline="\n"
            ) as output_file:
                output_file.write(output)
    except (OSError, SprintMetricsError) as error:
        parser.error(str(error))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

## Script Execution Output
Command: python tools/calculate_sprint_metrics.py --help

```text
usage: calculate_sprint_metrics.py [-h] --input INPUT [--output OUTPUT]

Calculate metrics from normalized sprint issue JSON.

options:
  -h, --help       show this help message and exit
  --input INPUT    input JSON path
  --output OUTPUT  output JSON path (default: stdout)
```

Exit code: 0

## Instruction File
- Filename: instructions/use-calculate-sprint-scope.agent.md

# Calculate Sprint Scope Changes

## Purpose and Boundaries

- Use `tools/calculate_sprint_scope.py` as the authoritative mechanism for counting sprint membership additions and removals during an inclusive reporting period.
- Use only explicit, verified membership-history events; never infer scope changes from current membership, issue status, or snapshots.
- Do not invent events or source references, modify source files or input JSON, call Jira APIs, use network access, or request credentials.

## Required Input

- Supply a UTF-8 JSON file, optionally BOM-prefixed, with this structure:
  ```json
  {
    "sprint": {
      "id": "42",
      "name": "Sprint 1"
    },
    "reporting_period": {
      "start_date": "2026-12-22",
      "end_date": "2026-12-28",
      "timezone": "UTC"
    },
    "baseline_membership": {
      "complete": true,
      "issue_keys": ["DEMO-101", "DEMO-102"],
      "source": "verified-baseline-snapshot"
    },
    "membership_history": {
      "complete": true,
      "events": [
        {
          "event_id": "event-001",
          "issue_key": "DEMO-103",
          "action": "added",
          "changed_at": "2026-12-23T10:00:00Z",
          "source": "verified-sprint-history"
        }
      ]
    }
  }
  ```
- Require non-empty `sprint.id` and `sprint.name`, and valid inclusive `reporting_period.start_date` and `end_date` values in `YYYY-MM-DD` format.
- `reporting_period.timezone` is optional and defaults to `UTC`; otherwise supply a valid IANA timezone.
- Mark `baseline_membership.complete` and `membership_history.complete` explicitly as Booleans; complete baseline data includes `issue_keys` and a non-empty `source`.
- Provide `membership_history.events` as an array; each event requires a unique non-empty `event_id`, non-empty `issue_key`, `action`, `changed_at`, and `source`.
- Use only `added` or `removed` for `action`, and require each `changed_at` timestamp to include an explicit UTC offset, such as `Z` or `+05:30`.

## Validation and Completeness

- If baseline membership or membership history is missing or incomplete, report both addition and removal counts and issue-key lists as `Unavailable`; never substitute zero.
- A verified complete baseline and complete history with no matching events produce zero counts and empty lists.
- Reject duplicate event IDs, unsupported actions, malformed or timezone-naive timestamps, invalid or reversed reporting dates, malformed event structures, and invalid or unavailable timezones.
- Report validation failures and output warnings explicitly; do not present unavailable values as verified zero events.

## Calculation Rules

- Count matching events, not unique issues; the same issue may appear in both addition and removal lists when separate verified events support both.
- Include events whose dates, after conversion to the configured reporting timezone, are on or between the inclusive reporting-period boundaries.
- Sort matching events deterministically by timestamp and then event ID; preserve repeated issue keys when separate events support them.
- Do not deduplicate events, infer missing events, or reconstruct history from current sprint membership.

## Execution and Output

- Run from the repository root:
  `python tools/calculate_sprint_scope.py --input <input.json> --output <output.json>`
- `--input` is required; `--output` is optional and defaults to stdout.
- The CLI uses Python standard-library modules only; Windows environments may require `tzdata` for IANA timezone data.
- Never set the output path to the input file; the script rejects attempts to overwrite the input.
- Inspect the JSON output fields: `sprint`, `reporting_period` (including timezone), `scope_additions.count`, `scope_additions.issue_keys`, `scope_removals.count`, `scope_removals.issue_keys`, and `warnings`.
- Distinguish verified zero counts with empty lists from `Unavailable` counts and lists caused by incomplete or missing source history.

## Verification and Safety

- Run the script rather than calculating scope changes manually, and inspect the generated JSON.
- Verify each count and issue-key list against the matching input events and the configured reporting timezone.
- Record input-file hashes before and after execution to confirm the source JSON remained unchanged.
- Apply [validate-reporting-data.agent.md](validate-reporting-data.agent.md) and [sprint-health-analysis.agent.md](sprint-health-analysis.agent.md); use only verified source evidence.
- Explain validation errors and unavailable values, and never claim successful calculations if the CLI exits with an error.
- Do not rank employees, infer individual performance, or modify source data.

## Script File
- Filename: tools/calculate_sprint_scope.py
- Language: Python

"""Calculate sprint scope changes from verified membership history."""

import argparse
import json
import os
import sys
from datetime import date, datetime, timezone, tzinfo
from pathlib import Path
from typing import Any, Sequence
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


class SprintScopeError(ValueError):
    """Raised when sprint scope input is malformed or cannot be verified."""


def require_object(value: Any, context: str) -> dict[str, Any]:
    """Return a JSON object or raise an actionable validation error."""
    if not isinstance(value, dict):
        raise SprintScopeError(f"{context} must be an object")
    return value


def require_non_empty_string(value: Any, context: str) -> str:
    """Return a non-empty string or raise an actionable validation error."""
    if not isinstance(value, str) or not value.strip():
        raise SprintScopeError(f"{context} must be a non-empty string")
    return value


def parse_reporting_date(value: Any, context: str) -> date:
    """Parse a reporting boundary in exact YYYY-MM-DD format."""
    if not isinstance(value, str):
        raise SprintScopeError(f"{context} must be a date in YYYY-MM-DD format")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as error:
        raise SprintScopeError(
            f"{context} must be a valid date in YYYY-MM-DD format"
        ) from error
    if parsed.isoformat() != value:
        raise SprintScopeError(f"{context} must be in YYYY-MM-DD format")
    return parsed


def get_reporting_timezone(name: Any) -> tuple[str, tzinfo]:
    """Resolve an IANA timezone, defaulting to UTC when omitted."""
    if name is None:
        raise SprintScopeError("reporting_period.timezone must be a string")
    if not isinstance(name, str) or not name:
        raise SprintScopeError("reporting_period.timezone must be a non-empty string")
    if name == "UTC":
        return name, timezone.utc
    try:
        return name, ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError) as error:
        raise SprintScopeError(
            f"reporting_period.timezone {name!r} is invalid or unavailable"
        ) from error


def parse_event_timestamp(value: Any, context: str) -> datetime:
    """Parse an ISO 8601 timestamp and require an explicit UTC offset."""
    if not isinstance(value, str) or not value:
        raise SprintScopeError(f"{context} must be an ISO 8601 timestamp")
    timestamp_value = value[:-1] + "+00:00" if value.endswith("Z") else value
    try:
        parsed = datetime.fromisoformat(timestamp_value)
    except ValueError as error:
        raise SprintScopeError(
            f"{context} must be a valid ISO 8601 timestamp"
        ) from error
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise SprintScopeError(
            f"{context} must include an explicit UTC offset; "
            "timezone-naive timestamps are not allowed"
        )
    return parsed


def load_input(path: Path) -> dict[str, Any]:
    """Load a UTF-8 JSON object, including a UTF-8 BOM."""
    try:
        with path.open("r", encoding="utf-8-sig") as input_file:
            data = json.load(input_file)
    except OSError as error:
        raise SprintScopeError(
            f"cannot read input file {path}: {error}"
        ) from error
    except UnicodeError as error:
        raise SprintScopeError(
            f"input file {path} is not valid UTF-8"
        ) from error
    except json.JSONDecodeError as error:
        raise SprintScopeError(
            f"invalid JSON in {path} at line {error.lineno}, "
            f"column {error.colno}: {error.msg}"
        ) from error
    return require_object(data, "input JSON")


def validate_baseline(data: dict[str, Any]) -> bool:
    """Validate supplied baseline fields and return verified completeness."""
    if "baseline_membership" not in data or data["baseline_membership"] is None:
        return False
    baseline = require_object(data["baseline_membership"], "baseline_membership")
    complete = baseline.get("complete", False)
    if not isinstance(complete, bool):
        raise SprintScopeError("baseline_membership.complete must be a Boolean")

    if "source" in baseline:
        require_non_empty_string(baseline["source"], "baseline_membership.source")
    if "issue_keys" in baseline:
        issue_keys = baseline["issue_keys"]
        if not isinstance(issue_keys, list):
            raise SprintScopeError("baseline_membership.issue_keys must be an array")
        seen_keys: set[str] = set()
        for index, issue_key in enumerate(issue_keys):
            key = require_non_empty_string(
                issue_key, f"baseline_membership.issue_keys[{index}]"
            )
            if key in seen_keys:
                raise SprintScopeError(
                    f"baseline_membership.issue_keys contains duplicate key {key!r}"
                )
            seen_keys.add(key)

    if complete:
        if "issue_keys" not in baseline:
            raise SprintScopeError(
                "baseline_membership.issue_keys is required when complete is true"
            )
        if "source" not in baseline:
            raise SprintScopeError(
                "baseline_membership.source is required when complete is true"
            )
    return complete


def validate_history(data: dict[str, Any]) -> tuple[bool, list[dict[str, Any]]]:
    """Validate supplied history and return its completeness and events."""
    if "membership_history" not in data or data["membership_history"] is None:
        return False, []
    history = require_object(data["membership_history"], "membership_history")
    complete = history.get("complete", False)
    if not isinstance(complete, bool):
        raise SprintScopeError("membership_history.complete must be a Boolean")

    if "events" not in history:
        if complete:
            raise SprintScopeError(
                "membership_history.events is required when complete is true"
            )
        return False, []
    events = history["events"]
    if not isinstance(events, list):
        raise SprintScopeError("membership_history.events must be an array")

    seen_event_ids: set[str] = set()
    validated_events: list[dict[str, Any]] = []
    for index, event_value in enumerate(events):
        context = f"membership_history.events[{index}]"
        event = require_object(event_value, context)
        event_id = require_non_empty_string(event.get("event_id"), f"{context}.event_id")
        if event_id in seen_event_ids:
            raise SprintScopeError(
                f"duplicate membership event_id {event_id!r}"
            )
        seen_event_ids.add(event_id)

        issue_key = require_non_empty_string(
            event.get("issue_key"), f"{context}.issue_key"
        )
        action = require_non_empty_string(event.get("action"), f"{context}.action")
        if action not in ("added", "removed"):
            raise SprintScopeError(
                f"{context}.action must be 'added' or 'removed'"
            )
        timestamp = parse_event_timestamp(
            event.get("changed_at"), f"{context}.changed_at"
        )
        source = require_non_empty_string(event.get("source"), f"{context}.source")
        validated_events.append(
            {
                "event_id": event_id,
                "issue_key": issue_key,
                "action": action,
                "timestamp": timestamp,
                "source": source,
            }
        )
    return complete, validated_events


def calculate_scope(data: dict[str, Any]) -> dict[str, Any]:
    """Validate sprint input and calculate verified in-period scope events."""
    sprint = require_object(data.get("sprint"), "sprint")
    sprint_id = require_non_empty_string(sprint.get("id"), "sprint.id")
    sprint_name = require_non_empty_string(sprint.get("name"), "sprint.name")

    reporting_period = require_object(
        data.get("reporting_period"), "reporting_period"
    )
    start_date = parse_reporting_date(
        reporting_period.get("start_date"), "reporting_period.start_date"
    )
    end_date = parse_reporting_date(
        reporting_period.get("end_date"), "reporting_period.end_date"
    )
    if start_date > end_date:
        raise SprintScopeError(
            "reporting_period.start_date must be on or before end_date"
        )
    timezone_name, reporting_timezone = get_reporting_timezone(
        reporting_period.get("timezone", "UTC")
    )

    baseline_complete = validate_baseline(data)
    history_complete, events = validate_history(data)
    warnings: list[str] = []
    if not baseline_complete:
        warnings.append(
            "Scope counts and issue-key lists are Unavailable because "
            "baseline membership is missing or incomplete."
        )
    if not history_complete:
        warnings.append(
            "Scope counts and issue-key lists are Unavailable because "
            "membership history is missing or incomplete."
        )

    if not baseline_complete or not history_complete:
        additions_count: int | str = "Unavailable"
        additions_issue_keys: list[str] | str = "Unavailable"
        removals_count: int | str = "Unavailable"
        removals_issue_keys: list[str] | str = "Unavailable"
    else:
        matching_events = [
            event
            for event in events
            if start_date
            <= event["timestamp"].astimezone(reporting_timezone).date()
            <= end_date
        ]
        matching_events.sort(
            key=lambda event: (
                event["timestamp"].astimezone(timezone.utc),
                event["event_id"],
            )
        )
        additions = [
            event for event in matching_events if event["action"] == "added"
        ]
        removals = [
            event for event in matching_events if event["action"] == "removed"
        ]
        additions_count = len(additions)
        additions_issue_keys = [event["issue_key"] for event in additions]
        removals_count = len(removals)
        removals_issue_keys = [event["issue_key"] for event in removals]

    return {
        "sprint": {"id": sprint_id, "name": sprint_name},
        "reporting_period": {
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "timezone": timezone_name,
        },
        "scope_additions": {
            "count": additions_count,
            "issue_keys": additions_issue_keys,
        },
        "scope_removals": {
            "count": removals_count,
            "issue_keys": removals_issue_keys,
        },
        "warnings": warnings,
    }


def ensure_output_is_not_input(input_path: Path, output_path: Path) -> None:
    """Prevent output from replacing or truncating the input file."""
    if input_path.resolve() == output_path.resolve():
        raise SprintScopeError("output path must not be the input file")
    if output_path.exists() and os.path.samefile(input_path, output_path):
        raise SprintScopeError("output path must not be the input file")


def main(argv: Sequence[str] | None = None) -> int:
    """Run the sprint scope CLI."""
    parser = argparse.ArgumentParser(
        description="Calculate sprint scope changes from membership history."
    )
    parser.add_argument("--input", required=True, type=Path, help="input JSON path")
    parser.add_argument(
        "--output", type=Path, help="output JSON path (default: stdout)"
    )
    args = parser.parse_args(argv)

    try:
        data = load_input(args.input)
        report = calculate_scope(data)
        output = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
        if args.output is None:
            sys.stdout.write(output)
        else:
            ensure_output_is_not_input(args.input, args.output)
            with args.output.open(
                "w", encoding="utf-8", newline="\n"
            ) as output_file:
                output_file.write(output)
    except (OSError, SprintScopeError) as error:
        parser.error(str(error))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

## Script Execution Output
Command: python tools/calculate_sprint_scope.py --help

```text
usage: calculate_sprint_scope.py [-h] --input INPUT [--output OUTPUT]

Calculate sprint scope changes from membership history.

options:
  -h, --help       show this help message and exit
  --input INPUT    input JSON path
  --output OUTPUT  output JSON path (default: stdout)
```

Exit code: 0

