---
id: ELITEA-5149
title: "Compare to Public Version — A public sub-agent is compared at the version the selected public version links to"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5149: Compare to Public Version — A public sub-agent is compared at the version the selected public version links to

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify that the public side uses the sub-agent copy version that the selected public version links to, not the newest copy.

**Coverage:**
- The older public version links the older sub-agent copy
- The newer public version links the newer sub-agent copy

## Preconditions
- **User A** published `PUB-Main` `v1` with `PUB-Sub-C` instructions `C-V1`.
- Then User A changed `PUB-Sub-C` instructions to `C-V2` and published `PUB-Main` `v2`.
- **User B** forked `PUB-Main` from `v1` (the local `PUB-Sub-C` has `C-V1`). No local changes.

## Test Data
| Field | Value |
|-------|-------|
| Public `v1` → `PUB-Sub-C` | instructions `C-V1` |
| Public `v2` → `PUB-Sub-C` | instructions `C-V2` |
| Fork → `PUB-Sub-C` | instructions `C-V1` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the fork → **Compare to public version** → Public version = `v1` → **Compare** | The wizard opens |
| 2 | Open **Sub-agents** and check `PUB-Sub-C` | **No differences** |
| 3 | Expand `PUB-Sub-C` | Both sides show `C-V1` |
| 4 | Close the dialog. Reopen it with Public version = `v2` → **Compare** | The wizard opens |
| 5 | Open **Sub-agents** and check `PUB-Sub-C` | **Changed** |
| 6 | Expand `PUB-Sub-C` | The left side shows `C-V1` and the right side shows `C-V2` |

## Expected Final State
Each public version is compared with the sub-agent copy versions it was published with.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- `v1` gives No differences and `v2` gives Changed with the `C-V2` content

**Fail:**
- Both comparisons use the same (newest) sub-agent copy
