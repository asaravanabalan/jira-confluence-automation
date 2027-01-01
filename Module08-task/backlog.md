# Weekly Status Report Generator Implementation Backlog

## Prioritization

- Primary priority: MVP CLI with local, deterministic Markdown report generation.
- Delivery approach: strict MVP-first.
- Live Jira and Confluence integrations follow the local MVP.
- Optional LLM assistance is disabled by default and implemented only after core reporting is stable.

## Setup

- [ ] Create a Python package structure for CLI, configuration, source connectors, normalization, analysis, rendering, and output. — custom skill
- [ ] Add a dependency manifest and a repeatable local virtual-environment setup. — custom skill
- [ ] Define the supported Python version and document how to install and run the project. — custom skill
- [ ] Add base configuration for Atlassian Cloud, reporting period, output directory, field mappings, health rules, and optional Confluence labels. — custom skill
- [ ] Add a JSON or YAML schema for structured supplemental input. — custom skill
- [ ] Configure access to Atlassian Rovo MCP through its OAuth flow and required read-only Atlassian permissions; do not store secrets in source control. — MCP
- [ ] Add a `.gitignore` entry for local secrets, virtual environments, caches, and generated reports. — custom skill
- [ ] Add a CLI entry point with `--help`, `--config`, `--period`, `--output`, and `--supplemental-input` options. — custom skill
- [ ] Define normalized record types for projects, issues, sprints, pages, risks, decisions, and action items. — custom skill
- [ ] Add a structured logging format that excludes credentials and unnecessary issue or page content. — custom skill
- [ ] Create fixtures for a representative sprint, issues, bugs, Confluence pages, risks, and action items. — custom skill
- [ ] Configure a test runner and a baseline lint or formatting command. — custom skill

## Core Features

- [ ] Implement configuration loading and validation for required project scope and output settings. — custom skill
- [ ] Reject empty or missing Jira project keys and Confluence space keys before data retrieval. — custom skill
- [ ] Validate the reporting period and enforce a configured time zone. — custom skill
- [ ] Implement the proposed default period: the previous seven complete calendar days. — custom skill
- [ ] Implement or document explicit reporting-week boundaries for override by configuration. — custom skill
- [ ] Implement a structured supplemental-input parser for decisions, plans, health overrides, risks, and action items. — custom skill
- [ ] Label every supplemental input as non-source-derived in the report. — custom skill
- [ ] Implement the normalized issue model, including type, status, priority, assignee, dates, sprint, points, labels, components, dependencies, and blocker indicator. — custom skill
- [ ] Implement the normalized sprint model, including ID, name, dates, goal, committed points, completed points, remaining points, and scope changes. — custom skill
- [ ] Implement period filtering for issue creation, updates, resolution, and sprint membership changes. — custom skill
- [ ] Calculate completed, in-progress, pending, blocked, and bug counts. — custom skill
- [ ] Calculate story-point completion and issue-count completion percentages. — custom skill
- [ ] Identify issues completed during the reporting period from source history. — custom skill
- [ ] Calculate sprint scope additions and removals when history is available. — custom skill
- [ ] Mark unavailable sprint history and scope-change values explicitly. — custom skill
- [ ] Compare sprint and issue metrics with the previous period when history supports the comparison. — custom skill
- [ ] Aggregate work without ranking or presenting individual employee performance. — custom skill
- [ ] Define configurable health rules for critical blockers, milestone risk, sprint progress, and material scope change. — custom skill
- [ ] Add health-rule precedence and a deterministic reason list for Green, Amber, or Red. — custom skill
- [ ] Support a manual health override containing both status and rationale. — custom skill
- [ ] Render `Overridden` and preserve the rule-based status reasons when an override is applied. — custom skill
- [ ] Implement deterministic executive-summary generation from verified metrics and source-derived facts. — custom skill
- [ ] Add Markdown rendering for title, project, reporting period, and generation time. — custom skill
- [ ] Add Markdown rendering for executive summary and overall project health. — custom skill
- [ ] Add Markdown rendering for accomplishments, sprint progress, completed work, and in-progress work. — custom skill
- [ ] Add Markdown rendering for bugs, blockers, dependencies, risks, decisions, priorities, and action items. — custom skill
- [ ] Add concise risk, decision, action-item, and data-limitations tables. — custom skill
- [ ] Keep detailed issue lists conditional and omit full issue descriptions. — custom skill
- [ ] Mark missing owners, dates, metrics, sources, and fields as `Unavailable`. — custom skill
- [ ] Prevent the generator from inventing owners, dates, risks, decisions, mitigations, or actions. — custom skill
- [ ] Add provenance metadata for source-derived facts, reporting period, and configured sources. — custom skill
- [ ] Generate a unique period-based filename and create the configured output directory if needed. — custom skill
- [ ] Refuse to overwrite an existing report unless overwrite is explicitly requested. — custom skill
- [ ] Return clear CLI success output containing the generated report path. — custom skill
- [ ] Return clear CLI failures for invalid configuration, unavailable core data, and output write errors. — custom skill

