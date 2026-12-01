---
id: ELITEA-5153
title: "Compare Versions — Sub-agents step shows changed, added, removed and unchanged sub-agents with two-version wording"
priority: critical
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7179, "feat: agent-publishing", "feat: agent-studio"]
requirements: ["EliteaAI/elitea_issues#7179", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5153: Compare Versions — Sub-agents step shows changed, added, removed and unchanged sub-agents with two-version wording

**Module:** agents · **Priority:** critical · **Type:** functional

**Objective:** Verify that each sub-agent is read at the version the compared agent versions link to, paired by name, and labelled with the two-version status wording.

**Coverage:**
- Changed (the same sub-agent, linked at different versions with different content)
- Only in the open version, Only in the compared version
- No differences
- The intro text for two-version mode, and no "public" wording
- The expanded field diff

## Preconditions
- In one project, the sub-agents `Helper` (versions `hv1` with instructions `H-OLD` and `hv2` with instructions `H-NEW`), `Old-Sub`, `New-Sub` and `Same-Sub`.
- Agent `LOCAL-Parent`:
  - `v1` links `Helper@hv1`, `Old-Sub` and `Same-Sub`
  - `v2` links `Helper@hv2`, `New-Sub` and `Same-Sub` (the same version as in v1)
- `v2` is open in the editor.

## Test Data
| Field | Value |
|-------|-------|
| Intro text | `Sub-agents are compared by name, each at the version the compared versions link to.` |
| Expected statuses | `Helper` = `Changed`. `Same-Sub` = `No differences`. One of `Old-Sub` / `New-Sub` = `Only in the open version` and the other = `Only in the compared version`, depending on which side is the open version |
| Status selector | `data-testid=compare-nested-status-agent:<name>` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `LOCAL-Parent` (`v2`) → **Compare versions** → select `v1` → **Compare** | The wizard opens |
| 2 | Go to **Sub-agents** and read the intro | The intro text matches the expected value |
| 3 | Check the `Helper` status | **Changed** |
| 4 | Check the `Same-Sub` status | **No differences** (muted style) |
| 5 | Check the `New-Sub` status | **Only in the open version** (the open `v2` is the left side) |
| 6 | Check the `Old-Sub` status | **Only in the compared version** |
| 7 | Search the step text for "public" | No "public version" wording is shown |
| 8 | Expand `Helper` | The Instructions diff shows `H-NEW` on the open side and `H-OLD` on the compared side. The Welcome message, Chat starters and Tools sections are shown |
| 9 | Expand `Old-Sub` | The side where it is absent shows "Not present on this side." |

## Expected Final State
Every sub-agent is classified correctly and the wording fits a comparison of two versions of the same agent.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- All 4 statuses, the intro and the diff content are correct, and there is no public wording

**Fail:**
- A wrong status, the wrong sub-agent version is loaded (e.g. latest instead of the linked one), or public-mode wording is used
