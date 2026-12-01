---
id: ELITEA-5158
title: "Version Compare — Dialog state resets between openings and between public and two-version modes"
priority: medium
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7178, feature:7179, "feat: agent-studio", feat:import-forking, "feat: agent-publishing"]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7179", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5158: Version Compare — Dialog state resets between openings and between public and two-version modes

**Module:** agents · **Priority:** medium · **Type:** functional

**Objective:** Verify that no selection, step or sub-agent data is carried over between dialog openings, or between **Compare to public version** and **Compare versions** on the same fork.

**Coverage:**
- Reopening the public dialog restores the defaults and the selection screen
- The two-version dialog on a fork has its own title, selector, editable fields and two-version wording

## Preconditions
- A fork of `PUB-Main` with ≥ 2 local versions and sub-agents. `PUB-Main` has ≥ 2 published versions.

## Test Data
| Field | Value |
|-------|-------|
| Public mode title | `Compare with public version` |
| Two-version title | `Compare versions` |
| Two-version Sub-agents wording | `Only in the open version` / `Only in the compared version` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Compare to public version**. Change both pickers away from the defaults, click **Compare**, and go to step 3 | The wizard is on Tools |
| 2 | Close the dialog and reopen **Compare to public version** | The selection screen is shown. Your version = the open version, and Public version = the newest published version |
| 3 | Close it. Open **Compare versions** on the same fork, select another local version and click **Compare** | The title is "Compare versions". The regular selector was used. The step 3 label is "Tools & Skills" |
| 4 | On **Instructions**, check the fields | Editable, with Save buttons (unlike public mode) |
| 5 | Open **Sub-agents** | The intro is the two-version text, and statuses use the two-version wording. Sub-agent rows from the earlier public session are not shown |
| 6 | Close it and reopen **Compare to public version** → **Compare** | Read-only again, with the public intro and public wording |

## Expected Final State
Each dialog opening starts clean and behaves according to its own mode.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- The defaults are restored on reopen, and each mode has its own title, editability and wording

**Fail:**
- Stale selections or steps, public rows leaking into two-version mode, or the wrong editability
