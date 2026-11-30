---
id: ELITEA-5071
title: "Verify Agents, Skills and Pipelines page layout with the sidebar expanded and collapsed in both themes"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7565, EliteaAI/elitea_issues#7560]
---
# ELITEA-5071: Verify Agents, Skills and Pipelines page layout with the sidebar expanded and collapsed in both themes

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has enough agents, skills and pipelines to fill more than one row of cards

## Test Data

| Field | Value |
|-------|-------|
| Pages | Agents (project tab and Discover), Skills (project tab and Discover), Pipelines |
| Sidebar states | Collapsed (after opening a section), Expanded (after the expand button) |
| Themes | Dark, Light |
| Viewports | 1920 × 1080, 1366 × 768 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a page from the Test Data from **Explore** | The sidebar is collapsed; title, tabs (where applicable), toolbar and cards are fully visible |
| 2 | Check the toolbar | View switch, search with filter icon and **+ Add** are on one row at the top right; nothing overlaps or is cut off |
| 3 | Open the filter panel | The panel opens on the right; the cards reflow and stay readable |
| 4 | Expand the sidebar with the expand button | The page content shifts; toolbar, cards and filter panel still fit without overlap or horizontal page scroll |
| 5 | Switch to Table view (where available) | Columns (e.g. Name & Description, Authors, Created, Actions) are readable; long text is truncated |
| 6 | Collapse the sidebar again | The layout returns to the collapsed state without breaking |
| 7 | Repeat steps 1–6 for every page, theme and viewport in the Test Data | All combinations render correctly |

## Expected Final State

Section pages work with both sidebar states, in both themes and at both sizes.

## Pass/Fail Criteria

**Pass:**
- No overlap, clipping or horizontal page scroll in any combination
- Icons, tooltips and text are readable in dark and light themes

**Fail:**
- The toolbar, cards, table or filter panel overlap, are cut off or cause horizontal scroll
- Elements are unreadable in one of the themes
