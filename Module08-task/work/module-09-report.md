# Module 09 Completion Report

## Tracked Files
backlog.md
project_spec.md

## Backlog Commit History
2fcc2c2 Add implementation backlog

## backlog.md Contents
# Weekly Status Report Generator Implementation Backlog

## Prioritization

- Primary priority: MVP CLI with local, deterministic Markdown report generation.
- Delivery approach: strict MVP-first.
- Live Jira and Confluence integrations follow the local MVP.
- Optional LLM assistance is disabled by default and implemented only after core reporting is stable.

## Setup

- [ ] Create a Python package structure for CLI, configuration, source connectors, normalization, analysis, rendering, and output.
- [ ] Add a dependency manifest and a repeatable local virtual-environment setup.
- [ ] Define the supported Python version and document how to install and run the project.
- [ ] Add base configuration for Atlassian Cloud, reporting period, output directory, field mappings, health rules, and optional Confluence labels.
- [ ] Add a JSON or YAML schema for structured supplemental input.
- [ ] Add environment-variable configuration for Jira and Confluence credentials without supporting checked-in secrets.
- [ ] Add a `.gitignore` entry for local secrets, virtual environments, caches, and generated reports.
- [ ] Add a CLI entry point with `--help`, `--config`, `--period`, `--output`, and `--supplemental-input` options.
- [ ] Define normalized record types for projects, issues, sprints, pages, risks, decisions, and action items.
- [ ] Add a structured logging format that excludes credentials and unnecessary issue or page content.
- [ ] Create fixtures for a representative sprint, issues, bugs, Confluence pages, risks, and action items.
- [ ] Configure a test runner and a baseline lint or formatting command.

## Core Features

- [ ] Implement configuration loading and validation for required project scope and output settings.
- [ ] Reject empty or missing Jira project keys and Confluence space keys before data retrieval.
- [ ] Validate the reporting period and enforce a configured time zone.
- [ ] Implement the proposed default period: the previous seven complete calendar days.
- [ ] Implement or document explicit reporting-week boundaries for override by configuration.
- [ ] Implement a structured supplemental-input parser for decisions, plans, health overrides, risks, and action items.
- [ ] Label every supplemental input as non-source-derived in the report.
- [ ] Implement the normalized issue model, including type, status, priority, assignee, dates, sprint, points, labels, components, dependencies, and blocker indicator.
- [ ] Implement the normalized sprint model, including ID, name, dates, goal, committed points, completed points, remaining points, and scope changes.
- [ ] Implement period filtering for issue creation, updates, resolution, and sprint membership changes.
- [ ] Calculate completed, in-progress, pending, blocked, and bug counts.
- [ ] Calculate story-point completion and issue-count completion percentages.
- [ ] Identify issues completed during the reporting period from source history.
- [ ] Calculate sprint scope additions and removals when history is available.
- [ ] Mark unavailable sprint history and scope-change values explicitly.
- [ ] Compare sprint and issue metrics with the previous period when history supports the comparison.
- [ ] Aggregate work without ranking or presenting individual employee performance.
- [ ] Define configurable health rules for critical blockers, milestone risk, sprint progress, and material scope change.
- [ ] Add health-rule precedence and a deterministic reason list for Green, Amber, or Red.
- [ ] Support a manual health override containing both status and rationale.
- [ ] Render `Overridden` and preserve the rule-based status reasons when an override is applied.
- [ ] Implement deterministic executive-summary generation from verified metrics and source-derived facts.
- [ ] Add Markdown rendering for title, project, reporting period, and generation time.
- [ ] Add Markdown rendering for executive summary and overall project health.
- [ ] Add Markdown rendering for accomplishments, sprint progress, completed work, and in-progress work.
- [ ] Add Markdown rendering for bugs, blockers, dependencies, risks, decisions, priorities, and action items.
- [ ] Add concise risk, decision, action-item, and data-limitations tables.
- [ ] Keep detailed issue lists conditional and omit full issue descriptions.
- [ ] Mark missing owners, dates, metrics, sources, and fields as `Unavailable`.
- [ ] Prevent the generator from inventing owners, dates, risks, decisions, mitigations, or actions.
- [ ] Add provenance metadata for source-derived facts, reporting period, and configured sources.
- [ ] Generate a unique period-based filename and create the configured output directory if needed.
- [ ] Refuse to overwrite an existing report unless overwrite is explicitly requested.
- [ ] Return clear CLI success output containing the generated report path.
- [ ] Return clear CLI failures for invalid configuration, unavailable core data, and output write errors.

## Integration

