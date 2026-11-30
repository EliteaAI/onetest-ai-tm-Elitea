---
id: ELITEA-5020
title: "Verify Applications page: tabs, hidden Types filter, no folders, Discover cards and + Add only on the project tab"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7571]
---
# ELITEA-5020: Verify Applications page: tabs, hidden Types filter, no folders, Discover cards and + Add only on the project tab

## Preconditions

- User is logged in to `{{base_url}}`
- A private project and a team project, each with applications of at least two types

## Test Data

| Field | Value |
|-------|-------|
| Private project tabs | Yours / Discover |
| Team project tabs | Team / Discover |
| Types filter | Only the application types that exist in the selected project (e.g. Application, Deepwiki, Inventory) |
| Discover cards | Wikis, Inventory, Questionnaire |
| Discover card actions | **Request Access**, **Documentation** |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Applications** from Explore in the private project, then in the team project | Tabs as in the Test Data; the project tab is selected by default |
| 2 | On the project tab, look at the page without clicking anything | Card view by default with a Table option; search **Search applications**; **+ Add** is shown; the **TYPES** filter is not visible |
| 3 | Click the filter icon | A panel opens on the right with **TYPES** only; it lists only the application types that exist in the project; no Folders |
| 4 | Select one type, then click the filter icon again | The list shows only that type; the panel hides and the filter stays applied |
| 5 | Look for folder controls on every tab | No folders, folder creation or folder actions anywhere |
| 6 | Open **Discover** | The **Wikis**, **Inventory** and **Questionnaire** cards are shown, each with **Request Access** and **Documentation**; no view switch, no filter icon and no **+ Add** |
| 7 | Search in Discover, then click **Documentation** on a card | Search filters the cards; Documentation opens its existing destination |
| 8 | Go back to the project tab and click **+ Add** | A direct button with no dropdown; the existing **New Application** page opens in the selected project |

## Expected Final State

All pages are closed without creating anything.

## Pass/Fail Criteria

**Pass:**
- Tabs follow the project type; TYPES is hidden until the filter icon is clicked and lists only the types in the project
- No folder controls anywhere; Discover shows the three cards with Request Access and Documentation
- **+ Add** is shown only on the project tab and opens the New Application page directly

**Fail:**
- TYPES is visible on page load, doesn't toggle, or lists types that don't exist in the project
- Folder controls appear, or Discover shows the view switch, the filter icon or **+ Add**
- A Discover card is missing, or its actions differ from Request Access and Documentation
- **+ Add** shows a dropdown, Import or Build with AI
