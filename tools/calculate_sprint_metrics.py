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
