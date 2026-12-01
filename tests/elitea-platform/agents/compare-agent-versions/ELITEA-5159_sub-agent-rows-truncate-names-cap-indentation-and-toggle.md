---
id: ELITEA-5159
title: "Version Compare — Sub-agent rows truncate long names, cap indentation, highlight changes, and expand on toggle"
priority: medium
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7179, feature:7178, "feat: agent-publishing", "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7179", "EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5159: Version Compare — Sub-agent rows truncate long names, cap indentation, highlight changes, and expand on toggle

**Module:** agents · **Priority:** medium · **Type:** functional

**Objective:** Verify that sub-agent rows in the Sub-agents step are readable and usable.

**Coverage:**
- A long name is truncated with an ellipsis
- The entity type label is capitalized
- Changed statuses are highlighted, and unchanged ones are muted
- Expand and collapse, the arrow rotation and `aria-expanded`
- The empty-tools text inside an expanded row

## Preconditions
- An agent with 2 versions linking a sub-agent with a long name (≥ 80 characters) that has no tools and differs between the versions, plus one unchanged sub-agent.

## Test Data
| Field | Value |
|-------|-------|
| Long name | `Sub-agent-with-a-very-long-name-used-to-check-truncation-in-the-compare-dialog-0001` |
| Empty tools text | `No tools attached.` |
| Toggle selector | `data-testid=compare-nested-toggle-agent:<name>` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Compare versions** → **Compare** → **Sub-agents** | The rows are listed |
| 2 | Check the long-name row at the default dialog width | The name is on one line, ending with an ellipsis. The type and status stay visible |
| 3 | Check the type label | Capitalized (e.g. "Agent") |
| 4 | Compare the status styles | **Changed** uses the attention colour and a bold label. **No differences** is muted |
| 5 | Click the long-name row | It expands, the arrow points down, and `aria-expanded="true"` is set |
| 6 | Check the Tools section in the row | It shows "No tools attached." |
| 7 | Click the row again | It collapses and `aria-expanded="false"` is set |

## Expected Final State
Rows are legible and interactive, with the right visual signals.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- Truncation, labels, highlighting and toggling all behave as described

**Fail:**
- Layout overflow, unreadable status, or a toggle that does not work
