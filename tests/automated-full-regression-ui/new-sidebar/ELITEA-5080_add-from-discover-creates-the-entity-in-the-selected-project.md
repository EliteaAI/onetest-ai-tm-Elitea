---
id: ELITEA-5080
title: "+ Add from Discover creates the entity in the selected project"
priority: critical
type: regression
module: new-sidebar
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7565, EliteaAI/elitea_issues#7560]
---
# ELITEA-5080: + Add from Discover creates the entity in the selected project

## Preconditions

- User is logged in to `{{base_url}}` with a role that can create entities
- A shared team project is selected

## Test Data

| Section | Tab | Action |
|---|---|---|
| Agents | Discover | + Add → New, then fill in the required fields and save |

## Steps

| # | Action | Expected Result |
|---|---|---|
| 1 | Open **Agents** and switch to **Discover** | Published agents are shown; **+ Add** is shown at the top right |
| 2 | Click **+ Add** and create a new agent with the required fields | The agent is created and exists in the **Team** / **Yours** tab of the selected project, not in the **Discover** view |
| 3 | Open the **Team** / **Yours** tab | The new agent is listed there |
| 4 | Switch back to **Discover** | The new agent is not listed, because Discover shows only published agents |

## Expected Final State

The new, unpublished agent exists only in the selected project's Team / Yours tab.

## Pass/Fail Criteria

**Pass:**
- **+ Add** works on Discover, and the entity is listed in the selected project's Team / Yours tab and not in Discover

**Fail:**
- **+ Add** is missing on Discover, the entity is not in the Team / Yours tab, or it appears in Discover without being published

## Notes

**Source functional tests:** ELITEA-5074
**Regression rationale:** Discover lists only published entities; creating from it must still put the new entity in the selected project.
**Selected checkpoints:** + Add available on Discover; entity in the Team / Yours tab; entity not shown in Discover.
