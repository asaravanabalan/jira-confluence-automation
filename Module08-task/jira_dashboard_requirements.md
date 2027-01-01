# Jira Sprint Dashboard Requirements

## Document Purpose

This document summarizes the interview findings for a Jira sprint progress dashboard. It distinguishes:

- **Confirmed requirements:** Explicitly selected or stated by the stakeholder.
- **Recommendations:** Suggested approaches that require stakeholder approval.
- **Unresolved items:** Details not yet known or decided.

No implementation has started.

## 1. Project Objectives

The project will provide a Jira sprint dashboard for:

- Project Managers
- Scrum Masters
- Development team members

The dashboard will help users monitor and understand:

- Whether a sprint is on track
- Velocity and historical team performance
- Blocked issues and at-risk work
- Sprint scope changes
- Carryover work from previous sprints

## 2. Scope

### Initial Scope

- One team
- Team identified as a Jira project
- One Jira project
- Embedded within Jira
- Active sprint shown by default
- Completed sprints available for velocity analysis
- Future, active, and completed sprints selectable

### Out of Scope or Not Yet Confirmed

- Multiple-team support
- Jira deployment selection
- Jira project key/name
- Jira board configuration
- Jira Cloud, Server, or Data Center integration details
- Jira base URL
- Automated or scheduled reports
- A finalized sprint-health threshold
- Final subtasks and Task counting rules

## 3. Business Requirements

| ID | Requirement |
|---|---|
| BR-1 | The dashboard must help stakeholders determine whether the active sprint is on track. |
| BR-2 | The dashboard must provide visibility into velocity and historical performance. |
| BR-3 | The dashboard must identify blocked issues that require attention. |
| BR-4 | The dashboard must show issues added or removed after sprint start. |
| BR-5 | The dashboard must identify work carried over from previous sprints. |
| BR-6 | Scrum Masters and Project Managers must be able to use the dashboard for sprint tracking and reporting. |
| BR-7 | Development team members must be able to inspect and drill into relevant sprint work. |
| BR-8 | Dashboard access must respect Jira permissions and the content that a user is allowed to see. |
| BR-9 | Aggregate dashboard views must be available to authorized users, with issue drill-down where permitted. |
| BR-10 | The dashboard must support reporting through CSV, Excel, and PDF exports. |

## 4. Functional Requirements

### 4.1 Dashboard and Navigation

| ID | Requirement |
|---|---|
| FR-1 | The solution must be delivered as an embedded page in Jira. |
| FR-2 | The dashboard must select the active sprint by default. |
| FR-3 | Users must be able to select future, active, and completed sprints. |
| FR-4 | Jira issue detail drill-down must be available to authorized users. |
| FR-5 | The dashboard must support manual or on-demand refresh if feasible. |

### 4.2 Required Views

The stakeholder confirmed these visualizations:

| ID | Visualization | Requirement |
|---|---|---|
| FR-6 | Burndown or burnup chart | Show sprint progress over elapsed sprint time. |
| FR-7 | Blocked issues list/table | Show Jira issues currently identified as blocked. |
| FR-8 | Scope-change table | Show issues added or removed after sprint start. |
| FR-9 | Velocity trend chart | Show completed-sprint performance and historical trends. |

The following views were suggested as recommendations but were not selected by the stakeholder:

- Sprint health summary cards
- Status stacked chart or status summary
- Carryover issues table
- Issue aging or time-in-status chart

The stakeholder did confirm sprint carryover as a business requirement, but the exact carryover visualization remains to be selected.

### 4.3 Filters

| ID | Filter |
|---|---|
| FR-10 | Sprint selector |
| FR-11 | Issue type |
| FR-12 | Priority |
| FR-13 | Issue status |
| FR-14 | Labels or components |
| FR-15 | Date range |

The stakeholder did not confirm filters for project/team, assignee, or other fields.

### 4.4 Data Detail and Exports

| ID | Requirement |
|---|---|
| FR-16 | The dashboard must show aggregate values to all authorized dashboard viewers. |
| FR-17 | Issue drill-down must be restricted to users permitted to see issue details. |
| FR-18 | Export options must include CSV, Excel, and PDF. |
| FR-19 | Exported data must contain only records that the current user is allowed to view. |
| FR-20 | Issue keys and titles must be hidden from drill-down where the user lacks Jira issue access. |

### 4.5 Access

| ID | Requirement |
|---|---|
| FR-21 | Access must be limited to specific Jira roles or named users/groups. |
| FR-22 | User authentication must use Jira accounts and existing Jira authentication. |
| FR-23 | The dashboard must not use a separate dashboard login unless this is later approved. |
| FR-24 | Every Jira data query must follow the viewer's existing Jira permissions. |

### 4.6 Sprint States

