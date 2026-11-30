---
id: ELITEA-5059
title: "Verify opening and closing Explore without selecting a section does not change the page or sidebar"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7564, EliteaAI/elitea_issues#7560]
---
# ELITEA-5059: Verify opening and closing Explore without selecting a section does not change the page or sidebar

## Preconditions

- User is logged in to `{{base_url}}`
- A chat page is open and the sidebar is expanded

## Test Data

| # | Way to close the list without selecting |
|---|------------------------------------------|
| 1 | Move the pointer away from Explore and the list |
| 2 | Click outside the list |
| 3 | Press **Escape** |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Hover **Explore** | The section list opens; the sidebar stays expanded |
| 2 | Close the list with way 1 from the Test Data | The list closes; the page, the open chat and the sidebar state don't change |
| 3 | Repeat steps 1–2 with ways 2 and 3 | The same result each time; after **Escape**, focus returns to **Explore** |
| 4 | On a section page with the sidebar collapsed, repeat steps 1–3 from the rail | The list opens next to the rail and closes; the sidebar stays collapsed |
| 5 | Open the list and click **Explore** itself again | No navigation happens |

## Expected Final State

Only selecting a section navigates and collapses the sidebar.

## Pass/Fail Criteria

**Pass:**
- Opening and closing the list in any way leaves the page, the selected chat and the sidebar state unchanged

**Fail:**
- The sidebar collapses or expands, a page opens, or the selected chat changes without a section being selected
