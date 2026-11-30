---
id: ELITEA-5088
title: "Verify Applications lists the selected project's applications, shows only existing types and the empty state"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7571, EliteaAI/elitea_issues#7560]
---
# ELITEA-5088: Verify Applications lists the selected project's applications, shows only existing types and the empty state

## Preconditions

- User is logged in to `{{base_url}}`
- A shared team project with applications of at least two types; if other members have created applications there, they are used in step 2
- The user's private project with applications of a different set of types
- A project with no applications, to check the empty state

## Test Data

| Project type | Project tab | TYPES in the filter panel |
|--------------|-------------|---------------------------|
| Shared team | **Team** | Only the application types that exist in the team project |
| Private | **Yours** | Only the application types that exist in the private project |
| No applications | **Team** or **Yours** | No types |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select the team project and open **Applications** from **Explore** | **Team** / **Discover** tabs, **Team** selected; the project's applications are listed |
| 2 | Check the authors on the cards (or the Authors column in Table view) | If other members have created applications in the project, they are listed together with the user's own; if there are none, only the user's own are listed and that is expected |
| 3 | Click the filter icon and check **TYPES** | Only the types of the listed applications are shown; there is no **FOLDERS** section |
| 4 | Select a type, then type part of an application name in the search field | Only applications of that type that match the search are listed |
| 5 | Clear the filter and the search | The full list is shown again |
| 6 | Switch to the private project | The tab label changes to **Yours**; the list and **TYPES** refresh to the private project's applications and types |
| 7 | Switch to the project with no applications | The empty state is shown; the filter panel shows no types; no error is shown |
| 8 | Switch back to the team project | The team project's applications and types are shown again |

## Expected Final State

The page and its TYPES filter always reflect the selected project.

## Pass/Fail Criteria

**Pass:**
- The project tab lists the project's applications, including other members' when they exist
- TYPES lists only the types that exist in the selected project, with no folders
- Type filter and search combine correctly; an empty project shows the empty state

**Fail:**
- Only the user's own applications are listed although other members' applications exist
- TYPES lists a type that doesn't exist in the project, or shows a FOLDERS section
- Content or types from the previous project remain after switching, or an empty project shows a blank page or an error
