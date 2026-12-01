---
id: ELITEA-5143
title: "Compare to Public Version — Dialog opens with the open version, the newest public version, and the public wizard steps"
priority: critical
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5143: Compare to Public Version — Dialog opens with the open version, the newest public version, and the public wizard steps

**Module:** agents · **Priority:** critical · **Type:** functional

**Objective:** Verify the default selection and the wizard steps of the **Compare with public version** dialog.

**Coverage:**
- The dialog title and the labels of the two selectors
- The loading state while the public versions are fetched
- The defaults: Your version is the open version, and Public version is the newest published version
- The steps: Instructions, User Interaction, Tools, Sub-agents

## Preconditions
- Logged in to `{{base_url}}` as **User B**.
- `PUB-Main` has 2 published versions (`v1`, then `v2`) with the sub-agents `PUB-Sub-B` and `PUB-Sub-C`.
- User B has forked `PUB-Main` and saved one extra local version `v-local-1`, which is open in the editor.

## Test Data
| Field | Value |
|-------|-------|
| Agent | forked `PUB-Main` |
| Dialog title | `Compare with public version` |
| Labels | `Your version`, `Public version` |
| Loading text | `Loading the public versions...` |
| Selectors | `data-testid=compare-local-version-select`, `data-testid=compare-public-version-select`, `data-testid=compare-public-loading` |
| Expected steps | `Instructions`, `User Interaction`, `Tools`, `Sub-agents` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With `v-local-1` open, choose ⋮ → **Compare to public version** | The dialog opens with the title "Compare with public version" |
| 2 | Watch the **Public version** field while the dialog loads | The spinner and "Loading the public versions..." are shown briefly, then a selector appears |
| 3 | Check **Your version** | The label is "Your version", and the value is `v-local-1` (the open version) |
| 4 | Check **Public version** | The label is "Public version", and the value is `v2` (the newest published version) |
| 5 | Check the **Compare** button | It is enabled |
| 6 | Click **Compare** | "Loading version details..." is shown, then the wizard opens on step 1 |
| 7 | Read the step indicator | The steps are Instructions, User Interaction, **Tools** (not "Tools & Skills") and Sub-agents |
| 8 | Click through every step, forward and back | Each step renders both columns. The public column header shows the version name with the suffix "public" |

## Expected Final State
The wizard is open with the 4 public-mode steps, comparing the open local version with the newest published version.

## Teardown
- Close the dialog

## Pass/Fail Criteria

**Pass:**
- The defaults, labels, title and steps all match the expected values

**Fail:**
- A wrong default, a missing step, the step labelled "Tools & Skills", or an endless loading state
