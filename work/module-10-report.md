# Module 10 Completion Report

## Instruction Files

```text
    Directory: C:\Workspace\hello-genai\instructions


Mode                 LastWriteTime         Length Name                                                                 
----                 -------------         ------ ----                                                                 
-a----        31-12-2026     23:33           1086 create-status-report.agent.md                                        
-a----        31-12-2026     23:34           3174 fill-status-report-template.agent.md                                 
-a----        31-12-2026     23:33           8870 jira-confluence-data-retrieval.agent.md                              
-a----        31-12-2026     23:33           2521 main.agent.md                                                        
-a----        31-12-2026     23:33           7089 sprint-health-analysis.agent.md                                      
-a----        31-12-2026     23:33           1273 validate-reporting-data.agent.md                                     
-a----        31-12-2026     23:33           3852 weekly-status-report.agent.md
```

## main.agent.md Contents

````markdown
# Instructions Catalog

- [`./creating-instructions/SKILL.md`](./creating-instructions/SKILL.md) — Author instruction and skill files, catalogs, IDE entry points, and reusable workflows.
  + Keywords: create instruction, update instruction, authoring rules, instruction catalog, Copilot instructions, Cursor rules, Claude commands, skill
- [`./validate-reporting-data.agent.md`](./validate-reporting-data.agent.md) — Apply shared source-integrity, provenance, missing-data, conflict, supplemental-input, and privacy rules to reporting workflows.
  + Keywords: reporting integrity, source validation, provenance, unavailable data, conflicting facts, supplemental input, report privacy
- [`./create-status-report.agent.md`](./create-status-report.agent.md) — Produce a concise weekly team update using only Accomplishments, Blockers, and Next Week sections.
  + Keywords: short status update, three-section report, accomplishments, blockers, next week
- [`./fill-status-report-template.agent.md`](./fill-status-report-template.agent.md) — Complete the weekly status-report template with verified project updates, delivery status, risks, and decisions needed.
  + Keywords: fill report template, weekly template, manual status report, report preparation, template instructions
- [`./weekly-status-report.agent.md`](./weekly-status-report.agent.md) — Generate a source-grounded weekly project status report with sprint metrics, health rationale, provenance, and explicit data limitations.
  + Keywords: weekly status report generation, project status report, report generation, Jira, Confluence, sprint metrics, project health, reporting period, source provenance
- [`./jira-confluence-data-retrieval.agent.md`](./jira-confluence-data-retrieval.agent.md) — Retrieve and normalize Jira and Confluence data for status reporting with read-only access, provenance, pagination, deduplication, and conflict reporting.
  + Keywords: Jira, Confluence, Atlassian, project retrieval, issue retrieval, changelog, sprint, Confluence pages, data normalization, source provenance, reporting period
- [`./sprint-health-analysis.agent.md`](./sprint-health-analysis.agent.md) — Calculate sprint metrics, period comparisons, scope changes, and deterministic Green, Amber, or Red project health with manual override handling.
  + Keywords: sprint metrics, story points, completion percentage, scope changes, project health, Green, Amber, Red, health rules, blockers, milestone risk, previous period, manual override
````

## Sample Instruction

- File: create-status-report.agent.md
- Contents:

```markdown
- Generate a weekly status report in Markdown format.
- Apply the shared rules in [validate-reporting-data.agent.md](validate-reporting-data.agent.md).

## Required Structure

- Use these exact section headings, in this order:
  - `# Accomplishments`
  - `# Blockers`
  - `# Next Week`
- Put bullet points only beneath each heading.
- Do not add an introduction, summary, title, conclusion, or other section.

## Style

- Use a professional, direct, and factual tone.
- Remove fluff words, filler, hype, repetition, and vague qualifiers.
- Prefer concise, specific statements that state outcomes, impact, ownership, dates, or metrics when known.
- Keep each bullet to one clear idea.
- Use no more than 20 lines in the complete report, including section headings.
- If content would exceed the limit, prioritize accomplishments, blockers, and next-week actions most relevant to stakeholders.

## Output Rules

- Output Markdown only.
- Begin the report with `# Accomplishments`.
- Use `-` for every content bullet.
- Do not add commentary outside the report.
```