---
id: ELITEA-5086
title: "Toolkits & Indexes, MCPs and Credentials pages list the project's resources, with no tabs and an empty state"
priority: critical
type: regression
module: new-sidebar
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7569, EliteaAI/elitea_issues#7560]
---
# ELITEA-5086: Toolkits & Indexes, MCPs and Credentials pages list the project's resources, with no tabs and an empty state

## Preconditions

- User is logged in to `{{base_url}}`
- A shared team project with resources on each page
- A project with no toolkits, MCPs or credentials

## Test Data

| Page | Tabs | + Add |
|------|------|-------|
| Toolkits & Indexes | None | Direct button |
| MCPs | None | Direct button |
| Credentials | None | Direct button |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select the team project and open each page from **Explore** | No tabs; the project's resources are listed, including other members' resources if any exist |
| 2 | Switch to the project with no resources | Each page shows the empty state; no error is shown |
| 3 | Switch back to the team project | Each page lists the team project's resources again |

## Expected Final State

Each page shows the selected project's resources or the empty state.

## Pass/Fail Criteria

**Pass:**
- No tabs, the project's resources are listed, and an empty project shows the empty state

**Fail:**
- Tabs appear, resources of the previous project remain, or an empty project shows a blank page or an error

## Notes

**Source functional tests:** ELITEA-5081
**Regression rationale:** These pages replace the old toolkit, MCP and credential lists; wrong or stale content hides project resources.
**Selected checkpoints:** No tabs; project resources listed; empty state; refresh on project switch.
