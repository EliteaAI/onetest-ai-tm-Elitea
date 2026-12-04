---
id: ELITEA-5397
title: "Evaluation — Enhance with AI analyzes a finished run with missed targets and saves accepted fixes"
priority: high
type: functional
module: evaluation-ai-assist
status: draft
execution_type: manual
size: M
tags: [r-2.0.9, feat:agent_eval, eng:ai, feat:ai-providers]
requirements: ["EliteaAI/elitea_issues#7889"]
---

# ELITEA-5397: Evaluation — Enhance with AI analyzes a finished run with missed targets and saves accepted fixes

**Module:** evaluation-ai-assist · **Priority:** high · **Type:** functional

**Objective:** Verify that "Enhance with AI" on a finished evaluation run with missed targets produces a diagnosis and suggested fixes for the agent instructions and/or the evaluation. Accepted fixes can be saved as a new agent version or in place.

---

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role
- An agent with a suite, a dataset and at least one dimension
- A **finished** evaluation run where at least one dimension missed its target

## Test Data

| Field | Value |
|-------|-------|
| Example setup | Dimension "Answer in French": score 5 only if the whole answer is in French; target ≥ 5. Two English-language dataset cases |
| New version name | `enhanced-from-eval` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the agent → Evaluate → the finished run's Results panel | The "Enhance with AI" button is visible |
| 2 | Click "Enhance with AI" | The dialog opens and starts by itself: "Analyzing run results..." (no prompt step) |
| 3 | Review the Analysis step | The diagnosis names the missed dimension and the cases, and says whether the agent or the evaluation is at fault |
| 4 | Step through Agent Instructions / Dimensions / Dataset Cases (only the steps that have fixes are shown) | Each fix shows the current and proposed text with a reason; agent fixes are pre-accepted |
| 5 | Keep the agent fixes accepted and click "Save as Version" with the version name | A new version `enhanced-from-eval` is created with the fixes applied, the page switches to it, and the evaluated version is unchanged |
| 6 | Run the evaluation again on the new version | The missed dimension's score improves or the target is met |
| 7 | Open Enhance with AI on a run where every dimension met its target | The analysis says no dimension missed its target, and no fixes are offered |
| 8 | Open a run that is still in progress | "Enhance with AI" is not shown |

## Expected Final State

A new agent version with the accepted fixes exists; the original version is unchanged.

## Pass/Fail Criteria

**Pass:**
- The diagnosis and fixes are shown for a failing run
- "Save as Version" creates a version with the fixes
- A run with no missed targets returns "nothing to diagnose"

**Fail:**
- An error on analysis, fixes that don't relate to the missed dimension, the evaluated version changed on "Save as Version", or the button shown on an unfinished run
