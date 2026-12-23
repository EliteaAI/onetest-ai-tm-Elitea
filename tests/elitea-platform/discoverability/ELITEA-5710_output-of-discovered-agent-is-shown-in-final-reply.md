---
id: ELITEA-5710
title: "Verify the output of a discovered agent is shown in the final reply, not only inside a collapsed step"
priority: high
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748, EliteaAI/elitea_issues#8075]
---
# ELITEA-5710: Verify the output of a discovered agent is shown in the final reply, not only inside a collapsed step

**Module:** Discoverability · **Priority:** High · **Type:** Functional

**Objective:** Verify that when discovery runs an agent, the agent's result is shown in the final reply, and the user is told which agent produced it, so the user does not have to open a collapsed Thought step to see it.

**Coverage:**
- Discovered agent's output visible in the final reply (#8075)
- Reply names the agent that produced the result
- Reply consistent with the agent step output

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
