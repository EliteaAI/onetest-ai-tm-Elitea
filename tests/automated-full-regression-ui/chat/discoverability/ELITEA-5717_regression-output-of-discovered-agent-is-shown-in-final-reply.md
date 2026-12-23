---
id: ELITEA-5717
title: "Regression — The output of a discovered agent is shown in the final reply, not only inside a collapsed step"
priority: high
type: regression
module: discoverability
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748, EliteaAI/elitea_issues#8075]
---
# ELITEA-5717: Regression — The output of a discovered agent is shown in the final reply, not only inside a collapsed step

**Module:** Discoverability · **Priority:** High · **Type:** Regression

**Objective:** Automatable check that when discovery runs an agent, its result is shown in the final reply and the user is told which agent produced it. Guards against the #8075 regression.

Manual source: ELITEA-5710.

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role
- Capability Discovery is ON at platform and project level
- The project contains the agent `pptx-slide-planner` (Auto-discovery ON, description "Creates a slide-by-slide plan for a PowerPoint presentation")

## Test Data

| Field | Value |
|-------|-------|
| Prompt | "Make a 5-slide presentation plan about our Q4 QA results" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a new chat with nothing attached and send the Prompt | A "Run agent: pptx-slide-planner" step appears |
| 2 | Without expanding any step, read the final reply | The reply contains the slide plan (5 slides with titles and content), or a clear summary of it |
| 3 | Check the reply text | The reply says the plan came from the `pptx-slide-planner` agent |
| 4 | Expand the agent step | The step shows the agent's output, consistent with the final reply |

## Expected Final State

The user sees the discovered agent's result in the main reply without opening any step.

## Pass/Fail Criteria

**Pass:**
- The slide plan is visible in the final reply without expanding steps
- The user is told which agent produced it

**Fail:**
- The plan is only visible inside a collapsed Thought step (the #8075 symptom)
- The final reply is empty, generic, or contradicts the agent's output

## Notes

**Source functional tests:** ELITEA-5710 (all steps)
**Regression rationale:** If the result stays hidden inside a collapsed step, the user sees an empty or generic reply although the agent worked, so it is kept in regression as a guard for #8075.
**Selected checkpoints:** "Run agent" step shown; slide plan visible in the final reply without expanding steps; agent named in the reply; reply matches the step output.
**Automation note:** check that the final reply contains 5 slide entries and the agent name, not exact LLM wording.
