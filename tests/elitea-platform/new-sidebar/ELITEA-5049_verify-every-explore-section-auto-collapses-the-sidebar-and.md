---
id: ELITEA-5049
title: "Verify every Explore section auto-collapses the sidebar and Artifacts does not"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7564, EliteaAI/elitea_issues#7560]
---
# ELITEA-5049: Verify every Explore section auto-collapses the sidebar and Artifacts does not

## Preconditions

- User is logged in to `{{base_url}}`
- User can see all Explore sections in the selected project
- A chat page is open and the sidebar is expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Sections | Agents, Pipelines, Skills, Toolkits & Indexes, MCPs, Applications, Credentials |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Hover **Explore** and select the first section from the Test Data | The section page opens, the list closes and the sidebar collapses to the compact rail |
| 2 | Expand the sidebar with the expand button, then select the next section from **Explore** | The section page opens and the sidebar collapses again |
| 3 | Repeat step 2 for every section in the Test Data | Every section opens its own page and collapses the sidebar |
| 4 | With the sidebar collapsed, open **Explore** from the rail and select another section | The page opens and the sidebar stays collapsed |
| 5 | Expand the sidebar and click **Artifacts** | The Artifacts page opens and the sidebar stays expanded |
| 6 | Expand the sidebar on a section page and select the same section again from **Explore** | The same page stays open and the sidebar collapses |
| 7 | Look at the collapsed rail on each section page | The **Explore** icon is highlighted |

## Expected Final State

Selecting any Explore section collapses the sidebar; other navigation does not.

## Pass/Fail Criteria

**Pass:**
- Every Explore section opens the correct page and collapses the sidebar
- Artifacts doesn't collapse the sidebar

**Fail:**
- A section doesn't collapse the sidebar or opens the wrong page
- The sidebar collapses on Artifacts, or the sidebar expands again by itself
