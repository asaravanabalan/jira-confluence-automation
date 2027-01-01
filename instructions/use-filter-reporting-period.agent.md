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
