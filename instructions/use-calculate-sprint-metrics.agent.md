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