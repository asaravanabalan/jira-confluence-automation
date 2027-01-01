# Module 08 Completion Report

## Tracked Files
project_spec.md

## Spec Commit History
911fafa Add weekly status report generator specification

## project_spec.md Contents
# Weekly Status Report Generator — Technical Specification

## 1. Purpose and scope

Build an independent learning project for a generic software development team. The tool retrieves project information from configured Jira and Confluence Cloud spaces and produces a concise, stakeholder-ready weekly status report.

This specification is not based on any real client, company, product, or project. The initial version is a command-line tool that generates a local Markdown file. It does not distribute reports or modify Jira or Confluence.

## 2. Business requirements

The report should help Project Managers, Delivery Managers, Product Owners, and client stakeholders:

- Understand completed, in-progress, and pending work.
- Assess sprint health, commitments, completion, remaining work, and scope changes.
- Identify blockers, dependencies, delivery risks, and mitigation actions.
- Review aggregate work-completion trends, unresolved bugs, and outstanding tasks without ranking individual employees.
- See upcoming priorities, milestones, and planned activities.
- Identify decisions, management attention, resource allocation, or stakeholder intervention required.
- Track action items, owners, and target dates.
- Compare significant changes with the previous reporting period.

Facts derived from source systems, risks, and decisions requiring attention must be distinguishable in the report.

## 3. Functional requirements

### 3.1 Configuration and execution

- Provide a CLI for configuring and running report generation.
- Restrict retrieval to explicitly configured Jira project keys and Confluence space keys.
- Allow configuration of relevant Confluence labels, optional parent page IDs, report output directory, reporting period, field mappings, and health rules.
- Accept a structured supplemental input file for context unavailable in Jira or Confluence, including decisions, next-period plans, and health overrides. Clearly distinguish supplemental inputs from source-derived facts.
- Support on-demand generation in the initial version. Weekly scheduled execution is a later capability.
- Generate one report per configured project by default; portfolio roll-up behavior is not part of the initial scope.

### 3.2 Jira data

Jira is the primary source for issue and sprint metrics. For configured projects, retrieve available:

- Project name, key, owner, and status.
- Stories, tasks, bugs, and epics: issue ID/key, summary, issue type, current status, priority, assignee, reporter, sprint, story points or estimated effort, created/updated/due/resolution dates, labels, components, linked issues/dependencies, and blocker indicators.
- Sprint name and ID, start/end dates, goal, committed/completed/remaining story points, and scope added or removed during the sprint.
- Relevant issue changes during the reporting period and, where available, sprint membership/history needed to calculate scope changes.

Use Jira as the source of truth for issue and sprint metrics. Support configurable mappings for Jira custom fields and fields that vary by project. If a field or history endpoint is unavailable, mark the resulting value as unavailable; do not infer or invent it.

Issue summaries may appear in the report as needed. Full issue descriptions must not be reproduced in reports by default. If description text is needed for an enabled summarization feature, minimize and redact it first; do not include sensitive or irrelevant content.

### 3.3 Confluence data

Confluence supplements Jira with project updates, risks, decisions, and action items. Retrieve only from configured spaces and include pages selected by:

1. Configured space keys.
2. Configured labels (initial examples: `weekly-status`, `project-update`, `sprint-review`, `project-risk`, `blocker`, `action-items`).
3. Reporting-period date criteria.
4. Optional configured parent pages and relevant children.

Include previously published pages updated during the reporting period and, where configured, older pages containing active risks or unresolved action items. Deduplicate selected pages.

Exclude archived/deleted pages, drafts or unpublished content where applicable, inaccessible pages, attachments, private comments, and pages outside configured spaces or unrelated to the selected project. Respect Confluence permissions of the integration account.

### 3.4 Report content and output

The primary output is Markdown (`.md`). HTML may be added later; PDF and Word are future enhancements.

Target a concise report of approximately 2–4 pages, with a 150–250-word executive summary. Use professional, non-technical language in the summary and compact tables for structured metrics, risks, and action items. Do not include charts in the initial version. Include detailed issue lists only when relevant.

Recommended report sections:

