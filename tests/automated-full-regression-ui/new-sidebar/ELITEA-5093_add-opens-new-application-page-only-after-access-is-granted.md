---
id: ELITEA-5093
title: "+ Add opens the New Application page with application types only after access is granted"
priority: critical
type: regression
module: new-sidebar
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7571, EliteaAI/elitea_issues#7560]
---
# ELITEA-5093: + Add opens the New Application page with application types only after access is granted

## Preconditions

- User is logged in to `{{base_url}}`
- User A has no access to any application type
- User B has received access to at least one application type

## Test Data

| User | Expected on the New Application page |
|------|--------------------------------------|
| A | **No applications found** / "Try adjusting your search terms" |
| B | A tile for each application type user B has access to |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As user A, open **Applications** and click **+ Add** | The **New Application** page opens with "Choose the application type" and **No applications found** |
| 2 | As user B, open **Applications** and click **+ Add** | The **New Application** page shows a tile for each granted application type |
| 3 | As user B, click an application type tile | The creation page of that exact application type opens; leave it without saving |

## Expected Final State

Only a user with granted access can start creating an application.

## Pass/Fail Criteria

**Pass:**
- Without access, "No applications found" is shown; with access, the granted types are shown as tiles and each opens its own creation page

**Fail:**
- A user without access can select a type, or a user with access sees no types

## Notes

**Source functional tests:** ELITEA-5089
**Regression rationale:** Application creation depends on granted access; a break either blocks permitted users or lets others create applications.
**Selected checkpoints:** No-access state; granted type tiles; a tile opens the creation page of that type.
