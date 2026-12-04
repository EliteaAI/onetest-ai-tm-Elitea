---
id: ELITEA-5398
title: "Evaluation — Build dimensions with AI and Enhance with AI are not available to a Viewer"
priority: high
type: functional
module: evaluation-ai-assist
status: draft
execution_type: manual
size: S
tags: [r-2.0.9, feat:agent_eval, feat:roles-permissions]
requirements: []
---

# ELITEA-5398: Evaluation — Build dimensions with AI and Enhance with AI are not available to a Viewer

**Module:** evaluation-ai-assist · **Priority:** high · **Type:** functional

**Objective:** Verify that a Viewer can't generate dimensions or run Enhance with AI, while an Editor can.

---

## Preconditions

- A team project with an agent that has a suite and a finished evaluation run
- Two users in the project: one Viewer, one Editor

## Test Data

| Field | Value |
|-------|-------|
| Roles | Viewer, Editor |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Log in as the Viewer and open the agent's Evaluate page | The page opens read-only |
| 2 | Look for "+ Dimension" in the suite | The button is not shown, or the "Build with AI" item is disabled |
| 3 | Open the finished run's Results panel | "Enhance with AI" is not shown |
| 4 | As the Viewer, call `POST /api/v2/elitea_core/generate_eval_dimensions/prompt_lib/{project_id}` with `{"application_id": <agent_id>}` | 403 |
| 5 | As the Viewer, call `POST /api/v2/elitea_core/enhance_from_eval/prompt_lib/{project_id}` with `{"run_id": <run_id>}` | 403 |
| 6 | Log in as the Editor and repeat steps 2–3 | "+ Dimension" → "Build with AI" and "Enhance with AI" are available and work |

## Expected Final State

Only users with edit rights can use the AI evaluation features; the Viewer gets no AI entry points, and the API returns 403.

## Pass/Fail Criteria

**Pass:**
- The Viewer has no working entry point in the UI or the API
- The Editor has full access

**Fail:**
- The Viewer can generate dimensions or run Enhance with AI, or the Editor is blocked