- [ ] Add a read-only Jira Cloud REST client for project, issue, changelog, and sprint data.
- [ ] Authenticate Jira using a scoped environment-based API token and a dedicated service account.
- [ ] Add configurable mapping for Jira custom fields and estimated-effort fields.
- [ ] Add Jira pagination, bounded retries, and retry-after handling.
- [ ] Implement explicit 401, 403, rate-limit, timeout, malformed-response, and pagination error handling.
- [ ] Fetch only configured Jira project keys and boards.
- [ ] Normalize Jira project, issue, changelog, and sprint responses into common models.
- [ ] Mark custom fields as unavailable when permissions or mappings do not provide them.
- [ ] Add a read-only Confluence Cloud REST client for configured spaces and pages.
- [ ] Authenticate Confluence using environment-based credentials associated with least-privilege read access.
- [ ] Filter Confluence pages by configured spaces, labels, reporting period, optional parent IDs, and relevant children.
- [ ] Exclude archived, deleted, draft, inaccessible, attachment, private-comment, and out-of-scope content.
- [ ] Deduplicate Confluence pages selected through multiple criteria.
- [ ] Preserve source links and reporting-period metadata for selected Confluence updates.
- [ ] Normalize Confluence pages into project updates, risks, decisions, blockers, and action items.
- [ ] Prefer Jira for issue and sprint metrics and Confluence for documented updates and stakeholder decisions.
- [ ] Report conflicting source facts without silently selecting or merging incompatible values.
- [ ] Generate a clearly labeled partial report when Confluence is unavailable but Jira core data is available.
- [ ] Stop without a misleading success report when Jira core project or sprint data is unavailable.
- [ ] Preserve previous report files when source retrieval or rendering fails.
- [ ] Add a provider-neutral LLM narrative boundary with assistance disabled by default.
- [ ] Require explicit configuration and opt-in before sending report context to an LLM.
- [ ] Minimize and redact narrative context and exclude credentials, full descriptions, private comments, and unnecessary personal data.
- [ ] Validate that optional narrative output does not add unsupported metrics or facts.
- [ ] Fall back to deterministic narrative generation if the LLM is unavailable or returns invalid output.
- [ ] Disclose external data processing and LLM usage in report metadata.
- [ ] Defer scheduling and distribution; keep report generation on demand for the MVP.

## Testing

- [ ] Add unit tests for configuration parsing and invalid-scope rejection.
- [ ] Add unit tests for reporting-period boundaries and time-zone behavior.
- [ ] Add unit tests for issue, bug, blocked, in-progress, completed, and pending counts.
- [ ] Add unit tests for story-point and issue-count completion calculations.
- [ ] Add unit tests for sprint scope additions, removals, and unavailable history.
- [ ] Add unit tests for period changes and previous-period comparisons.
- [ ] Add unit tests for configurable health rules and precedence.
- [ ] Add unit tests for manual health overrides and rule-reason rendering.
- [ ] Add tests ensuring missing values produce `Unavailable` rather than invented values.
- [ ] Add tests for full issue-description omission and sensitive-data redaction.
- [ ] Add tests for supplemental-input provenance and source-derived fact separation.
- [ ] Add Jira client tests using mocked paginated project and issue responses.
- [ ] Add Jira tests for 401, 403, 429, timeout, malformed, and pagination failures.
- [ ] Add Confluence selection tests for labels, parent pages, date criteria, and deduplication.
- [ ] Add Confluence exclusion tests for drafts, archived pages, private comments, attachments, and out-of-scope pages.
- [ ] Add tests for source conflicts and Jira-versus-Confluence precedence.
- [ ] Add tests for partial Confluence and unavailable Jira core-data behavior.
- [ ] Add tests for credential absence in configuration, logs, and generated reports.
- [ ] Add tests for Markdown section coverage and a 150–250-word executive summary.
- [ ] Add tests for report filename uniqueness and overwrite protection.
- [ ] Add CLI end-to-end tests for successful generation and visible failures.
- [ ] Run a representative report and verify it is concise, reproducible, and 2–4 pages.
- [ ] Measure a representative local and integration run against a practical interactive runtime target.
- [ ] Add regression tests for all acceptance criteria before declaring the MVP complete.

## Documentation

- [ ] Document project scope, MVP boundaries, and deferred scheduling or distribution features.
- [ ] Document local setup, virtual-environment creation, dependencies, CLI commands, and sample execution.
- [ ] Document the JSON or YAML configuration format and provide an example with placeholder values.
- [ ] Document Jira and Confluence API permissions, project and space selection, custom-field mappings, and read-only access.
- [ ] Document environment-variable and OS secret-store credential setup.
- [ ] Document the reporting-period default and time-zone behavior.
- [ ] Document supplemental-input fields and show that supplemental facts are explicitly distinguished.
- [ ] Document health-rule thresholds, precedence, override syntax, and rationale requirements.
- [ ] Document normalized data models and source provenance.
- [ ] Document unavailable-data behavior and partial-report semantics.
- [ ] Document pagination, rate-limit, retry, authentication, permission, and malformed-response handling.
- [ ] Document Markdown report structure and the 150–250-word executive-summary target.
- [ ] Document redaction and issue-description boundaries.
- [ ] Document optional LLM enablement, provider selection, privacy review, data minimization, and fallback behavior.
- [ ] Document local report retention and output sensitivity.
- [ ] Add runbooks for configuration validation failures and Jira or Confluence source outages.
- [ ] Record security, privacy, and auditability decisions for the MVP.