## Integration

- [ ] Integrate Atlassian Rovo MCP as the read-only Jira and Confluence retrieval mechanism for project, issue, changelog, sprint, and page data. — MCP
- [ ] Authenticate through the Rovo MCP OAuth mechanism and appropriate Atlassian read permissions. — MCP
- [ ] Add configurable mapping for Jira custom fields and estimated-effort fields. — custom skill
- [ ] Handle pagination exposed by Jira MCP tools, bounded retries for retryable MCP failures, and retry guidance when available. — custom skill
- [ ] Handle authentication, permission, rate-limit, timeout, malformed-response, and pagination failures exposed by MCP. — custom skill
- [ ] Fetch only configured Jira project keys and boards using the Rovo MCP standard retrieval tools or verified discovered read operations. — MCP
- [ ] Normalize Jira project, issue, changelog, and sprint responses into common models. — custom skill
- [ ] Mark custom fields as unavailable when permissions or mappings do not provide them. — custom skill
- [ ] Integrate Atlassian Rovo MCP as the read-only Confluence retrieval mechanism for configured spaces and pages. — MCP
- [ ] Configure Rovo MCP OAuth and least-privilege Atlassian read permissions for the required Confluence sources. — MCP
- [ ] Filter Confluence pages by configured spaces, labels, reporting period, optional parent IDs, and relevant children. — custom skill
- [ ] Exclude archived, deleted, draft, inaccessible, attachment, private-comment, and out-of-scope content. — custom skill
- [ ] Deduplicate Confluence pages selected through multiple criteria. — custom skill
- [ ] Preserve source links and reporting-period metadata for selected Confluence updates. — custom skill
- [ ] Normalize Confluence pages into project updates, risks, decisions, blockers, and action items. — custom skill
- [ ] Prefer Jira for issue and sprint metrics and Confluence for documented updates and stakeholder decisions. — custom skill
- [ ] Report conflicting source facts without silently selecting or merging incompatible values. — custom skill
- [ ] Generate a clearly labeled partial report when Confluence is unavailable but Jira core data is available. — custom skill
- [ ] Stop without a misleading success report when Jira core project or sprint data is unavailable. — custom skill
- [ ] Preserve previous report files when source retrieval or rendering fails. — custom skill
- [ ] Add a provider-neutral LLM narrative boundary with assistance disabled by default. — custom skill
- [ ] Require explicit configuration and opt-in before sending report context to an LLM. — custom skill
- [ ] Minimize and redact narrative context and exclude credentials, full descriptions, private comments, and unnecessary personal data. — custom skill
- [ ] Validate that optional narrative output does not add unsupported metrics or facts. — custom skill
- [ ] Fall back to deterministic narrative generation if the LLM is unavailable or returns invalid output. — custom skill
- [ ] Disclose external data processing and LLM usage in report metadata. — custom skill
- [ ] Defer scheduling and distribution; keep report generation on demand for the MVP. — custom skill

## Testing

- [ ] Add unit tests for configuration parsing and invalid-scope rejection. — custom skill
- [ ] Add unit tests for reporting-period boundaries and time-zone behavior. — custom skill
- [ ] Add unit tests for issue, bug, blocked, in-progress, completed, and pending counts. — custom skill
- [ ] Add unit tests for story-point and issue-count completion calculations. — custom skill
- [ ] Add unit tests for sprint scope additions, removals, and unavailable history. — custom skill
- [ ] Add unit tests for period changes and previous-period comparisons. — custom skill
- [ ] Add unit tests for configurable health rules and precedence. — custom skill
- [ ] Add unit tests for manual health overrides and rule-reason rendering. — custom skill
- [ ] Add tests ensuring missing values produce `Unavailable` rather than invented values. — custom skill
- [ ] Add tests for full issue-description omission and sensitive-data redaction. — custom skill
- [ ] Add tests for supplemental-input provenance and source-derived fact separation. — custom skill
- [ ] Add Jira Rovo MCP integration tests using mocked paginated project and issue responses. — custom skill
- [ ] Add Jira MCP integration tests for authentication, permission, rate-limit, timeout, malformed-response, and pagination failures. — custom skill
- [ ] Add Confluence selection tests for labels, parent pages, date criteria, and deduplication. — custom skill
- [ ] Add Confluence exclusion tests for drafts, archived pages, private comments, attachments, and out-of-scope pages. — custom skill
- [ ] Add tests for source conflicts and Jira-versus-Confluence precedence. — custom skill
- [ ] Add tests for partial Confluence and unavailable Jira core-data behavior. — custom skill
- [ ] Add tests for OAuth credential absence in configuration, logs, and generated reports. — custom skill
- [ ] Add tests for Markdown section coverage and a 150–250-word executive summary. — custom skill
- [ ] Add tests for report filename uniqueness and overwrite protection. — custom skill
- [ ] Add CLI end-to-end tests for successful generation and visible failures. — custom skill
- [ ] Run a representative report and verify it is concise, reproducible, and 2–4 pages. — custom skill
- [ ] Measure a representative local and integration run against a practical interactive runtime target. — custom skill
- [ ] Add regression tests for all acceptance criteria before declaring the MVP complete. — custom skill