| ID | Requirement |
|---|---|
| FR-25 | All Jira sprint states must be available for selection: future, active, and completed. |
| FR-26 | The default view must be the active sprint. |
| FR-27 | If no active sprint exists, the dashboard must handle the state explicitly rather than displaying invalid or stale results. |

## 5. Sprint Metrics

### 5.1 Progress Unit

Confirmed input selections:

- Issue count
- Original estimate in hours
- Time remaining in hours

The stakeholder did not confirm story points as a selected metric.

Recommended approach:

- Use issue count as the primary confirmed sprint progress unit.
- Store original estimate and time remaining for future estimate-based views.
- Do not present those fields as story-point values.

### 5.2 Issue Counting

Confirmed requirement:

- Count only Stories and Bugs.

Not yet confirmed:

- Whether Tasks, Epics, and subtasks are included elsewhere
- Whether subtasks should be included in separate detail views
- Whether custom issue types should count

### 5.3 Sprint Health

The stakeholder confirmed:

- Sprint health will be based on remaining work versus elapsed sprint time.
- Separate red and amber health states are preferred.
- A custom health rule value of 20% was provided.

The recommendation is:

- Amber: remaining work is at least 10% outside the expected pace
- Red: remaining work is at least 25% outside the expected pace
- Blocked issues should override the normal health calculation and produce a red status

These 10%, 25%, and blocker-overrides are recommendations, not confirmed requirements. The stakeholder has not confirmed whether 20% means a single threshold or a specific red/amber boundary.

### 5.4 Working-Time Calculation

Confirmed requirements:

- Progress elapsed time must use business days.
- Working days are Monday through Friday.
- Jira team-calendar holiday data should be used if available.

If Jira team-calendar access is not available, holiday handling remains unresolved.

### 5.5 Velocity

The stakeholder did not confirm a fixed velocity window.

Recommended default:

- Last six completed sprints

Velocity requirements remain:

- A configurable or explicit lookback period must be selected.
- Velocity should calculate completed Stories and Bugs.
- The calculation must define how incomplete sprints, missing estimates, and moved issues are handled.

## 6. Jira Data Requirements

### 6.1 Deployment and Project

The following details are unresolved:

- Jira deployment type
- Jira Cloud, Jira Server, or Jira Data Center
- Jira base URL
- Jira project key or name
- Jira board or issue-filter configuration
- Whether Jira Scrum sprints are created directly in the project

The stakeholder confirmed that:

- The initial scope is one team.
- The team is represented by a Jira project.
- Scrum sprints are represented in a project.
- Multiple active boards are not confirmed.

### 6.2 Required Jira Fields

The stakeholder confirmed these fields:

- Issue key
- Summary/title
- Issue type
- Status
- Sprint
- Priority
- Assignee
- Labels
- Components

The following fields were not confirmed as required:

- Story points
- Original estimate
- Remaining estimate
- Time spent
- Created date
- Resolution date
- Custom blocked field
- Parent or Epic
- Team custom field

### 6.3 Status Mapping

Confirmed requirement:

- Map issue progress using Jira workflow status categories:
  - To Do
  - In Progress
  - Done

Status names must not be hard-coded.

### 6.4 Blocked Issues

Confirmed requirement:

- A Jira status named `Blocked` identifies blocked issues.

Additional blocked indicators are not confirmed. These may require future configuration.

### 6.5 Carryover

Confirmed requirement:

- Carryover must support two derivation rules:
  - An issue is carried over if it is present in both the previous sprint and the current sprint.
  - An issue is carried over if it was manually moved between sprints.

The carryover implementation must derive both cases from Jira sprint history where available.

### 6.6 Scope Change

Confirmed requirement:

- Detect issues added after sprint start.
- Detect issues removed after sprint start.
- Derive both from current sprint membership and sprint-start history.

### 6.7 Missing Sprint or Issue Data

Confirmed requirement:

- Metrics depending on unavailable Jira fields must be labeled unavailable.
- Missing fields must not be represented as a numerical zero.
- Issue count must remain visible for issues with missing estimates or estimates not available.

## 7. Data Refresh and Delivery

### 7.1 Refresh Frequency

Confirmed requirement:

- Refresh Jira data every 15–30 minutes.

The implementation may use a scheduled refresh within this range or a poll interval selected to meet the stated freshness requirement.

### 7.2 Delivery Method

Confirmed requirement:

- Embed the dashboard within a Jira page.

The stakeholder did not select a Jira Cloud, Server, or Data Center integration approach.

### 7.3 Access and Authentication

Confirmed requirement:

- Jira account authentication
- Existing Jira permissions
- Viewer-based Jira permission filtering
- Restricted access to named roles, users, or groups

## 8. Technical Approach and Integrations

