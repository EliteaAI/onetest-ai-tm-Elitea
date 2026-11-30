---
id: ELITEA-5085
title: "Verify Toolkits & Indexes, MCPs and Credentials layout with the sidebar expanded and collapsed in both themes"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7569, EliteaAI/elitea_issues#7560]
---
# ELITEA-5085: Verify Toolkits & Indexes, MCPs and Credentials layout with the sidebar expanded and collapsed in both themes

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has enough resources on each page to fill more than one row of cards

## Test Data

| Field | Value |
|-------|-------|
| Pages | Toolkits & Indexes, MCPs, Credentials |
| Sidebar states | Collapsed (after opening a section), Expanded (after the expand button) |
| Themes | Dark, Light |
| Viewports | 1920 × 1080, 1366 × 768 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a page from the Test Data from **Explore** | The sidebar is collapsed; title, toolbar and cards are fully visible |
| 2 | Check the toolbar | View switch, search with filter icon and **+ Add** are on one row at the top right; nothing overlaps or is cut off |
| 3 | Open the filter panel | The panel opens on the right; the cards reflow and stay readable; long type lists wrap |
| 4 | Expand the sidebar with the expand button | Toolbar, cards and filter panel still fit without overlap or horizontal page scroll |
| 5 | Switch to Table view | Columns are readable; long names are truncated |
| 6 | Collapse the sidebar again | The layout returns to the collapsed state without breaking |
| 7 | Repeat steps 1–6 for every page, theme and viewport in the Test Data | All combinations render correctly |

## Expected Final State

The three pages work with both sidebar states, in both themes and at both sizes.

## Pass/Fail Criteria

**Pass:**
- No overlap, clipping or horizontal page scroll in any combination
- Icons, labels and tooltips are readable in dark and light themes

**Fail:**
- The toolbar, cards, table or filter panel overlap, are cut off or cause horizontal scroll
- Elements are unreadable in one of the themes
