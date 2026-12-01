---
id: ELITEA-5154
title: "Compare Versions — Sub-agents step walks nested sub-agents and includes pipelines attached as tools"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7179, "feat: agent-publishing", "feat: agent-studio"]
requirements: ["EliteaAI/elitea_issues#7179", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5154: Compare Versions — Sub-agents step walks nested sub-agents and includes pipelines attached as tools

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify the hierarchy in the two-version Sub-agents step: changes propagate up the tree, pipelines are listed, and the changed count is correct.

**Coverage:**
- A level-3 change marks its ancestors as Changed
- The child row is indented under its parent
- A pipeline attached as a tool is shown with the type "pipeline"
- The changed count counts each changed sub-agent once

## Preconditions
- In one project: `L3` (versions `l3-a` with instructions `L3-A`, and `l3-b` with `L3-B`), `L2` (versions `l2-a` linking `L3@l3-a`, and `l2-b` linking `L3@l3-b`, otherwise identical), and a pipeline `Pipe-X`.
- `LOCAL-Parent`: `v1` links `L2@l2-a` and `Pipe-X`. `v2` links `L2@l2-b` and the same `Pipe-X` version.

## Test Data
| Field | Value |
|-------|-------|
| Tree | `LOCAL-Parent` → `L2` → `L3`, and `LOCAL-Parent` → `Pipe-X` |
| Expected | `L2` = Changed (from its child only), `L3` = Changed, `Pipe-X` = No differences |
| Expected changed count | 1 (only `L3` changed itself) |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `LOCAL-Parent` → **Compare versions** → compare `v1` and `v2` | The wizard opens with 4 steps |
| 2 | Open **Sub-agents** | The rows for `L2` and `Pipe-X` are listed at the top level |
| 3 | Check the `L2` row | **Changed** |
| 4 | Check the row under `L2` | `L3` is indented, with the status **Changed** |
| 5 | Expand `L2` | Its own fields show no differences (the change is only in its child) |
| 6 | Expand `L3` | The Instructions show `L3-A` on one side and `L3-B` on the other |
| 7 | Check the `Pipe-X` row | The type label is "Pipeline", and the status is **No differences** |
| 8 | Check the changed-count summary | It equals 1 |

## Expected Final State
Nested changes are visible from the top level, and pipelines take part in the comparison.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- The propagation, indentation, pipeline row and count are correct

**Fail:**
- The level-3 change is hidden, the parent is shown as No differences, the pipeline is missing, or the count is wrong
