---
id: ELITEA-5148
title: "Compare to Public Version — Sub-agents step loads nested public sub-agent copies and compares them level by level"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5148: Compare to Public Version — Sub-agents step loads nested public sub-agent copies and compares them level by level

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify that the Sub-agents step loads the public copies of sub-agents (which are not listed in the catalog), walks the hierarchy down to three levels, and gives each row the right status.

**Coverage:**
- The intro text for public mode
- A parent row is Changed when only its child changed, and the child is indented
- An unchanged sub-agent shows No differences
- Only in your version and Only in the public version
- Rows are collapsed by default, and expanding a row shows the field diff

## Preconditions
- Public tree: `PUB-Main` → `PUB-Sub-B` → `PUB-Sub-B1`, and `PUB-Main` → `PUB-Sub-C` (3 levels).
- **User B** forked `PUB-Main` (the fork has local copies of all sub-agents).

## Test Data
| Field | Value |
|-------|-------|
| Publisher change 1 | `PUB-Sub-B1` instructions changed to `B1 changed by publisher`, then `PUB-Main` republished |
| Fork change | A new local sub-agent `Fork-Only` attached to the fork of `PUB-Main` |
| Publisher change 2 | A new sub-agent `Pub-New` attached to `PUB-Main`, then republished |
| Intro text | `Sub-agents are compared by name. The public copies of sub-agents are not listed in the catalog, so they are loaded here.` |
| Status labels | `No differences`, `Changed`, `Only in your version`, `Only in the public version` |
| Selectors | `compare-nested-agent-<key>`, `compare-nested-toggle-<key>`, `compare-nested-status-<key>` (the key is `agent:<name>`) |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User A, apply publisher change 1 and republish `PUB-Main` | A new public version exists |
| 2 | As User B, attach `Fork-Only` to the fork and save | Saved |
| 3 | As User A, apply publisher change 2 and republish | A newer public version exists |
| 4 | As User B, open **Compare to public version** with the newest public version and click **Compare** | The wizard opens. The **Sub-agents** step is present |
| 5 | Open **Sub-agents** and read the intro | The intro text matches the expected value |
| 6 | Check the status of `PUB-Sub-B` | **Changed** (because of its child) |
| 7 | Check the row under `PUB-Sub-B` | `PUB-Sub-B1` is indented, with the status **Changed** |
| 8 | Check `PUB-Sub-C` | **No differences** |
| 9 | Check `Fork-Only` and `Pub-New` | **Only in your version** and **Only in the public version**. When expanded, the missing side shows "Not present on this side." |
| 10 | Check that the rows are collapsed, then expand `PUB-Sub-B1` | The Instructions diff shows the old text on the left and `B1 changed by publisher` on the right. Welcome message, Chat starters and Tools are also shown |
| 11 | Check the changed-count summary at the top of the step | It counts the sub-agents that changed themselves (`PUB-Sub-B1`, `Fork-Only`, `Pub-New`). `PUB-Sub-B` is not counted for its child |

## Expected Final State
The whole public sub-agent tree is loaded and compared, with correct statuses at every level.

## Teardown
- Detach `Fork-Only` and `Pub-New` if needed

## Pass/Fail Criteria

**Pass:**
- All rows, statuses, indentation, intro and diff content are as expected

**Fail:**
- The public sub-agents do not load, the level-3 change is not shown, statuses are wrong, or the step is missing
