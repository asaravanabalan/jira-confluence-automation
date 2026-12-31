# Jira Sprint Dashboard Requirements

## Purpose

Build a standalone web dashboard that helps a project team understand sprint progress and work distribution.

## Confirmed requirements

- **Audience:** The project team; access should be limited to teammates who can access the Jira project.
- **Initial milestone:** A prototype using sample data, without a live Jira connection.
- **Later milestone:** Connect to live Jira data with read-only access.
- **Project scope:** One project/team. Use a placeholder project name until the actual name or Jira project key is provided.
- **Sprint selection:** Show the active sprint by default and provide a selector for other sprints, including past sprints.
- **Progress measures:** Show both story-point progress and issue-count progress.
- **Supporting insights:**
  - Burndown chart
  - Issue status breakdown
  - Blocked issues
  - Assignee workload
  - Sprint scope changes (work added or removed during the sprint)
  - Recent issue activity
- **Presentation:** Clean, light, Jira-inspired interface with clear status colors and responsive cards/charts.
- **Delivery:** Standalone web page.

## Acceptance criteria for the prototype

1. The dashboard presents sample sprint data for a single placeholder project.
2. The active sprint is selected by default, and users can select another available sprint.
3. Story-point and issue-count progress are both visible.
4. All six supporting insights listed above are represented.
5. The layout is usable at common desktop and mobile viewport sizes.
6. The prototype does not require Jira credentials or expose secrets.

## Later live-integration requirements

- Read sprint and issue data from Jira without modifying Jira.
- Respect the project team's access boundary.
- Identify the correct Jira site and project before wiring the integration.

## Open questions

- Is the team's Jira hosted by Atlassian (Cloud) or by the organization (Data Center/Server)?
- What project/team name and Jira project key should replace the placeholder?
- What deployment and sign-in mechanism should enforce project-team-only access for the standalone page?
