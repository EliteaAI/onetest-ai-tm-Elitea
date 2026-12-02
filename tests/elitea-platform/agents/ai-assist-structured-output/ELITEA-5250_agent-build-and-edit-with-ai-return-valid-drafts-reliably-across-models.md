---
id: ELITEA-5250
title: "AI-assist structured output — agent Build and Edit with AI return valid drafts reliably across models"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
size: L
tags: [r-2.0.9, enhancement:7679, eng:ai, eng:backend, feat:agents, enhancement, feat:ai-providers]
requirements: ["EliteaAI/elitea_issues#7679"]
---

# ELITEA-5250: AI-assist structured output — agent Build and Edit with AI return valid drafts reliably across models

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify that agent Build with AI and Edit with AI (the request from the ticket) return a valid draft at least 19 of 20 times on each model family, including Claude with thinking on (AC-1, AC-2, AC-4).

**Coverage:**
- `generate_application_draft`: create (no `application_id`) and edit (`application_id` + `version_id`)
- Anthropic (Bedrock, DIAL), OpenAI, Gemini, project default; Claude with `reasoning_effort: high`
- No reasoning text inside draft fields

## Preconditions
- Logged in to `{{base_url}}` as a user with the **Editor** role in a test project
- An existing agent with a saved draft version (name, description, instructions, 1 conversation starter)
- The models in Test Data are available in the project

## Test Data
| Field | Value |
|-------|-------|
| Endpoint | `POST {{base_url}}/api/v2/elitea_core/generate_application_draft/prompt_lib/{project_id}` |
| Edit body | `{"user_description": "update role to Business value calculator agent", "application_id": <agent_id>, "version_id": <version_id>, "llm_settings": {"model_name": "<model>"}}` |
| Create body | `{"user_description": "A Business value calculator agent that estimates ROI of IT initiatives", "llm_settings": {"model_name": "<model>"}}` |
| Models | Claude Haiku 5.5; Claude Sonnet 5.5; Sonnet 5.5 + `"reasoning_effort": "high"`; GPT-6 luna; GPT-6.1 sol; project default (no `llm_settings`); DIAL Claude Sonnet 5.5; Gemini 3.1 pro (DIAL) |
| Runs | 20 edit + 20 create per model (10 + 10 for DIAL models) |
| Required fields | `name`, `description`, `instructions` non-empty |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In the UI, open the agent, click **Edit with AI**, enter `update role to Business value calculator agent`, choose Claude Sonnet and click **Generate** | The review step opens on the first click; the instructions describe a Business value calculator role |
| 2 | Click **Cancel** | The modal closes; the agent is unchanged |
| 3 | Send the edit body 20 times for the first model | At least 19 of 20 are HTTP 200 with all required fields; the role change is applied |
| 4 | Send the create body 20 times for the same model | At least 19 of 20 are HTTP 200 with all required fields; `name` is 32 characters or fewer |
| 5 | Check the non-200 responses | No 422 `"LLM returned unparseable output"`; no 400 about `tool_choice` or thinking |
| 6 | For the `reasoning_effort: high` runs, read `instructions` and `description` | No reasoning text ("Let me think...", "The user wants...") in the fields |
| 7 | Repeat steps 3-6 for every model in Test Data and record a table: model, edit pass, create pass, median and max latency | Every row is at least 19 of 20 (9 of 10 for DIAL); latencies are below the 60 s endpoint timeout |

## Expected Final State
Every model returns valid agent drafts in at least 19 of 20 runs; no agent was changed or created.

## Teardown
- None (drafts are not applied)

## Pass/Fail Criteria

**Pass:**
- At least 19 of 20 for edit and create on every model; the fields are clean

**Fail:**
- Any model below the bar; any parse 422 or tool_choice 400 for a normal request
