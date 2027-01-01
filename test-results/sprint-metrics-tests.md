# Sprint Metrics Instruction Tests

Test date: 2027-01-01

## Test 1 – Valid Metrics

**Command:**
```powershell
python tools/calculate_sprint_metrics.py --input "$env:TEMP\calculate-sprint-metrics-sample.json" --output "$env:TEMP\calculate-sprint-metrics-instruction-test.json"
```

**Exit code:** `0`

**Observed metrics:**
- Sprint name: `Sprint 1`
- Total issue count: `2`
- Completed status count: `1`
- In-progress status count: `1`
- Pending status count: `0`
- Bug count: `1`
- Blocked count: `1`
- Completed-in-period count: `1`
- Issue completion percentage: `50.0%`
- Committed points: `40`
- Completed points: `25`
- Story-point completion percentage: `62.5%`
- Warnings: none

**Discrepancies:** None.

## Test 2 – Unavailable Metrics

**Command:**
```powershell
python tools/calculate_sprint_metrics.py --input "$env:TEMP\calculate-sprint-metrics-unavailable.json"
```

**Exit code:** `0`

- Issue completion percentage: `Unavailable`
- Story-point completion percentage: `Unavailable`
- Warning: `Issue completion percentage is Unavailable because total issue count is zero.`
- Warning: `Story-point completion percentage is Unavailable because committed_points is missing.`

**Discrepancies:** None.

## Test 3 – Invalid Input

**Command:**
```powershell
python tools/calculate_sprint_metrics.py --input "$env:TEMP\calculate-sprint-metrics-invalid.json"
```

**Exit code:** `2`

**Validation error:**
```text
sprint.completed_points must not exceed sprint.committed_points
```

No successful metrics were returned.

**Discrepancies:** None.

## Source Integrity

All three input JSON files had identical SHA-256 hashes before and after execution; exact hash values are not available in this test record, but verification confirmed that each file remained unchanged.

No source JSON, Python script, or instruction file was modified during testing.

## Overall Assessment

All three tests passed.
