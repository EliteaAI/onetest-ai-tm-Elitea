---
id: ELITEA-5255
title: "AI-assist structured output — eval dimensions, node config, schedule draft and publish judge still work"
priority: low
type: regression
module: agents
status: draft
execution_type: manual
size: M
tags: [r-2.0.9, enhancement:7679, eng:ai, eng:backend, feat:agents, enhancement, feat:ai-providers]
requirements: ["EliteaAI/elitea_issues#7679"]
---

# ELITEA-5255: AI-assist structured output — eval dimensions, node config, schedule draft and publish judge still work

**Module:** agents · **Priority:** low · **Type:** regression

**Objective:** Verify that the AI-assist features not yet moved to structured output still work after the shared SDK and `extract_answer` changes.

**Coverage:**
- Eval dimensions, Enhance from eval, Configure pipeline node with AI, schedule Build with AI, publish AI validation (judge)

## Preconditions
- Logged in to `{{base_url}}` as a user with the **Editor** role; an **Admin** role is needed for the publish judge
- The test agent has 1 evaluation run; a pipeline with an LLM node exists; publish AI validation is on
- This differs from the issue on purpose: AC-8 lists these endpoints as migrated, but core PR #786 migrated only agent, pipeline, skill and project context. Here they are checked for non-regression only. An occasional 422 "LLM returned unparseable output" is a known slice-2 gap (1 of 4 on eval dimensions on STAGE2), not a regression

## Test Data
| Field | Value |
|-------|-------|
| Eval dimensions | `POST {{base_url}}/api/v2/elitea_core/generate_eval_dimensions/prompt_lib/{project_id}` · `{"application_id": <id>, "version_id": <vid>}` |
| Node config prompt | `classify the ticket severity` |
| Schedule prompt | `every weekday at 9am run the agent with "daily summary"` |
| Model | Project default |
| Runs | 3 per feature |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Generate eval dimensions 3 times | 200 with a list of dimensions (record any 422) |
| 2 | From an evaluation result, click **Enhance from eval** | Suggested instruction changes are shown |
| 3 | In the flow editor, configure the LLM node with AI using the node prompt | The node config is filled |
| 4 | In **Schedules**, use **Build with AI** with the schedule prompt | The draft has a weekday 9:00 cron and the input `daily summary` |
| 5 | Publish an agent version with AI validation on | The judge result (pass or fail with reasons) is shown |

## Expected Final State
Non-migrated features work as before.

## Teardown
- Delete the created schedule; unpublish the test version if needed

## Pass/Fail Criteria

**Pass:**
- Each feature works in at least 2 of 3 runs, as before

**Fail:**
- A feature returns 500 or always fails