1. Title, project, reporting period, and generation date.
2. Executive summary.
3. Overall project health (Green/Amber/Red), rationale, and override indicator if applicable.
4. Key accomplishments.
5. Sprint progress and scope changes.
6. Completed stories and tasks.
7. In-progress and pending work.
8. Bugs and defects summary.
9. Blockers and dependencies.
10. Risks, impacts, and mitigation actions.
11. Decisions or stakeholder intervention required.
12. Upcoming activities and priorities.
13. Action items, owners, target dates, and source/status where available.
14. Data limitations or unavailable sources/fields.

Include only available, relevant data. Do not fabricate owners, dates, metrics, decisions, causes, or mitigation plans. Mark unavailable values explicitly.

### 3.5 Project health

- Calculate health using configurable, explainable rules applied to delivery indicators such as critical blockers, milestone risk, sprint progress, and material scope changes.
- Include the rule-based reasons for the assigned status.
- Permit an explicit manual override with a recorded rationale; show that the status was overridden.
- Thresholds and exact rule precedence are configuration decisions and must be finalized before implementation.

### 3.6 Historical comparison

- Use Jira issue/sprint history where available to identify changes during the reporting period.
- Compare with the previous period where source history supports it.
- Prior local reports may be used as an optional comparison aid, but they are not required to generate a report.
- Do not present historical comparisons as individual employee performance measures.

### 3.7 Narrative generation

- Calculate metrics, counts, health, and date comparisons deterministically.
- Support an optional LLM-assisted narrative for summaries or synthesis; it must not be required for core report generation.
- Keep the LLM provider configurable and disabled unless explicitly enabled and configured.
- Send only the minimum relevant, redacted context to an LLM. Never send credentials. Source facts and calculated metrics must remain authoritative; the narrative must not introduce unsupported claims.
- Identify this integration as an external data-processing boundary and disclose when LLM assistance was used.

## 4. Non-functional requirements

- **Correctness:** Metrics and date-window calculations must be reproducible, and source-derived facts must be traceable to their source.
- **Reliability:** Handle API pagination, rate limits, transient failures, and partial source availability without silently presenting incomplete data as complete.
- **Security:** Use least-privilege read access; protect credentials and minimize retained or transmitted project data.
- **Usability:** Provide clear CLI help, configuration validation, progress/error messages, and an understandable Markdown report.
- **Maintainability:** Keep source connectors, normalized data, metric/health calculations, narrative generation, and rendering separable.
- **Portability:** Keep implementation and configuration suitable for a local developer environment; exact language and packaging are implementation decisions.
- **Performance:** Complete a typical configured project report within a practical interactive runtime; establish a measurable target after representative test data is available.
- **Auditability:** Retain generation time, reporting period, configured sources, data limitations, and whether manual health override or LLM assistance was used, without logging secrets or unnecessary personal data.

## 5. Integrations

### Jira Cloud

- Use Jira Cloud REST APIs for project, issue, and issue-history data; use the relevant Jira Software sprint/board APIs where required and permitted.
- Authenticate with a scoped Atlassian API token associated with a dedicated service account for the prototype.
- Request only read permissions needed for configured projects and sprint data.

### Confluence Cloud

- Use Confluence Cloud REST APIs to search configured spaces, labels, and parent/child page relationships and read relevant page content.
- Use the same service-account identity if practical, with separately limited read access to configured spaces.

### Optional LLM service

- Provider and deployment are undecided. Implement behind a provider boundary if enabled.
- Before enabling, select a provider and verify its data handling, retention, and privacy terms against the project's data policy.

## 6. Data requirements and boundaries

### In scope

- Configured Jira projects and Confluence spaces only.
- Reporting-period project/sprint progress and relevant changes.
- Relevant published project updates, decisions, risks, and action items.
- Supplemental structured user input explicitly provided for the report.

### Excluded

- Unrelated projects/spaces, deleted or archived projects, attachments, private comments/discussions, and detailed audit logs.
- Credentials, passwords, authentication tokens, and financial, billing, or payroll data.
- Personal information unrelated to project delivery and individual employee productivity/performance rankings.
- Full issue descriptions containing sensitive information.

