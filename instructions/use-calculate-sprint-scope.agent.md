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
