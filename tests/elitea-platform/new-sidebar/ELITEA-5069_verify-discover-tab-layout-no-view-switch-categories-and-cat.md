---
id: ELITEA-5069
title: "Verify Discover tab layout: no view switch, catalog groups and catalog filters behind the filter icon"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7565, EliteaAI/elitea_issues#7560]
---
# ELITEA-5069: Verify Discover tab layout: no view switch, catalog groups and catalog filters behind the filter icon

## Preconditions

- User is logged in to `{{base_url}}`
- Published agents and skills exist in several categories, enough for at least one group to show **Show more**

## Test Data

| Area | Project tab (Team / Yours) | Discover tab |
|------|----------------------------|--------------|
| View switch (list / card icons) | Shown, Card selected by default | Not shown |
| Content | Project entities as cards or table | Published entities grouped by catalog group, each with a count, e.g. "Trending (N)" |
| Filters behind the filter icon | **FOLDERS** (with **+** to create a folder) and **TAGS** | **FEATURED** (Trending, My Liked, New) and **CATEGORIES** |
| Filter icon tooltip when the panel is open | Hide filters | Hide filters |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Agents** from **Explore** and switch to **Discover** | No Card/Table view switch is shown; the search field "Search agents" with the filter icon and **+ Add** are shown |
| 2 | Look at the page without clicking anything | Published agents are grouped under catalog group headers with a count; no filter panel is shown |
| 3 | Click **Show more** under a group | More agents of that group are shown |
| 4 | Click the filter icon | A right-side panel opens with **FEATURED** and **CATEGORIES**; no Folders or Tags are shown; the icon is shown as active and its tooltip reads "Hide filters" |
| 5 | Select a featured filter, then a category | The list shows only matching agents |
| 6 | Click the filter icon again | The panel hides; the selected filter stays applied |
| 7 | Type part of an agent name in the search field | The list filters to matching published agents |
| 8 | Switch to **Team** / **Yours** | The view switch is shown again; the filter panel shows **FOLDERS** and **TAGS** when opened, not catalog filters |
| 9 | Repeat steps 1–8 for **Skills** (search placeholder "Search skills") | The same layout and behaviour |

## Expected Final State

Discover keeps the catalog presentation, and the project tab keeps the project list controls.

## Pass/Fail Criteria

**Pass:**
- Discover has no view switch, shows catalog groups with counts and **Show more**, and its filters are hidden until the icon is clicked
- Catalog filters appear only on Discover; Folders and Tags appear only on the project tab

**Fail:**
- The view switch is shown on Discover, or filters are visible before clicking the icon
- Discover shows Folders/Tags, or the project tab shows catalog filters
