---
id: ELITEA-5094
title: "Applications Discover shows the cards with Request Access and Documentation, and no + Add or filter"
priority: critical
type: regression
module: new-sidebar
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7571, EliteaAI/elitea_issues#7560]
---
# ELITEA-5094: Applications Discover shows the cards with Request Access and Documentation, and no + Add or filter

## Preconditions

- User is logged in to `{{base_url}}`
- The user has not requested access to at least one application type

## Test Data

| Field | Value |
|-------|-------|
| Discover cards | Wikis, Inventory, Questionnaire |
| Card actions | **Request Access**, **Documentation** |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Applications** from **Explore** and switch to **Discover** | The cards from the Test Data are shown, each with both actions |
| 2 | Look at the toolbar | Only the "Search applications" field is shown; no view switch, no filter icon and no **+ Add** |
| 3 | Type part of a card title in the search field | Only matching cards are shown |
| 4 | Click **Documentation** on a card | The existing documentation opens |
| 5 | Click **Request Access** on a card for a type the user has no access to | **Request Access** is replaced by **Pending approval** with a clock icon on that card |

## Expected Final State

Discover shows the catalog cards with their actions and no creation controls.

## Pass/Fail Criteria

**Pass:**
- All cards and both actions are shown; search filters the cards; no **+ Add**, view switch or filter on Discover
- After Request Access, the card shows **Pending approval**

**Fail:**
- A card or action is missing, or **+ Add**, the view switch or the filter icon is shown on Discover
- The card doesn't show **Pending approval** after Request Access

## Notes

**Source functional tests:** ELITEA-5090
**Regression rationale:** Discover is the entry point for requesting application access; extra or missing controls mislead users.
**Selected checkpoints:** Three cards with both actions; no + Add or filter on Discover; search; Documentation link; Pending approval after Request Access.
