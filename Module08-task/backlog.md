# Weekly Status Report Generator Implementation Backlog

## Prioritization

- Primary priority: MVP CLI with local, deterministic Markdown report generation.
- Delivery approach: strict MVP-first.
- Live Jira and Confluence integrations follow the local MVP.
- Optional LLM assistance is disabled by default and implemented only after core reporting is stable.

## Setup

- [ ] Create a Python package structure for CLI, configuration, source connectors, normalization, analysis, rendering, and output. — custom skill
- [ ] Add a dependency manifest and a repeatable local virtual-environment setup. — custom skill | GitHub: [#1](https://github.com/asaravanabalan/jira-confluence-automation/issues/1)
- [ ] Define the supported Python version and document how to install and run the project. — custom skill | GitHub: [#2](https://github.com/asaravanabalan/jira-confluence-automation/issues/2)
- [ ] Add base configuration for Atlassian Cloud, reporting period, output directory, field mappings, health rules, and optional Confluence labels. — custom skill
- [ ] Add a JSON or YAML schema for structured supplemental input. — custom skill | GitHub: [#3](https://github.com/asaravanabalan/jira-confluence-automation/issues/3)
- [ ] Configure access to Atlassian Rovo MCP through its OAuth flow and required read-only Atlassian permissions; do not store secrets in source control. — MCP
- [ ] Add a `.gitignore` entry for local secrets, virtual environments, caches, and generated reports. — custom skill | GitHub: [#4](https://github.com/asaravanabalan/jira-confluence-automation/issues/4)
- [ ] Add a CLI entry point with `--help`, `--config`, `--period`, `--output`, and `--supplemental-input` options. — custom skill | GitHub: [#5](https://github.com/asaravanabalan/jira-confluence-automation/issues/5)
- [ ] Define normalized record types for projects, issues, sprints, pages, risks, decisions, and action items. — custom skill
- [ ] Add a structured logging format that excludes credentials and unnecessary issue or page content. — custom skill | GitHub: [#6](https://github.com/asaravanabalan/jira-confluence-automation/issues/6)
- [ ] Create fixtures for a representative sprint, issues, bugs, Confluence pages, risks, and action items. — custom skill | GitHub: [#7](https://github.com/asaravanabalan/jira-confluence-automation/issues/7)
- [ ] Configure a test runner and a baseline lint or formatting command. — custom skill | GitHub: [#8](https://github.com/asaravanabalan/jira-confluence-automation/issues/8)

## Core Features

- [ ] Implement configuration loading and validation for required project scope and output settings. — custom skill | GitHub: [#9](https://github.com/asaravanabalan/jira-confluence-automation/issues/9)
- [ ] Reject empty or missing Jira project keys and Confluence space keys before data retrieval. — custom skill
- [ ] Validate the reporting period and enforce a configured time zone. — custom skill | GitHub: [#10](https://github.com/asaravanabalan/jira-confluence-automation/issues/10)
- [ ] Implement the proposed default period: the previous seven complete calendar days. — custom skill | GitHub: [#11](https://github.com/asaravanabalan/jira-confluence-automation/issues/11)
- [ ] Implement or document explicit reporting-week boundaries for override by configuration. — custom skill | GitHub: [#12](https://github.com/asaravanabalan/jira-confluence-automation/issues/12)
- [ ] Implement a structured supplemental-input parser for decisions, plans, health overrides, risks, and action items. — custom skill | GitHub: [#13](https://github.com/asaravanabalan/jira-confluence-automation/issues/13)
- [ ] Label every supplemental input as non-source-derived in the report. — custom skill | GitHub: [#14](https://github.com/asaravanabalan/jira-confluence-automation/issues/14)
- [ ] Implement the normalized issue model, including type, status, priority, assignee, dates, sprint, points, labels, components, dependencies, and blocker indicator. — custom skill | GitHub: [#15](https://github.com/asaravanabalan/jira-confluence-automation/issues/15)
- [ ] Implement the normalized sprint model, including ID, name, dates, goal, committed points, completed points, remaining points, and scope changes. — custom skill | GitHub: [#16](https://github.com/asaravanabalan/jira-confluence-automation/issues/16)
- [ ] Implement period filtering for issue creation, updates, resolution, and sprint membership changes. — custom skill | GitHub: [#17](https://github.com/asaravanabalan/jira-confluence-automation/issues/17)
- [ ] Calculate completed, in-progress, pending, blocked, and bug counts. — custom skill | GitHub: [#18](https://github.com/asaravanabalan/jira-confluence-automation/issues/18)
- [ ] Calculate story-point completion and issue-count completion percentages. — custom skill | GitHub: [#19](https://github.com/asaravanabalan/jira-confluence-automation/issues/19)
- [ ] Identify issues completed during the reporting period from source history. — custom skill | GitHub: [#20](https://github.com/asaravanabalan/jira-confluence-automation/issues/20)
- [ ] Calculate sprint scope additions and removals when history is available. — custom skill | GitHub: [#21](https://github.com/asaravanabalan/jira-confluence-automation/issues/21)
- [ ] Mark unavailable sprint history and scope-change values explicitly. — custom skill | GitHub: [#22](https://github.com/asaravanabalan/jira-confluence-automation/issues/22)
- [ ] Compare sprint and issue metrics with the previous period when history supports the comparison. — custom skill | GitHub: [#23](https://github.com/asaravanabalan/jira-confluence-automation/issues/23)
- [ ] Aggregate work without ranking or presenting individual employee performance. — custom skill | GitHub: [#24](https://github.com/asaravanabalan/jira-confluence-automation/issues/24)
- [ ] Define configurable health rules for critical blockers, milestone risk, sprint progress, and material scope change. — custom skill | GitHub: [#25](https://github.com/asaravanabalan/jira-confluence-automation/issues/25)
- [ ] Add health-rule precedence and a deterministic reason list for Green, Amber, or Red. — custom skill | GitHub: [#26](https://github.com/asaravanabalan/jira-confluence-automation/issues/26)
- [ ] Support a manual health override containing both status and rationale. — custom skill | GitHub: [#27](https://github.com/asaravanabalan/jira-confluence-automation/issues/27)
- [ ] Render `Overridden` and preserve the rule-based status reasons when an override is applied. — custom skill | GitHub: [#28](https://github.com/asaravanabalan/jira-confluence-automation/issues/28)
- [ ] Implement deterministic executive-summary generation from verified metrics and source-derived facts. — custom skill | GitHub: [#29](https://github.com/asaravanabalan/jira-confluence-automation/issues/29)
- [ ] Add Markdown rendering for title, project, reporting period, and generation time. — custom skill | GitHub: [#30](https://github.com/asaravanabalan/jira-confluence-automation/issues/30)
- [ ] Add Markdown rendering for executive summary and overall project health. — custom skill | GitHub: [#31](https://github.com/asaravanabalan/jira-confluence-automation/issues/31)
- [ ] Add Markdown rendering for accomplishments, sprint progress, completed work, and in-progress work. — custom skill | GitHub: [#32](https://github.com/asaravanabalan/jira-confluence-automation/issues/32)
- [ ] Add Markdown rendering for bugs, blockers, dependencies, risks, decisions, priorities, and action items. — custom skill | GitHub: [#33](https://github.com/asaravanabalan/jira-confluence-automation/issues/33)
- [ ] Add concise risk, decision, action-item, and data-limitations tables. — custom skill | GitHub: [#34](https://github.com/asaravanabalan/jira-confluence-automation/issues/34)
- [ ] Keep detailed issue lists conditional and omit full issue descriptions. — custom skill | GitHub: [#35](https://github.com/asaravanabalan/jira-confluence-automation/issues/35)
- [ ] Mark missing owners, dates, metrics, sources, and fields as `Unavailable`. — custom skill | GitHub: [#36](https://github.com/asaravanabalan/jira-confluence-automation/issues/36)
- [ ] Prevent the generator from inventing owners, dates, risks, decisions, mitigations, or actions. — custom skill | GitHub: [#37](https://github.com/asaravanabalan/jira-confluence-automation/issues/37)
- [ ] Add provenance metadata for source-derived facts, reporting period, and configured sources. — custom skill | GitHub: [#38](https://github.com/asaravanabalan/jira-confluence-automation/issues/38)
- [ ] Generate a unique period-based filename and create the configured output directory if needed. — custom skill | GitHub: [#39](https://github.com/asaravanabalan/jira-confluence-automation/issues/39)
- [ ] Refuse to overwrite an existing report unless overwrite is explicitly requested. — custom skill | GitHub: [#40](https://github.com/asaravanabalan/jira-confluence-automation/issues/40)
- [ ] Return clear CLI success output containing the generated report path. — custom skill | GitHub: [#41](https://github.com/asaravanabalan/jira-confluence-automation/issues/41)
- [ ] Return clear CLI failures for invalid configuration, unavailable core data, and output write errors. — custom skill | GitHub: [#42](https://github.com/asaravanabalan/jira-confluence-automation/issues/42)

## Integration

- [ ] Integrate Atlassian Rovo MCP as the read-only Jira and Confluence retrieval mechanism for project, issue, changelog, sprint, and page data. — MCP | GitHub: [#43](https://github.com/asaravanabalan/jira-confluence-automation/issues/43)
- [ ] Authenticate through the Rovo MCP OAuth mechanism and appropriate Atlassian read permissions. — MCP | GitHub: [#44](https://github.com/asaravanabalan/jira-confluence-automation/issues/44)
- [ ] Add configurable mapping for Jira custom fields and estimated-effort fields. — custom skill | GitHub: [#45](https://github.com/asaravanabalan/jira-confluence-automation/issues/45)
- [ ] Handle pagination exposed by Jira MCP tools, bounded retries for retryable MCP failures, and retry guidance when available. — custom skill | GitHub: [#46](https://github.com/asaravanabalan/jira-confluence-automation/issues/46)
- [ ] Handle authentication, permission, rate-limit, timeout, malformed-response, and pagination failures exposed by MCP. — custom skill | GitHub: [#47](https://github.com/asaravanabalan/jira-confluence-automation/issues/47)
- [ ] Fetch only configured Jira project keys and boards using the Rovo MCP standard retrieval tools or verified discovered read operations. — MCP | GitHub: [#48](https://github.com/asaravanabalan/jira-confluence-automation/issues/48)
- [ ] Normalize Jira project, issue, changelog, and sprint responses into common models. — custom skill | GitHub: [#49](https://github.com/asaravanabalan/jira-confluence-automation/issues/49)
- [ ] Mark custom fields as unavailable when permissions or mappings do not provide them. — custom skill | GitHub: [#50](https://github.com/asaravanabalan/jira-confluence-automation/issues/50)
- [ ] Integrate Atlassian Rovo MCP as the read-only Confluence retrieval mechanism for configured spaces and pages. — MCP | GitHub: [#51](https://github.com/asaravanabalan/jira-confluence-automation/issues/51)
- [ ] Configure Rovo MCP OAuth and least-privilege Atlassian read permissions for the required Confluence sources. — MCP | GitHub: [#52](https://github.com/asaravanabalan/jira-confluence-automation/issues/52)
- [ ] Filter Confluence pages by configured spaces, labels, reporting period, optional parent IDs, and relevant children. — custom skill | GitHub: [#53](https://github.com/asaravanabalan/jira-confluence-automation/issues/53)
- [ ] Exclude archived, deleted, draft, inaccessible, attachment, private-comment, and out-of-scope content. — custom skill | GitHub: [#54](https://github.com/asaravanabalan/jira-confluence-automation/issues/54)
- [ ] Deduplicate Confluence pages selected through multiple criteria. — custom skill | GitHub: [#55](https://github.com/asaravanabalan/jira-confluence-automation/issues/55)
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
- [ ] Add CLI end-to-end tests for successful generation and visible failures. — custom skill | GitHub: [#56](https://github.com/asaravanabalan/jira-confluence-automation/issues/56)
- [ ] Run a representative report and verify it is concise, reproducible, and 2–4 pages. — custom skill | GitHub: [#57](https://github.com/asaravanabalan/jira-confluence-automation/issues/57)
- [ ] Measure a representative local and integration run against a practical interactive runtime target. — custom skill
- [ ] Add regression tests for all acceptance criteria before declaring the MVP complete. — custom skill | GitHub: [#58](https://github.com/asaravanabalan/jira-confluence-automation/issues/58)

## Documentation

- [ ] Document project scope, MVP boundaries, and deferred scheduling or distribution features. — custom skill | GitHub: [#59](https://github.com/asaravanabalan/jira-confluence-automation/issues/59)
- [ ] Document local setup, virtual-environment creation, dependencies, CLI commands, and sample execution. — custom skill | GitHub: [#60](https://github.com/asaravanabalan/jira-confluence-automation/issues/60)
- [ ] Document the JSON or YAML configuration format and provide an example with placeholder values. — custom skill | GitHub: [#61](https://github.com/asaravanabalan/jira-confluence-automation/issues/61)
- [ ] Document Jira and Confluence read permissions, project and space selection, custom-field mappings, Rovo MCP OAuth, and read-only access. — custom skill
- [ ] Document Rovo MCP OAuth setup and environment or OS secret-store handling where supported. — custom skill
- [ ] Document the reporting-period default and time-zone behavior. — custom skill | GitHub: [#62](https://github.com/asaravanabalan/jira-confluence-automation/issues/62)
- [ ] Document supplemental-input fields and show that supplemental facts are explicitly distinguished. — custom skill | GitHub: [#63](https://github.com/asaravanabalan/jira-confluence-automation/issues/63)
- [ ] Document health-rule thresholds, precedence, override syntax, and rationale requirements. — custom skill | GitHub: [#64](https://github.com/asaravanabalan/jira-confluence-automation/issues/64)
- [ ] Document normalized data models and source provenance. — custom skill | GitHub: [#65](https://github.com/asaravanabalan/jira-confluence-automation/issues/65)
- [ ] Document unavailable-data behavior and partial-report semantics. — custom skill
- [ ] Document pagination, rate-limit, retry, authentication, permission, and malformed-response handling. — custom skill
- [ ] Document Markdown report structure and the 150–250-word executive-summary target. — custom skill | GitHub: [#66](https://github.com/asaravanabalan/jira-confluence-automation/issues/66)
- [ ] Document redaction and issue-description boundaries. — custom skill | GitHub: [#67](https://github.com/asaravanabalan/jira-confluence-automation/issues/67)
- [ ] Document optional LLM enablement, provider selection, privacy review, data minimization, and fallback behavior. — custom skill
- [ ] Document local report retention and output sensitivity. — custom skill | GitHub: [#68](https://github.com/asaravanabalan/jira-confluence-automation/issues/68)
- [ ] Add runbooks for configuration validation failures and Jira or Confluence source outages. — custom skill
- [ ] Record security, privacy, and auditability decisions for the MVP. — custom skill | GitHub: [#69](https://github.com/asaravanabalan/jira-confluence-automation/issues/69)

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
