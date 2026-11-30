---
id: ELITEA-5079
title: "Team and Yours tabs list the selected project's entities and Pipelines has no tabs"
priority: critical
type: regression
module: new-sidebar
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7565, EliteaAI/elitea_issues#7560]
---
# ELITEA-5079: Team and Yours tabs list the selected project's entities and Pipelines has no tabs

## Preconditions

- User is logged in to `{{base_url}}`
- A shared team project with several agents, created by the current user and by another member
- The user's private project with its own agents
- A project with no agents, to check the empty state

## Test Data

| Project type | Agents tabs | Pipelines tabs |
|---|---|---|
| Shared team | **Team** / Discover | None |
| Private | **Yours** / Discover | None |

## Steps

| # | Action | Expected Result |
|---|---|---|
| 1 | Select the team project and open **Agents** from **Explore** | **Team** / **Discover** tabs, **Team** selected; if the project has several agents, agents of several authors are listed |
| 2 | Open **Agents** in the project with no agents | The **Team** or **Yours** tab shows the empty state; no error is shown |
| 3 | Open **Pipelines** | No tabs are shown |
| 4 | Switch to the private project and open **Agents** | **Yours** / **Discover** tabs, **Yours** selected; only the private project's agents are listed |
| 5 | Switch back to the team project | The tab label is **Team** again and the team project's agents are listed |

## Expected Final State

Each project shows only its own entities under the tab that matches its type, or the empty state when it has none.

## Pass/Fail Criteria

**Pass:**
- Tab labels follow the project type, **Team** lists all members' entities, an empty project shows the empty state, and Pipelines has no tabs

**Fail:**
- Wrong tab label, only the user's own entities under **Team**, no empty state for an empty project, tabs on Pipelines, or content from the previous project stays after switching

## Notes

**Source functional tests:** ELITEA-5073
**Regression rationale:** The project tab replaces the old "my entities" list; showing only the user's entities hides team work.
**Selected checkpoints:** Team vs Yours by project type; Team lists all authors; empty state; no tabs on Pipelines; no stale content after project switch.
