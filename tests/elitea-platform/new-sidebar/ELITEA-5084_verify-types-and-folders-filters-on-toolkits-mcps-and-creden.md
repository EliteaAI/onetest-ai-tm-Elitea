---
id: ELITEA-5084
title: "Verify Types and Folders filters on Toolkits & Indexes, MCPs and Credentials follow the project's content"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7569, EliteaAI/elitea_issues#7560]
---
# ELITEA-5084: Verify Types and Folders filters on Toolkits & Indexes, MCPs and Credentials follow the project's content

## Preconditions

- User is logged in to `{{base_url}}`
- A project with toolkits and credentials of several types, some of them in a folder, and MCPs of both types
- A project with no toolkits, MCPs, credentials or folders

## Test Data

| Page | TYPES in the filter panel | FOLDERS in the filter panel |
|------|---------------------------|-----------------------------|
| Toolkits & Indexes | Only the toolkit types that exist in the project; none if the project has no toolkits | Folders with a count, or "No folders created yet"; **+** to create a folder |
| MCPs | **Local** and **Remote** | Folders with a count, or "No folders created yet"; **+** to create a folder |
| Credentials | Only the credential types that exist in the project; none if the project has no credentials | Folders with a count, or "No folders created yet"; **+** to create a folder |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Toolkits & Indexes** and click the filter icon | A right-side panel opens with **FOLDERS** and **TYPES**; the icon is shown as active |
| 2 | Check **TYPES** | Only the toolkit types that exist in the project are listed |
| 3 | Select a type | Only toolkits of that type are listed |
| 4 | Select a folder as well | Only toolkits of that type in that folder are listed |
| 5 | Type a search term | The result is narrowed by the search, the type and the folder together |
| 6 | Clear the filters and the search | The full list is shown again |
| 7 | Click **+** next to **FOLDERS**, create a folder and close the panel | The new folder is listed with a count of 0 the next time the panel is opened |
| 8 | Open **MCPs** and click the filter icon | **TYPES** shows **Local** and **Remote** |
| 9 | Select **Remote**, then **Local** | Only MCPs of the selected type are listed |
| 10 | Repeat steps 4–7 on **MCPs** | The same combined filtering and folder creation |
| 11 | Open **Credentials** and click the filter icon | **FOLDERS** and **TYPES** are shown; **TYPES** lists only the credential types that exist in the project |
| 12 | Repeat steps 3–7 on **Credentials** | The same type, folder and search filtering and folder creation |
| 13 | Open all three pages in the project with no resources or folders and open the filter panel | **FOLDERS** shows "No folders created yet" on each page; Toolkits & Indexes and Credentials show no types; MCPs still shows Local and Remote |

## Expected Final State

The filter panels list only what exists in the project, and combined filters narrow the list correctly.

## Pass/Fail Criteria

**Pass:**
- Toolkit and credential types reflect the project's resources; MCP types are Local and Remote
- Type, folder and search filters combine correctly on all three pages
- A folder can be created from the panel; an empty project shows "No folders created yet"

**Fail:**
- Types that don't exist in the project are listed, or no types are shown when resources exist
- Combined filters return wrong results
- Folder creation from the panel fails, or the empty folder state is missing
