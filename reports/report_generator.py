import argparse
import json
from pathlib import Path
from typing import Iterable, Mapping


def fetch_report_data(source: str | Path) -> dict:
    """Load report data from a JSON file."""
    source_path = Path(source)
    with source_path.open("r", encoding="utf-8") as source_file:
        data = json.load(source_file)
    if not isinstance(data, dict):
        raise ValueError("Report data must be a JSON object")
    return data


def _required_text(data: Mapping[str, object], key: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing required report field: {key}")
    return value


def _list_text(data: Mapping[str, object], key: str) -> list[str]:
    value = data.get(key, [])
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValueError(f"Report field {key} must be a list of strings")
    return value


def _bullet_items(items: Iterable[str]) -> str:
    items = list(items)
    return "\n".join(f"- {item}" for item in items) if items else "- None"


def format_report(data: Mapping[str, object]) -> str:
    """Format normalized report data as Markdown."""
    project = _required_text(data, "project")
    reporting_period = _required_text(data, "reporting_period")
    prepared_by = _required_text(data, "prepared_by")
    overall_status = _required_text(data, "overall_status")
    executive_summary = _required_text(data, "executive_summary")

    key_accomplishments = _list_text(data, "key_accomplishments")
    activities_completed = _list_text(data, "activities_completed")
    upcoming_priorities = _list_text(data, "upcoming_priorities")
    support_required = _list_text(data, "support_required")

    risks = data.get("risks", [])
    if not isinstance(risks, list):
        raise ValueError("Report field risks must be a list")

    risk_rows = []
    for risk in risks:
        if not isinstance(risk, dict):
            raise ValueError("Each risk must be a JSON object")
        risk_rows.append(
            "| "
            + " | ".join(
                str(risk.get(field, "Unknown"))
                for field in ("risk", "impact", "owner", "mitigation", "due_date")
            )
            + " |"
        )
    risk_table = (
        "| Risk or blocker | Impact | Owner | Mitigation / next step | Due date |\n"
        "| --- | --- | --- | --- | --- |\n"
        + "\n".join(risk_rows)
        if risk_rows
        else (
            "| Risk or blocker | Impact | Owner | Mitigation / next step | Due date |\n"
            "| --- | --- | --- | --- | --- |\n"
            "| None | Not applicable | Not applicable | None | Not applicable |"
        )
    )

    return (
        "# Weekly Status Report\n\n"
        "## Report Details\n"
        f"- **Project:** {project}\n"
        f"- **Reporting period:** {reporting_period}\n"
        f"- **Prepared by:** {prepared_by}\n"
        f"- **Overall status:** {overall_status}\n\n"
        "## Executive Summary\n"
        f"{executive_summary}\n\n"
        "## Key Accomplishments\n"
        f"{_bullet_items(key_accomplishments)}\n\n"
        "## Activities Completed\n"
        f"{_bullet_items(activities_completed)}\n\n"
        "## Risks and Blockers\n"
        f"{risk_table}\n\n"
        "## Upcoming Priorities\n"
        f"{_bullet_items(upcoming_priorities)}\n\n"
        "## Support or Decisions Required\n"
        f"{_bullet_items(support_required)}\n"
    )


def generate_report(source: str | Path, output: str | Path) -> Path:
    """Fetch, format, and write a report without overwriting an existing file."""
    output_path = Path(output)
    if output_path.exists():
        raise FileExistsError(f"Report already exists: {output_path}")
    report = format_report(fetch_report_data(source))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding="utf-8")
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a weekly status report")
    parser.add_argument("source", help="Path to a JSON report-data file")
    parser.add_argument("output", help="Path for the generated Markdown report")
    args = parser.parse_args()

    try:
        output_path = generate_report(args.source, args.output)
    except (FileNotFoundError, json.JSONDecodeError, ValueError, FileExistsError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(f"Report generated: {output_path}")


if __name__ == "__main__":
    main()
