---
id: ELITEA-5089
title: "Verify + Add opens the New Application page with application types only after access is granted"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7571, EliteaAI/elitea_issues#7560]
---
# ELITEA-5089: Verify + Add opens the New Application page with application types only after access is granted

## Preconditions

- User is logged in to `{{base_url}}`
- User A has not requested or has not yet received access to any application type
- User B has received access to at least one application type after requesting it

## Test Data

| User | **+ Add** result |
|------|------------------|
| A, no access to application types | **New Application** page with "Choose the application type", the search field, and **No applications found** / "Try adjusting your search terms" |
| B, access granted | **New Application** page with "Choose the application type", the search field, and a group (e.g. **OTHER**) with a tile for each application type the user has access to (e.g. Inventory, Wikis) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As user A, open **Applications** from **Explore** | The project tab is selected; **+ Add** is shown at the top right with the tooltip "Add application" |
| 2 | Click **+ Add** | The **New Application** page opens with a back arrow, "Choose the application type" and the "Search applications" field |
| 3 | Look at the page content | **No applications found** and "Try adjusting your search terms" are shown; no application type can be selected |
| 4 | Click the back arrow | The Applications page opens again |
| 5 | Log in as user B and click **+ Add** on **Applications** | The **New Application** page opens and shows a tile, with an icon and a name, for each application type user B has access to |
| 6 | Type part of an application type name in the search field | Only the matching type tiles are shown; text that matches nothing shows **No applications found** |
| 7 | Clear the search and click one application type tile | The creation page of that exact application type opens in the selected project; leave it without saving |
| 8 | Go back and click a different application type tile | The creation page of that other type opens, not the previous one |
| 9 | Open **Discover** as either user | **+ Add** is not shown on the Discover tab |

## Expected Final State

Only a user who received access can start creating an application; nothing was created.

## Pass/Fail Criteria

**Pass:**
- Without access, the New Application page shows "No applications found" and no type can be selected
- With access, the New Application page shows a tile for each allowed type, search filters them, and clicking a tile opens the creation page of that exact type
- **+ Add** is shown only on the project tab

**Fail:**
- A user without access can select an application type or start creating
- A user with access sees no types, or a tile opens the creation page of another type
- **+ Add** is shown on Discover