The brief requested issue descriptions as a possible source field while also excluding full descriptions containing sensitive information. The safe initial interpretation is to omit full descriptions from report output and use only minimized, redacted excerpts if specifically needed for optional narrative generation.

## 7. Proposed architecture

Recommended local CLI architecture:

1. **Configuration/input layer:** Validate project/space scope, fields, reporting period, selection criteria, output path, health rules, and supplemental input.
2. **Atlassian connectors:** Read-only Jira and Confluence clients with pagination, bounded retries, and explicit permission/rate-limit errors.
3. **Normalization layer:** Convert API-specific fields and custom mappings into common project, issue, sprint, page, risk, decision, and action-item records.
4. **Analysis layer:** Compute period changes, sprint metrics, aggregate bug/task summaries, and configurable health with reasons.
5. **Optional narrative layer:** Build a minimized prompt/context from approved normalized facts and validate the response against source data; bypass entirely when disabled.
6. **Markdown renderer:** Render the fixed report structure, clearly label unavailable data, supplemental inputs, health overrides, and partial results.
7. **Local output layer:** Write the report to a configured folder. Use a unique period-based filename and avoid replacing an existing report unless the user explicitly requests it.

The design should keep API clients and the renderer independent so the CLI can later support scheduled execution or additional formats without changing metric rules.

## 8. Automation workflow

1. User invokes the CLI with a validated configuration and reporting period (or accepts the documented default).
2. Load credentials from an approved local secret source; never from checked-in configuration.
3. Fetch only configured Jira projects and Confluence spaces, respecting account permissions.
4. Select and deduplicate Confluence pages using configured labels, date rules, and optional parent pages.
5. Normalize records, identify unavailable fields/sources, and compute deterministic metrics and changes.
6. Apply configured health rules and any explicit override.
7. If enabled, pass only minimized/redacted context to the configured LLM; otherwise use deterministic template text.
8. Generate Markdown, annotate limitations and any partial-data status, and write a new local file without silently overwriting an existing one.
9. Return a clear success or failure result and output path. Do not email, publish, or otherwise distribute the report.

Initial execution is on demand. A later scheduler may invoke the same workflow weekly, with configurable day, time, time zone, and reporting-period boundaries.

## 9. Security and privacy

- Store the scoped API token outside project files, using an environment variable or OS secret store. Never commit, print, or log the token.
- Use a dedicated least-privilege service account with read-only access only to configured Jira projects and Confluence spaces.
- Do not attempt to bypass Jira or Confluence permissions.
- Exclude secrets, private comments, attachments, and unrelated content from extraction and output.
- Treat generated reports and supplemental files as potentially sensitive; save locally to a configured directory and do not distribute automatically.
- Retain reports in the configured output folder without automatic deletion in the MVP; users manage retention and deletion.
- If LLM assistance is enabled, require explicit opt-in, redact/minimize input, disclose use in report metadata, and configure only after provider data handling is reviewed.
- Avoid logging full issue/page content. Log operational metadata and actionable errors only.

## 10. Error handling

- **Invalid configuration:** Stop before API calls and identify the invalid setting.
- **Authentication failure (401):** Stop with a clear credential/configuration error; do not retry indefinitely.
- **Permission failure (403):** Report the inaccessible configured project/space and affected data; never substitute access from another source.
- **Rate limiting/transient network errors:** Respect server retry guidance and use bounded retries; surface final failure.
- **Pagination or malformed responses:** Do not treat an incomplete fetch as complete. Record the affected source and mark report partial or fail according to core-data availability.
- **Missing fields/custom fields:** Mark as unavailable and continue where safe.
- **Confluence unavailable or partial:** If Jira core project/sprint data is available, generate a clearly labeled partial report identifying the missing Confluence source/data.
- **Jira core project/sprint data unavailable:** Fail visibly without generating a success-shaped report. Preserve previous report files.
- **LLM unavailable/invalid output:** Fall back to deterministic narrative templates and disclose that LLM synthesis was unavailable; never drop verified metrics or invent content.
- **Output path/write failure:** Report the error and do not claim successful generation.
- **Conflicting source facts:** Prefer Jira for issue/sprint metrics and Confluence for documented updates/decisions/risks; identify unresolved conflicts rather than silently reconciling them.