## Documentation

- [ ] Document project scope, MVP boundaries, and deferred scheduling or distribution features. — custom skill
- [ ] Document local setup, virtual-environment creation, dependencies, CLI commands, and sample execution. — custom skill
- [ ] Document the JSON or YAML configuration format and provide an example with placeholder values. — custom skill
- [ ] Document Jira and Confluence read permissions, project and space selection, custom-field mappings, Rovo MCP OAuth, and read-only access. — custom skill
- [ ] Document Rovo MCP OAuth setup and environment or OS secret-store handling where supported. — custom skill
- [ ] Document the reporting-period default and time-zone behavior. — custom skill
- [ ] Document supplemental-input fields and show that supplemental facts are explicitly distinguished. — custom skill
- [ ] Document health-rule thresholds, precedence, override syntax, and rationale requirements. — custom skill
- [ ] Document normalized data models and source provenance. — custom skill
- [ ] Document unavailable-data behavior and partial-report semantics. — custom skill
- [ ] Document pagination, rate-limit, retry, authentication, permission, and malformed-response handling. — custom skill
- [ ] Document Markdown report structure and the 150–250-word executive-summary target. — custom skill
- [ ] Document redaction and issue-description boundaries. — custom skill
- [ ] Document optional LLM enablement, provider selection, privacy review, data minimization, and fallback behavior. — custom skill
- [ ] Document local report retention and output sensitivity. — custom skill
- [ ] Add runbooks for configuration validation failures and Jira or Confluence source outages. — custom skill
- [ ] Record security, privacy, and auditability decisions for the MVP. — custom skill

## MCP and Custom Skill Architecture Decision

Atlassian Rovo MCP was selected as the standard retrieval boundary instead of a custom Jira or Confluence REST client because it provides supported Atlassian tools for issue search, issue detail, issue comments, Confluence search, Confluence content retrieval, and Teamwork Graph context. The application should use Rovo MCP OAuth and appropriate Atlassian read permissions; do not assume or invent API-token, dedicated-account, or client-secret requirements.

Available Jira and Confluence tools:

- `Atlassian-Rovo-MCP-searchJiraIssuesUsingJql` provides JQL issue search and issue-list retrieval.
- `Atlassian-Rovo-MCP-getJiraIssue` retrieves one Jira or JSM issue by key or ID.
- `Atlassian-Rovo-MCP-listJiraIssueComments` retrieves paginated Jira issue comments.
- `Atlassian-Rovo-MCP-searchConfluence` searches Confluence content using CQL.
- `Atlassian-Rovo-MCP-getConfluenceContent` retrieves Confluence content by ID or URL.
- `Atlassian-Rovo-MCP-getGraphContext` retrieves connected Atlassian and third-party context for supported entities.
- `Atlassian-Rovo-MCP-getGraphObject` hydrates complete data for objects identified through Teamwork Graph.
- `Atlassian-Rovo-MCP-discover` finds additional Atlassian operations not already directly exposed.
- `Atlassian-Rovo-MCP-executeRead` executes a verified discovered read-only Atlassian operation.

Project, board, sprint, and changelog retrieval can use Jira standard tools where sufficient, but sprint and changelog support is not exposed by a dedicated verified direct tool in the current tool inventory. Jira project, board, sprint, and changelog operations require exact support verification through `Atlassian-Rovo-MCP-discover`, followed by `Atlassian-Rovo-MCP-executeRead`. Project-specific field mappings or unavailable operations must be reported rather than assumed.

Custom skills remain responsible for configuration and validation, reporting-period filtering, normalization, pagination and error adaptation, calculations, sprint scope and health rules, conflict handling, provenance, Markdown generation, CLI behavior, testing, and documentation. MCPs provide standard data retrieval; custom skills implement application-specific logic and report construction.

The read-only security boundary prohibits Jira or Confluence create, update, transition, comment-edit, delete, or other mutating operations. Retrieval must use OAuth authentication and the minimum Atlassian read permissions required for the configured projects and spaces.

Capabilities still requiring verification include exact discovered project, board, sprint, and changelog read operations, the exact fields and pagination behavior returned by those operations, permission behavior, and whether every required Confluence or Jira source can be accessed by the MCP session.
