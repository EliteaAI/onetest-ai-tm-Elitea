---
id: ELITEA-5155
title: "Compare Versions — Editing and saving Instructions and User Interaction still work when the Sub-agents step is present"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7179, "feat: agent-publishing", "feat: agent-studio"]
requirements: ["EliteaAI/elitea_issues#7179", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5155: Compare Versions — Editing and saving Instructions and User Interaction still work when the Sub-agents step is present

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Re-check the editing and per-side saving of the two-version compare (ELITEA-3321, ELITEA-3327) after the Sub-agents step was added.

**Coverage:**
- Saving the left Instructions and the right Welcome message
- Edits are kept when navigating to Sub-agents and back
- The saved values persist, and the editor reflects the left-side save

## Preconditions
- `LOCAL-Parent` has `v1` and `v2`, both with sub-agents (as in ELITEA-5153). `v2` is open and has no unsaved changes in the editor.

## Test Data
| Field | Value |
|-------|-------|
| Left (open `v2`) Instructions | add `SAVED-LEFT` |
| Right (`v1`) Welcome message | `SAVED-RIGHT` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Compare versions** → select `v1` → **Compare** | The wizard opens with 4 steps |
| 2 | On **Instructions**, add `SAVED-LEFT` on the left and click Save on the left | The save succeeds, and the left Save is no longer pending |
| 3 | Go to **User Interaction**. Set the right Welcome message to `SAVED-RIGHT` and click Save on the right | The save succeeds |
| 4 | Go to **Sub-agents**, then back to **Instructions** | The left still shows `SAVED-LEFT` |
| 5 | Close the dialog | It closes without an unsaved-changes warning |
| 6 | Check the open editor (`v2`) | The Instructions contain `SAVED-LEFT` |
| 7 | Switch to `v1` | The Welcome message is `SAVED-RIGHT` |

## Expected Final State
Both saves persist to their own versions. The Sub-agents step does not interfere with editing.

## Teardown
- Revert the test edits if needed

## Pass/Fail Criteria

**Pass:**
- Both values are saved to the correct versions and kept across steps

**Fail:**
- An edit is lost on navigation, a save goes to the wrong version, or saving is broken
