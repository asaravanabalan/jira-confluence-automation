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
