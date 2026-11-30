---
id: ELITEA-5067
title: "Verify Team tab shows entities of all project members and Yours tab shows the private project's entities"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7565, EliteaAI/elitea_issues#7560]
---
# ELITEA-5067: Verify Team tab shows entities of all project members and Yours tab shows the private project's entities

## Preconditions

- User is logged in to `{{base_url}}`
- A shared team project where the current user and at least one other member have each created agents and skills
- The user's private project has its own agents and skills
- A project with no agents, skills or pipelines, to check the empty state

## Test Data

| Project type | Section | Project tab | Tab content |
|--------------|---------|-------------|-------------|
| Private | Agents, Skills | **Yours** | Entities of the private project |
| Shared team | Agents, Skills | **Team** | All accessible entities of the team project, created by any member |
| Any | Pipelines | No tabs | All accessible pipelines of the selected project |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select the team project and open **Agents** from **Explore** | The tabs are **Team** / **Discover**, with **Team** selected; there is no **Yours** tab |
| 2 | Look at the authors on the cards in the **Team** tab | If the project has several agents, agents created by other members are listed together with the user's own agents |
| 3 | Switch to Table view and check the **Authors** column | Several different authors are listed; the same agents as in Card view are shown |
| 4 | Repeat steps 1–3 for **Skills** | The same result: skills of all members are listed under **Team** |
| 5 | Open **Pipelines** in the team project | No tabs are shown; pipelines of all members are listed |
| 6 | Switch to the private project and open **Agents** | The tabs are **Yours** / **Discover**, with **Yours** selected; there is no **Team** tab; only the private project's agents are listed |
| 7 | Repeat step 6 for **Skills** and **Pipelines** | Skills show **Yours** / **Discover**; Pipelines show no tabs; only the private project's content is listed |
| 8 | Open **Agents**, **Skills** and **Pipelines** in a project that has no entities of that type | The **Team** / **Yours** tab (or the Pipelines page) shows the empty state; no error is shown |
| 9 | Switch back to the team project | The tab label changes back to **Team** and the team project's entities are listed again |

## Expected Final State

Each project tab lists the selected project's accessible entities, not only the current user's.

## Pass/Fail Criteria

**Pass:**
- **Team** appears only in a shared team project and lists entities of all members
- **Yours** appears only in a private project and lists the private project's entities
- Pipelines never show tabs
- A project with no entities of a type shows the empty state

**Fail:**
- The **Team** tab lists only the current user's entities
- **Yours** is shown in a team project, **Team** in a private project, or tabs are shown on Pipelines
- Content from the other project remains after switching
- An empty project shows a blank page or an error instead of the empty state
