---
id: ELITEA-5152
title: "Compare Versions — Sub-agents step is added only when either compared version has sub-agents"
priority: critical
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7179, "feat: agent-publishing", "feat: agent-studio"]
requirements: ["EliteaAI/elitea_issues#7179", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5152: Compare Versions — Sub-agents step is added only when either compared version has sub-agents

**Module:** agents · **Priority:** critical · **Type:** functional

**Objective:** Verify that the regular two-version **Compare versions** dialog of an agent gets a 4th step, **Sub-agents**, only when sub-agents exist on either side.

**Coverage:**
- Both versions have sub-agents: 4 steps
- Neither version has sub-agents: 3 steps (unchanged behavior)
- Only one version has a sub-agent: 4 steps

## Preconditions
- Logged in to `{{base_url}}` with edit rights in a project.
- `AG-With-Subs`: `v1` and `v2` both link the sub-agent `Helper`.
- `AG-No-Subs`: `v1` and `v2` with no agent or pipeline attached as a tool.
- `AG-One-Side`: `v1` without sub-agents, and `v2` linking `Helper`.

## Test Data
| Field | Value |
|-------|-------|
| 4-step labels | `Step 1: Instructions`, `Step 2: User Interaction`, `Step 3: Tools & Skills`, `Step 4: Sub-agents` |
| 3-step labels | `Step 1: Instructions`, `Step 2: User Interaction`, `Step 3: Tools & Skills` |
| Sub-agents step selector | `data-testid=compare-step-sub-agents` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `AG-With-Subs` (`v2` open) → ⋮ → **Compare versions**. Select `v1` and click **Compare** | The wizard opens. The title is "Compare versions" |
| 2 | Read the step indicator | 4 steps, ending with **Step 4: Sub-agents** |
| 3 | Click **Step 4: Sub-agents** | The step opens and lists `Helper` |
| 4 | Close the dialog. Open `AG-No-Subs` → **Compare versions** → compare `v1` and `v2` | 3 steps only, and no Sub-agents step |
| 5 | Close the dialog. Open `AG-One-Side` → **Compare versions** → compare `v1` and `v2` | 4 steps, and Sub-agents lists `Helper` |

## Expected Final State
The Sub-agents step appears only when it has something to show.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- The step count and labels match each data variant

**Fail:**
- The Sub-agents step is missing when sub-agents exist, or is shown when there are none
