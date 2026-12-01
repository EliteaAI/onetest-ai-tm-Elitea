---
id: ELITEA-5157
title: "Version Compare — A sub-agent that cannot be loaded, or that links in a loop, is marked unavailable and never shown as equal"
priority: medium
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7179, feature:7178, "feat: agent-publishing", "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7179", "EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5157: Version Compare — A sub-agent that cannot be loaded, or that links in a loop, is marked unavailable and never shown as equal

**Module:** agents · **Priority:** medium · **Type:** functional

**Objective:** Verify that a failure to read one sub-agent does not break the comparison, and that the failed row is shown as Changed with "Could not be loaded."

**Coverage:**
- A deleted local sub-agent, in both Compare versions and Compare to public version
- A sub-agent link loop does not hang the comparison

## Preconditions
- `LOCAL-Parent` has `v1` linking `Doomed` and `Helper`, and `v2` linking `Helper`.
- A fork of `PUB-Main` whose local sub-agent `PUB-Sub-C` can be deleted.
- Optional: two agents `Loop-A` and `Loop-B` that link each other, if the platform allows it.

## Test Data
| Variant | Mode | Sub-agent to break |
|---------|------|--------------------|
| 1 | Compare versions | delete `Doomed` from the project |
| 2 | Compare to public version | delete the fork's local `PUB-Sub-C` |
| 3 | Compare versions | `Loop-A` → `Loop-B` → `Loop-A` |

| Field | Value |
|-------|-------|
| Unavailable text | `Could not be loaded.` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Variant 1: delete `Doomed`. Open `LOCAL-Parent` → **Compare versions** → compare `v1` and `v2` | The wizard opens. No error toast blocks it |
| 2 | Open **Sub-agents** and find `Doomed` | The row is shown with the status **Changed** |
| 3 | Expand `Doomed` | The unreadable side shows "Could not be loaded." |
| 4 | Check `Helper` | Compared normally with its real status |
| 5 | Variant 2: delete the fork's `PUB-Sub-C`, then open **Compare to public version** → **Compare** → **Sub-agents** | `PUB-Sub-C` is shown as **Changed** with "Could not be loaded." on the local side. The other rows are fine |
| 6 | Variant 3 (if configurable): compare versions of `Loop-A` | The comparison finishes (no endless spinner). The repeated branch is marked "Could not be loaded." |

## Expected Final State
Unreadable or looping sub-agents are clearly marked, and the rest of the comparison is usable.

## Teardown
- Restore or recreate the deleted sub-agents, and remove the loop

## Pass/Fail Criteria

**Pass:**
- Unavailable rows are Changed with the message, the other rows are correct, and nothing hangs

**Fail:**
- The whole compare fails, an unreadable sub-agent shows No differences, or the loop hangs the dialog
