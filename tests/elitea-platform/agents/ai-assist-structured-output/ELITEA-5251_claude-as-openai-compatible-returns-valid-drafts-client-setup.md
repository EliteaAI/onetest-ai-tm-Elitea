---
id: ELITEA-5251
title: "AI-assist structured output — Claude configured as OpenAI-compatible (client Databricks setup) returns valid drafts"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
size: L
tags: [r-2.0.9, enhancement:7679, eng:ai, eng:backend, feat:agents, enhancement, feat:ai-providers]
requirements: ["EliteaAI/elitea_issues#7679"]
---

# ELITEA-5251: AI-assist structured output — Claude configured as OpenAI-compatible (client Databricks setup) returns valid drafts

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify that a Claude model with `openai_compatible: true`, the shape of the client setup from support #1492, returns valid drafts through the JSON prompt and correction-retry path (AC-1, AC-6).

**Coverage:**
- The passthrough route (no tools, JSON prompt, correction retries)
- Agent edit (ticket request), agent create, pipeline, skill, project context

## Preconditions
- Logged in to `{{base_url}}` as a user with the **Editor** role; an **Admin** role is needed to edit the model configuration
- A Claude Sonnet 5.5 model configuration in the project (DIAL or LiteLLM). Use a copy for this test, or record the current config so it can be restored
- The test agent from ELITEA-5250 and a pipeline with 1 LLM node
- The real client route (Claude via Databricks) is not reachable from QA environments; this configuration stands in for it

## Test Data
| Field | Value |
|-------|-------|
| Model | Claude Sonnet 5.5 configuration with `openai_compatible: true` |
| `llm_settings` | `{"model_name": "<model>", "model_project_id": <project_id>}` |
| Runs | Agent edit x20, agent create x20 (bodies from ELITEA-5250); pipeline create, pipeline edit, skill create, project context x5 each (bodies from ELITEA-5252) |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In **Settings → AI Configuration**, open the Claude model (or its copy) and record its `openai_compatible` value | Value recorded |
| 2 | Set `openai_compatible` to true and save | Saved without errors |
| 3 | Run the agent edit request 20 times with this model | At least 19 of 20 are 200 with all required fields; the role change is applied |
| 4 | Run the agent create request 20 times | At least 19 of 20 are 200 |
| 5 | Run pipeline create, pipeline edit, skill create and project context 5 times each | All 200; pipeline `validation_result.valid` is true |
| 6 | In the UI, run **Edit with AI** on the test agent with this model | The review opens on the first click; no "Failed to generate. Please try again." |
| 7 | Restore the `openai_compatible` value from step 1 (or delete the copy) | The config matches the original |

## Expected Final State
The client-shaped route produces drafts as reliably as native routes; the model config is restored.

## Teardown
- Restore `openai_compatible` or delete the copied configuration

## Pass/Fail Criteria

**Pass:**
- At least 19 of 20 for agent edit and create; every run passes on the other endpoints

**Fail:**
- A 422 "LLM returned unparseable output" in more than 1 of 20 runs; any tool_choice 400 seen by the user
