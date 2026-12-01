---
id: ELITEA-5090
title: "Verify Applications Discover cards, Request Access and Documentation, and no + Add or filter on Discover"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7571, EliteaAI/elitea_issues#7560]
---
# ELITEA-5090: Verify Applications Discover cards, Request Access and Documentation, and no + Add or filter on Discover

## Preconditions

- User is logged in to `{{base_url}}`
- The user has not received access to at least one application type

## Test Data

**Discover cards**

| Card | Use it to / Includes / Best for | Actions |
|------|---------------------------------|---------|
| Wikis | Shown | **Request Access**, **Documentation** (with an external-link icon) |
| Inventory | Shown | **Request Access**, **Documentation** (with an external-link icon) |
| Questionnaire | Shown | **Request Access**, **Documentation** (with an external-link icon) |

**Request Access states**

| State | Shown on the card |
|-------|-------------------|
| Not requested | **Request Access** link |
| Requested, waiting | **Pending approval** with a clock icon, instead of Request Access |
| Approved | The application type is available on the **New Application** page |

**Discover toolbar**

| Control | Discover tab |
|---------|--------------|
| "Search applications" field | Shown |
| Card / Table view switch | Not shown |
| Filter icon | Not shown |
| **+ Add** | Not shown |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Applications** from **Explore** and switch to **Discover** | The cards from the Test Data are shown, each with an icon, a title, and the "Use it to", "Includes" and "Best for" lines |
| 2 | Look at the toolbar | Only the "Search applications" field is shown; there is no view switch, no filter icon and no **+ Add** |
| 3 | Type part of a card title in the search field | Only matching cards are shown; text that matches nothing shows the existing no-results state |
| 4 | Clear the search and hover a card | The card is highlighted |
| 5 | Click **Documentation** on a card | The existing documentation page for that application opens in a new tab |
| 6 | Click **Request Access** on a card for a type the user has no access to | The access request is sent; **Request Access** is replaced by **Pending approval** with a clock icon on that card |
| 7 | Reload the page and open **Discover** again | The card still shows **Pending approval**; the other cards still show **Request Access** |
| 8 | While the request is pending, click **+ Add** on the project tab | The requested type is not available on the **New Application** page yet |
| 9 | After the access is approved, click **+ Add** on the project tab | The **New Application** page shows a tile for the approved application type |
| 10 | Switch back to the project tab | **+ Add**, the view switch and the filter icon are shown again |

## Expected Final State

Discover shows the application catalog with Request Access and Documentation only; creation stays on the project tab.

## Pass/Fail Criteria

**Pass:**
- All Discover cards are shown with their texts and both actions
- After Request Access, the card shows **Pending approval** with a clock icon, also after reload
- The type is available in + Add only after the access is approved
- Discover has no view switch, no filter icon and no **+ Add**

**Fail:**
- A card or one of its actions is missing, or an action opens the wrong destination
- Request Access does nothing, or the card doesn't show **Pending approval**
- The type is available before approval, or an approved type doesn't appear in + Add
- The view switch, filter icon or **+ Add** is shown on Discover
