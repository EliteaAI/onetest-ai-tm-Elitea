---
id: ELITEA-5087
title: "Viewer can add only credentials on Toolkits & Indexes, MCPs and Credentials pages"
priority: critical
type: regression
module: new-sidebar
status: draft
execution_type: manual
tags: [automated:UI:regression, r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7569, EliteaAI/elitea_issues#7560]
---
# ELITEA-5087: Viewer can add only credentials on Toolkits & Indexes, MCPs and Credentials pages

## Preconditions

- User is logged in to `{{base_url}}`
- The user has the **Viewer** role in a shared team project

## Test Data

| Page | + Add for a Viewer |
|------|--------------------|
| Toolkits & Indexes | Disabled |
| MCPs | Disabled |
| Credentials | Enabled |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Toolkits & Indexes** from **Explore** | **+ Add** is disabled |
| 2 | Open **MCPs** | **+ Add** is disabled |
| 3 | Open **Credentials**, click **+ Add**, fill in the required fields and save | The credential is created and listed |

## Expected Final State

The Viewer has created a credential; no toolkit or MCP creation flow was available.

## Pass/Fail Criteria

**Pass:**
- **+ Add** is disabled on Toolkits & Indexes and MCPs and works on Credentials for a Viewer

**Fail:**
- A Viewer can open a toolkit or MCP creation flow, or can't create a credential

## Notes

**Source functional tests:** ELITEA-5082
**Regression rationale:** Role checks on + Add protect project resources; Viewers must still be able to add their own credentials.
**Selected checkpoints:** + Add disabled on Toolkits and MCPs; credential creation works for a Viewer.
