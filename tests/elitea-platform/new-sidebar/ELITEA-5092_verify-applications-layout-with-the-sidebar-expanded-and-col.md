---
id: ELITEA-5092
title: "Verify Applications page layout with the sidebar expanded and collapsed in both themes"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7571, EliteaAI/elitea_issues#7560]
---
# ELITEA-5092: Verify Applications page layout with the sidebar expanded and collapsed in both themes

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has enough applications to fill more than one row of cards

## Test Data

| Field | Value |
|-------|-------|
| Pages | Applications project tab, Applications Discover tab, New Application page |
| Sidebar states | Collapsed (after opening a section), Expanded (after the expand button) |
| Themes | Dark, Light |
| Viewports | 1920 × 1080, 1366 × 768 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a page from the Test Data | Title, tabs, toolbar and cards are fully visible |
| 2 | Check the toolbar on the project tab | View switch, search with filter icon and **+ Add** are on one row at the top right; nothing overlaps or is cut off |
| 3 | Open the filter panel | The TYPES panel opens on the right; the cards reflow and stay readable |
| 4 | Open **Discover** | The cards with their texts and both actions are fully visible; long texts wrap |
| 5 | Expand the sidebar with the expand button, then collapse it | All content still fits without overlap or horizontal page scroll |
| 6 | Repeat steps 1–5 for every page, theme and viewport in the Test Data | All combinations render correctly |

## Expected Final State

The Applications pages work with both sidebar states, in both themes and at both sizes.

## Pass/Fail Criteria

**Pass:**
- No overlap, clipping or horizontal page scroll in any combination
- Icons, texts and links are readable in dark and light themes

**Fail:**
- The toolbar, cards, filter panel or Discover cards overlap, are cut off or cause horizontal scroll
- Elements are unreadable in one of the themes
