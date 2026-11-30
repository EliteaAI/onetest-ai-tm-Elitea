---
id: ELITEA-5081
title: "Verify Toolkits & Indexes, MCPs and Credentials list the selected project's resources and show the empty state"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7569, EliteaAI/elitea_issues#7560]
---
# ELITEA-5081: Verify Toolkits & Indexes, MCPs and Credentials list the selected project's resources and show the empty state

## Preconditions

- User is logged in to `{{base_url}}`
- A shared team project; if other members have created toolkits, MCPs or credentials there, they are used in step 2
- The user's private project with its own resources
- A project with no toolkits, MCPs or credentials, to check the empty state

## Test Data

| Section | Tabs | Content |
|---------|------|---------|
| Toolkits & Indexes | None | All accessible toolkits and indexes of the selected project |
| MCPs | None | All accessible MCPs of the selected project |
| Credentials | None | All accessible credentials of the selected project |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select the team project and open **Toolkits & Indexes** from **Explore** | No Yours / Team / Discover tabs; the project's toolkits and indexes are listed |
| 2 | Check the authors on the cards (or the Authors column in Table view) | If other members have created toolkits in the project, they are listed together with the user's own; if there are none, only the user's own are listed and that is expected |
| 3 | Repeat steps 1–2 for **MCPs** and **Credentials** | The same result on both pages; for Credentials, only credentials the user can access are listed |
| 4 | Switch to the private project | Each page refreshes and lists only the private project's resources; nothing from the team project remains |
| 5 | Switch to the project with no resources and open each page | The empty state is shown; no error is shown; **+ Add** is still available |
| 6 | Switch back to the team project | The team project's resources are listed again on each page |

## Expected Final State

Each page lists the selected project's accessible resources, or the empty state when there are none.

## Pass/Fail Criteria

**Pass:**
- No tabs on any of the three pages
- Resources of other members are listed when they exist; the list refreshes on project switch
- An empty project shows the empty state on each page

**Fail:**
- Only the user's own resources are listed although other members' resources exist
- Content from the previous project stays after switching
- An empty project shows a blank page or an error instead of the empty state
