---
id: ELITEA-5056
title: "Canceled navigation from Explore keeps the page and the sidebar state"
priority: critical
type: regression
module: new-sidebar
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7564, EliteaAI/elitea_issues#7560]
---
# ELITEA-5056: Canceled navigation from Explore keeps the page and the sidebar state

## Preconditions

- User is logged in to `{{base_url}}`
- The sidebar is expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Blocking condition | Unsaved changes on any entity edit page |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Make a change on an entity edit page without saving | The page shows unsaved changes |
| 2 | Open **Explore** and select any section | The leave-confirmation dialog appears |
| 3 | Cancel the dialog | The page and its unsaved changes are kept; the sidebar stays expanded |
| 4 | Select the section again and confirm leaving | The section page opens and the sidebar collapses |

## Expected Final State

The section page is open and the sidebar is collapsed.

## Pass/Fail Criteria

**Pass:**
- Cancel keeps the page, work and sidebar state; confirm opens the section and collapses the sidebar

**Fail:**
- The sidebar collapses after cancel, or unsaved work is lost

## Notes

**Source functional tests:** ELITEA-5050
**Regression rationale:** Collapsing before the navigation guard resolves would leave the user on the old page with a wrong sidebar, or lose unsaved work.
**Selected checkpoints:** Guard dialog from Explore; cancel keeps page and sidebar; confirm collapses.
