---
id: ELITEA-5068
title: "Verify + Add from the Discover tab creates the entity in the selected project"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7565, EliteaAI/elitea_issues#7560]
---
# ELITEA-5068: Verify + Add from the Discover tab creates the entity in the selected project

## Preconditions

- User is logged in to `{{base_url}}` with a role that can create entities
- The user has a private project and a shared team project
- A valid import file for an agent and for a skill is available

## Test Data

| Section | + Add options on Discover | Project tab after creating |
|---------|---------------------------|----------------------------|
| Agents | New Agent, Import from file, Build with AI | **Team** (team project) / **Yours** (private project) |
| Skills | New Skill, Import from file, Build with AI | **Team** (team project) / **Yours** (private project) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select the team project, open **Agents** and switch to **Discover** | Published agents are shown; **+ Add** with a dropdown arrow is shown at the top right |
| 2 | Click **+ Add** | The options from the Test Data are shown |
| 3 | Select the "New" option, fill in the required fields and save | The agent is created and exists in the **Team** tab of the team project |
| 4 | Go back to **Discover** | The new agent is not listed, because Discover shows only published agents |
| 5 | Click **+ Add**, select **Import from file** and import the agent file | The import dialog shows the team project as the target; the imported agent exists in the **Team** tab and not in Discover |
| 6 | Click **+ Add** and select **Build with AI** | The existing Build with AI window opens; close it without creating anything |
| 7 | Switch to the private project, open **Agents** → **Discover** and create an agent with **+ Add** | The agent exists in the **Yours** tab of the private project and not in Discover |
| 8 | Repeat steps 1–7 for **Skills** | The same result for skills |

## Expected Final State

Entities created from Discover exist in the selected project's Team / Yours tab; Discover shows only published entities.

## Pass/Fail Criteria

**Pass:**
- Every **+ Add** option on Discover opens its existing flow
- Created and imported entities exist in the selected project's **Team** / **Yours** tab and not in Discover

**Fail:**
- **+ Add** is missing on Discover, or an option opens the wrong flow
- The entity is not in the Team / Yours tab, or it appears in Discover without being published
