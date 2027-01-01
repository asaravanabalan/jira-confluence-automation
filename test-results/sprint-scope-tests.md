# Sprint Scope Instruction Tests

Test date: 2027-01-01

## Test 1 – Valid Scope Changes

- Exit code: `0`
- Addition count: `1`
- Addition issue keys: `DEMO-103`
- Removal count: `1`
- Removal issue keys: `DEMO-102`
- Warnings: none

## Test 2 – Incomplete History

- Exit code: `0`
- Addition count and issue keys: `Unavailable`
- Removal count and issue keys: `Unavailable`
- The output warned that membership history was missing or incomplete. Incomplete history cannot establish zero changes, so the script reported `Unavailable` rather than zero.

## Test 3 – Duplicate Event IDs

- Exit code: `2`
- Validation error: `duplicate membership event_id 'duplicate-id'`
- No successful output was produced.

## Test 4 – Asia/Kolkata Timezone

- The initial Copilot execution could not resolve `Asia/Kolkata` because IANA timezone data was unavailable in that environment.
- A subsequent verification in the active virtual environment using `tzdata` version `2026.6` succeeded.
- Successful output: 1 addition (`DEMO-TZ`), 0 removals, and no warnings.
- `2026-12-21T18:30:00Z` converts to `2026-12-22 00:00` in `Asia/Kolkata`, so the event falls on the inclusive reporting date.

## Fixture Integrity

All four fixture hashes were unchanged after execution:

| Fixture | SHA-256 |
|---|---|
| `sprint-scope-test1-valid.json` | `5186CB09AA19D3381A3CBDE6FE7A8675DF43C8B4ADE6C2D999571FD2A28A22E1` |
| `sprint-scope-test2-unavailable.json` | `B9ABF1E5B133C2D2B052D58F8B7D2F540B2A2598CA119B33E140993A6DF10425` |
| `sprint-scope-test3-duplicate.json` | `0B4F95767DA51197FD81A29724EA645F2203DB67471D27F8550A21BBE59DEB64` |
| `sprint-scope-test4-timezone.json` | `099578C183C6B84266BC1238AE42A31996207F80306DD3982DCE3FE58B0B9DED` |

## Final Checks

- Python compilation passed.
- `git diff --check` passed.
- Input fixtures remained unchanged.
- No source Python or instruction files were modified during testing.

## Overall Assessment

All four functional scenarios passed after resolving the timezone environment discrepancy.