### 8.1 Recommended Architecture

The stakeholder requested a recommendation for technical implementation.

Recommended approach:

1. Use a Jira-native app or Atlassian app because embedding in Jira was confirmed.
2. Use Jira Cloud/Forge if Jira Cloud is confirmed.
3. Use an approved Jira Server or Data Center app or approved embedding integration if Jira is hosted by the organization.
4. Use Jira's native authentication and permissions model.
5. Cache approved dashboard aggregates and issue metadata for a 15–30 minute refresh.
6. Enforce Jira permissions for every user and drill-down query.

### 8.2 Recommendation Justification

- **Jira-native app:** Best alignment with the confirmed embedded Jira delivery method.
- **Jira Cloud/Forge:** Recommended if Jira Cloud is confirmed because it provides a managed extension and deployment model.
- **Viewer-based permissions:** Required to prevent the dashboard from exposing issue data that Jira would normally restrict.
- **15–30 minute caching:** Avoids repeated Jira API calls while meeting the requested refresh range.
- **Jira status categories:** Reduces dashboard dependence on project-specific status names.
- **Business-day calculation:** Matches the confirmed Monday-Friday working-day requirement.

### 8.3 Jira Integration

The implementation must:

- Retrieve sprint data
- Retrieve issue fields
- Retrieve issue status and status-category data
- Retrieve sprint membership and sprint history
- Retrieve issue-history data where needed for scope changes and carryover
- Use Jira team's calendar data for holidays if accessible
- Handle Jira API, authentication, and permission errors explicitly

### 8.4 Hosting and Deployment

The stakeholder has no preferred technology or hosting platform.

A Jira-native app is the recommended direction until deployment details are known.

The final architecture depends on unresolved Jira hosting details.

## 9. Assumptions

The following items are based on explicit stakeholder choices or recommended defaults that are not yet approved:

| Area | Assumption or Recommended Default |
|---|---|
| Team scope | One team in the initial solution |
| Team grouping | Jira project |
| Delivery | Embedded inside Jira |
| Data freshness | Refresh every 15–30 minutes |
| Primary progress unit | Issue count |
| Primary issue types | Stories and Bugs |
| Status mapping | Jira workflow status categories |
| Blocked status | Jira status named `Blocked` |
| Carryover | Previous/current sprint membership or manual move |
| Scope change | Membership change after sprint start |
| Working time | Monday-Friday business days |
| Default sprint | Active sprint |
| Velocity window | Six completed sprints, as a recommendation |
| Authentication | Jira accounts |
| Permissions | Viewer-based Jira permissions |

## 10. Edge Cases and Error Handling

### 10.1 Missing Jira Fields

- Label estimate and other unavailable metrics explicitly.
- Do not substitute zero for missing data.
- Keep issue counts available even when estimate fields are missing.
- Show data-quality warnings on metrics affected by missing fields.

### 10.2 Missing Sprint Start or End Date

- Do not calculate elapsed-time health using invalid dates.
- Mark health as unavailable.
- Display the sprint date information as incomplete.
- Keep raw issue membership visible where possible.

### 10.3 Missing Sprint History

- Mark carryover and removed-scope metrics unavailable if they cannot be derived.
- Do not fabricate a previous sprint or scope baseline.
- Display an incomplete-history warning.

### 10.4 Blocked Issues

- Identify status `Blocked` as blocked.
- Include blocked issues in the blocked issue list.
- Use blocker status in sprint-health reporting only according to the finalized health rule.

### 10.5 Carryover Stories

- Identify issues in both previous and current sprint membership.
- Identify issues moved manually from an earlier sprint.
- If sprint history is incomplete, mark the carryover result unavailable.

### 10.6 Scope Changes

- Display issues added after sprint start.
- Display issues removed after sprint start.
- If sprint-start membership cannot be reconstructed, mark scope change unavailable.

### 10.7 Multiple Teams

- Initial scope is one team.
- Multiple teams are not supported until team grouping and Jira representation are confirmed.

### 10.8 Jira Service Failure

- Display a clear data refresh failure.
- Do not present stale data as current.
- Stale data may remain distinguishable as stale only if a clear last-refresh timestamp is displayed.

### 10.9 Permission Restrictions

- Apply the current viewer's Jira permissions to issue and aggregate queries.
- Do not expose issue keys, summaries, assignees, or counts derived from unauthorized issue data.
- Export only permitted records.

### 10.10 No Active Sprint

- The dashboard must explain that no active sprint is available.
- It must not silently substitute a completed or future sprint.
- Users must be able to select another available sprint.

### 10.11 Missing Estimate Data

- Missing original estimate or remaining time must not make the issue count zero.
- The affected estimate-based value must be labeled unavailable.
- The dashboard must show data-quality information where estimates are incomplete.

