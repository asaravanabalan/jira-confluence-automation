# Reporting-Period Filtering Tests

## Test 6 – Reporting-Period Filtering

**Input:**
- Test input: `$env:TEMP\reporting-period-sample.json`
- Reporting period: `2026-12-22` through `2026-12-28` (UTC)
- Requested operation: Filter normalized Jira issue records using `instructions/use-filter-reporting-period.agent.md`
- Output: `$env:TEMP\reporting-period-instruction-test.json`

**Execution Result:** Passed.

### Observations

| Validation | Result |
|---|---|
| Script execution | Passed |
| Input issue count | `4` |
| Matching issue count | `3` |
| Matched issues | `DEMO-101`, `DEMO-102`, `DEMO-104` |
| Excluded issue | `DEMO-103` |
| Output inspection | Passed |
| Event matching | Passed |
| Source integrity | Passed; SHA-256 before and after matched |
| Source JSON modification | None |

### Matched Event Details

- `DEMO-101`: matched creation on `2026-12-22` and update on `2026-12-25`.
- `DEMO-102`: matched resolution on `2026-12-28`.
- `DEMO-104`: matched sprint membership change on `2026-12-24` after conversion from `2026-12-24T09:30:00+05:30` to UTC.
- `DEMO-103`: excluded because its supported event dates fall outside the reporting period.

### Source Integrity

- SHA-256 before: `CF3D9FCCCFED7C4C6148F6A795B1C1DEB8833D5C2208E40A2CF70769C5064E11`
- SHA-256 after: `CF3D9FCCCFED7C4C6148F6A795B1C1DEB8833D5C2208E40A2CF70769C5064E11`

### Overall Assessment

**Passed – CLI execution, output inspection, event matching, and source integrity verified.**