## 11. Acceptance criteria

1. Given valid configuration, the CLI retrieves data only from explicitly configured Jira projects and Confluence spaces.
2. Jira issue and sprint metrics in the report match source records for the selected reporting period, including completed, remaining, and scope-added/removed work where the required history is available.
3. Confluence selection honors configured spaces, labels, date criteria, and optional parent pages; excluded or inaccessible pages are not reported.
4. A Markdown report contains the agreed sections, a 150–250-word executive summary, and concise structured tables, with an overall target of 2–4 pages.
5. The report distinguishes facts, risks, stakeholder decisions, supplemental inputs, and any manual health override.
6. Health status is accompanied by rule-based reasons; an explicit override and its rationale are visible.
7. Missing values are marked unavailable and no values, owners, dates, risks, decisions, or actions are invented.
8. If Confluence is unavailable but Jira core data is available, the tool produces a clearly labeled partial report; if Jira core data is unavailable, the tool fails visibly and does not produce a misleading report.
9. Credentials are not present in generated reports, logs, or checked-in configuration; API access remains read-only and permission-bound.
10. With LLM assistance disabled, report generation still works using deterministic metrics and templates. If enabled, only configured minimized/redacted context is sent and LLM output cannot override verified source metrics.
11. Reports are saved locally without automatic external distribution and without silently overwriting an existing report.
12. On-demand generation is supported; weekly scheduled execution is explicitly deferred.

## 12. Assumptions

- Atlassian Cloud is the initial target.
- A scoped API token and dedicated service account are acceptable for this single-user learning prototype.
- The initial interface is a local CLI and the initial output is Markdown.
- The initial run is on demand; weekly scheduling is a later capability.
- Project and space keys, Confluence labels, and optional parent page IDs are configurable.
- Jira is authoritative for issue/sprint metrics; Confluence is supplementary.
- If no reporting period is supplied, a default period must be configured; a prior seven complete calendar days is a proposed default, using a configured time zone.
- No external report distribution is required in the initial version.
- Token storage uses an environment variable or OS secret store; generated reports are retained in the output folder without automatic deletion.
- Optional LLM narrative is disabled by default and requires a separately selected provider.
- One report per configured project is the initial behavior; no portfolio roll-up is required.

## 13. Risks and unresolved questions

| Item | Risk or decision needed | Recommended handling |
|---|---|---|
| Jira configuration variance | Project owner/status, story points, sprint access, and history may use custom fields or require different permissions. | Validate field mappings and API access before generation; mark unavailable fields. |
| Description-data tension | Descriptions were requested as a source field but full sensitive descriptions were excluded. | Omit full descriptions by default; use only redacted/minimized excerpts if explicitly needed. |
| Confluence selection | Labels, page hierarchy, and active-risk conventions may not be consistently maintained. | Make criteria configurable and report the applied selection rules/data limitations. |
| Health thresholds | Green/Amber/Red rule thresholds and precedence are not yet specified. | Agree and configure explicit rules before implementation; always show reasons and allow a justified override. |
| Reporting period | Week boundary, run day/time, and time zone are undecided. | Require an explicit period or configure the proposed previous-seven-complete-days default and time zone. |
| LLM provider/privacy | No provider is selected; project content may be sent outside the local environment if enabled. | Keep optional and disabled by default until provider terms and data handling are approved. |
| Historical comparisons | Jira history availability and prior local report retention may vary. | Prefer source history; label comparisons unavailable where history is incomplete. |
| Source quality | Stale statuses, missing owners/dates, and conflicting updates can reduce report quality. | Preserve provenance, identify conflicts, and never fill gaps with invented facts. |
| Output sensitivity | Local reports may contain stakeholder or delivery-sensitive details. | Use a controlled output folder and rely on user-managed retention; no automatic publication. |

Decisions still open before implementation include the final health thresholds, default reporting-week boundaries/time zone, LLM provider and data policy, and whether any selectively redacted issue-description content should be used beyond the MVP's safe default.