## 11. Export and Sharing Requirements

Confirmed exports:

- CSV
- Excel
- PDF

Not confirmed:

- Shareable URL
- Scheduled email reports
- Jira-native export location
- Which fields are included in each export
- Whether export format selection applies to every dashboard view

All exports must respect Jira permissions and dashboard access.

## 12. Acceptance Criteria

| ID | Acceptance criterion |
|---|---|
| AC-1 | Authorized Jira users can open the embedded sprint dashboard. |
| AC-2 | Unauthorized users cannot access dashboard content or restricted issue details. |
| AC-3 | The active sprint is selected by default when it exists. |
| AC-4 | Future, active, and completed sprints can be selected. |
| AC-5 | Sprint, issue type, priority, status, label/component, and date-range filters are available. |
| AC-6 | The dashboard refreshes data between every 15 and 30 minutes. |
| AC-7 | Jira workflow status categories, rather than status names, drive To Do, In Progress, and Done progress. |
| AC-8 | Issues in a Jira status named `Blocked` appear in the blocked issue list. |
| AC-9 | Burndown or burnup data reflects issue count. |
| AC-10 | The burndown or burnup view uses Monday-Friday as working days and Jira team-calendar holidays if available. |
| AC-11 | Issues added after sprint start are visible in the scope-change view. |
| AC-12 | Issues removed after sprint start are visible in the scope-change view. |
| AC-13 | Carryover issues are identified from Jira sprint history. |
| AC-14 | If carryover history is unavailable, the dashboard labels the data unavailable. |
| AC-15 | Missing estimates do not reduce issue counts or appear as zero estimate values. |
| AC-16 | CSV, Excel, and PDF exports are available and contain only permitted data. |
| AC-17 | Jira API or permission failures are presented clearly and do not expose stale data as current. |
| AC-18 | The dashboard does not store Jira credentials in source code or browser storage. |
| AC-19 | Issue detail drill-down is restricted by the viewer's Jira permissions. |

## 13. Open Questions and Risks

### 13.1 Open Questions

1. Is Jira Cloud, Jira Server, or Jira Data Center used?
2. What is the Jira base URL?
3. What is the Jira project key/name?
4. Are Scrum sprints created and managed in the Jira project, and if so how?
5. Does the team have active Jira Scrum boards that define sprint membership?
6. Which Jira roles or named users/groups may view and drill down into the dashboard?
7. Which specific Jira status names or custom fields may represent blocked work?
8. Should Tasks, subtasks, Epics, or custom issue types be included or excluded?
9. Should velocity count completed Stories and Bugs only?
10. How many completed sprints should define the velocity window?
11. What exact sprint-health rule should use the stakeholder's 20% value?
12. Should amber and red thresholds be 10%/25% as recommended, or another approved threshold?
13. Is Jira team-calendar data available and usable for holiday calculations?
14. Is holiday handling required in the initial implementation?
15. Is a Jira-native app or Forge app approved?
16. Is an internal or external hosting platform approved for an alternative implementation?
17. Which Jira fields must appear in issue drill-down and exports?
18. What fields should be included in each export format?
19. Is on-demand refresh mandatory beyond scheduled refresh?
20. Should shareable dashboard URLs be included in the initial release?
21. Is scheduled email or report delivery required later?
22. What Jira history retention is available for reconstructing carryover and scope changes?

### 13.2 Risks

| Risk | Impact | Mitigation direction |
|---|---|---|
| Jira deployment type is unresolved | Integration and embedding approach may change | Confirm Jira URL and deployment before architecture selection |
| Jira project and board configuration are unresolved | Sprint and issue membership cannot be validated | Confirm project key and board/filter setup |
| Jira history is incomplete | Carryover and scope calculations may be unreliable | Label incomplete metrics unavailable and identify data quality |
| Status names vary by workflow | Blocked and status-based views may differ by project | Use status categories and make blocked indicators configurable |
| Estimates are missing | Estimate-based metrics may not be meaningful | Preserve issue-count metrics and label estimate values unavailable |
| Team calendar is not accessible | Business-day burndown dates may be incorrect | Confirm Jira calendar access or holiday configuration |
| Jira API permissions vary | Aggregates may be expensive or inconsistent | Execute permission-aware queries and cache only permitted aggregate data |
| Jira API usage limits | Refresh may be delayed or fail | Batch requests and use dashboard caching |
| Health threshold is unsettled | Teams may disagree on sprint status | Obtain approval for exact amber/red rules |
| Embedded hosting constraints differ | Jira-native implementation may not apply to all deployment types | Confirm deployment and approved app hosting |
| Multiple-team expansion | A single-project model may require redesign | Confirm that initial scope remains one team |
