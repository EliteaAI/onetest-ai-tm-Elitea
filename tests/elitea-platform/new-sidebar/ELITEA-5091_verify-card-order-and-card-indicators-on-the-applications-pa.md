---
id: ELITEA-5091
title: "Verify card order and card indicators on the Applications page"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7571, EliteaAI/elitea_issues#7560]
---
# ELITEA-5091: Verify card order and card indicators on the Applications page

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has applications of different types created at different times; where possible, some are pinned
- Card view is selected on the project tab

## Test Data

**Card order**

| Position | Applications | Order inside the group |
|----------|--------------|------------------------|
| Top | Pinned applications | By creation date, newest first |
| Below | Unpinned applications | By creation date, newest first |

**Card indicators**

| Indicator | Place on the card | Shown when |
|-----------|-------------------|------------|
| Author avatar | Bottom left | Always |
| Type label (e.g. Deepwiki, Inventory) | Bottom row, after the avatar | Always |
| Pin icon (filled) | Bottom right | Only if the application is pinned |
| Pin icon (outline) | Bottom right on hover | Unpinned application |
| Folder icon | — | Never (Applications has no folders) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Applications** from **Explore** | Pinned applications are shown first, then unpinned ones; inside each group the newest is first |
| 2 | Look at the cards | Each card shows the author avatar and the application type label |
| 3 | Find a pinned application, if any | The filled pin icon is shown only on pinned applications |
| 4 | Hover an unpinned application's card | The outline pin icon appears at the bottom right; no move-to-folder icon is shown |
| 5 | Pin it, then unpin it | It moves to the pinned group at the top, then back to its creation-date position |
| 6 | Switch to Table view | The same applications are shown in the same order, with their authors and types |

## Expected Final State

Cards are ordered by pinned state and creation date and show only the indicators that apply.

## Pass/Fail Criteria

**Pass:**
- Pinned applications are at the top; within each group the newest is first
- Every card shows its author and type; the pin icon appears only on pinned applications
- No folder or move-to-folder icon appears

**Fail:**
- The order ignores pinned state or creation date
- A card has no type label, or a wrong one
- A folder or move-to-folder icon is shown, or the pin icon is shown on an unpinned application
