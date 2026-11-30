---
id: ELITEA-5070
title: "Verify + Add is disabled for a Viewer on Agents, Skills and Pipelines pages"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7565, EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7792]
---
# ELITEA-5070: Verify + Add is disabled for a Viewer on Agents, Skills and Pipelines pages

## Preconditions

- User is logged in to `{{base_url}}`
- The user has the **Viewer** role in a shared team project
- The same user has an editing role in another project, to compare

## Test Data

| Section | Tab | + Add options to check |
|---------|-----|------------------------|
| Agents | Team, Discover | New, Import from file, Build with AI |
| Skills | Team, Discover | New, Import from file, Build with AI |
| Pipelines | No tabs | New, Import from file, Build with AI |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select the project where the user is a Viewer and open **Agents** from **Explore** | The **Team** tab lists the project's agents |
| 2 | Look at **+ Add** | **+ Add** is shown as disabled |
| 3 | Click **+ Add** and its dropdown arrow | Nothing opens: no dropdown, create page, import dialog or Build with AI window |
| 4 | Switch to **Discover** and repeat steps 2–3 | **+ Add** is disabled |
| 5 | Repeat steps 1–4 for **Skills** and steps 1–3 for **Pipelines** | **+ Add** is disabled on every page |
| 6 | Switch to the project where the user can edit and open the same pages | **+ Add** and all its options are available and open their existing flows |

## Expected Final State

The Viewer can browse section pages, and + Add is disabled for them.

## Pass/Fail Criteria

**Pass:**
- For a Viewer, **+ Add** is disabled on Agents, Skills and Pipelines, on both tabs
- For an editing role, **+ Add** works as usual

**Fail:**
- **+ Add** is enabled for a Viewer, or a Viewer can open a create form, import dialog or Build with AI window
- An editing role can't use **+ Add**

## Notes

Known open bug: EliteaAI/elitea_issues#7792 (Viewer can access Import / Create agent actions). This case is expected to fail until it is fixed.
