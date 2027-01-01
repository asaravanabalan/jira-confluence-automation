# Project Backlog

## Module 19 – GitHub Coding Agent Delegation Candidates

1. **Issue #4 — Add a `.gitignore` entry for local secrets, virtual environments, caches, and generated reports.**
   - Reason: Self-contained configuration task with verifiable Git ignore behavior.
   - Prerequisite: None.
2. **Issue #1 — [P1-001] Add a dependency manifest and a repeatable local virtual-environment setup.**
   - Reason: Explicit checklist covering dependencies, environment setup, installation, and clean-environment verification.
   - Prerequisite: Resolve the supported Python version in issue #2.
3. **Issue #8 — Configure a test runner and a baseline lint or formatting command.**
   - Reason: Configuration can be verified by running the selected commands.
   - Prerequisite: Align with issues #1 and #2; clarify the lint/formatting baseline.
4. **Issue #5 — Add a CLI entry point with `--help`, `--config`, `--period`, `--output`, and `--supplemental-input` options.**
   - Reason: Enumerated CLI options can be verified through help output and argument tests.
   - Prerequisite: Coordinate behavior with issues #9 and #10.
5. **Issue #11 — Implement the proposed default period: the previous seven complete calendar days.**
   - Reason: Explicit date behavior can be tested using fixed dates.
   - Prerequisite: Configuration and time-zone behavior in issues #9 and #10.
6. **Issue #39 — Generate a unique period-based filename and create the configured output directory if needed.**
   - Reason: Filesystem behavior can be verified through automated tests.
   - Prerequisite: Coordinate with issues #9, #10, and #11.
7. **Issue #40 — Refuse to overwrite an existing report unless overwrite is explicitly requested.**
   - Reason: Existing-file protection is objectively testable.
   - Prerequisite: Output path from issue #39 and an explicit overwrite option or configuration.
8. **Issue #41 — Return clear CLI success output containing the generated report path.**
   - Reason: The reported path can be checked against the generated file.
   - Prerequisite: Issues #5 and #39.
