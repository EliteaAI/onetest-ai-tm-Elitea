---
id: ELITEA-5082
title: "Verify a Viewer can add only credentials on Toolkits & Indexes, MCPs and Credentials pages"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7569, EliteaAI/elitea_issues#7560]
---
# ELITEA-5082: Verify a Viewer can add only credentials on Toolkits & Indexes, MCPs and Credentials pages

## Preconditions

- User is logged in to `{{base_url}}`
- The user has the **Viewer** role in a shared team project
- The same user has an editing role in another project, to compare

## Test Data

| Page | + Add for a Viewer | Result |
|------|--------------------|--------|
| Toolkits & Indexes | Disabled | Nothing opens |
| MCPs | Disabled | Nothing opens |
| Credentials | Enabled | The existing credential creation flow opens; the Viewer can create a credential |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Select the project where the user is a Viewer and open **Toolkits & Indexes** from **Explore** | The project's toolkits and indexes are listed |
| 2 | Look at **+ Add** and click it | **+ Add** is disabled; no creation flow opens |
| 3 | Open **MCPs** and repeat step 2 | **+ Add** is disabled; no creation flow opens |
| 4 | Open **Credentials**, look at **+ Add** and click it | **+ Add** is enabled; the existing credential creation flow opens |
| 5 | Fill in the required fields and save | The credential is created and listed on the Credentials page; no "Insufficient permissions" error is shown |
| 6 | Switch to the project where the user can edit and open the three pages | **+ Add** is enabled on all three pages and opens the existing creation flow |

## Expected Final State

A Viewer can create credentials but can't create toolkits or MCPs.

## Pass/Fail Criteria

**Pass:**
- For a Viewer, **+ Add** is disabled on Toolkits & Indexes and MCPs and enabled on Credentials
- A Viewer can create a credential
- For an editing role, **+ Add** works on all three pages

**Fail:**
- A Viewer can open a toolkit or MCP creation flow
- A Viewer can't create a credential, or gets an error after saving it
- An editing role can't use **+ Add**
