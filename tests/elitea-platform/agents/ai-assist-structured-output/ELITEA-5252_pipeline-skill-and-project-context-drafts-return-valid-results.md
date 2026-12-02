---
id: ELITEA-5252
title: "AI-assist structured output — pipeline, skill and project context drafts return valid results"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
size: M
tags: [r-2.0.9, enhancement:7679, eng:ai, eng:backend, feat:agents, enhancement, feat:ai-providers]
requirements: ["EliteaAI/elitea_issues#7679"]
---

# ELITEA-5252: AI-assist structured output — pipeline, skill and project context drafts return valid results

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify that the other endpoints moved to structured output (pipeline, skill, project context) return drafts that pass their response models, with server-side fields and limits unchanged (AC-8, AC-11).

**Coverage:**
- `generate_pipeline_draft` create and edit; `validation_result` filled by the server
- `generate_skill_draft`; `generate_project_context_draft` with the 2500-character limit

## Preconditions
- Logged in to `{{base_url}}` as a user with the **Editor** role
- An existing pipeline with 1 LLM node that summarizes input

## Test Data
| Field | Value |
|-------|-------|
| Pipeline create | `generate_pipeline_draft` · `{"user_description": "A pipeline that takes a bug report, classifies severity with an LLM node and then writes a short triage summary"}` |
| Pipeline edit | `generate_pipeline_draft` · `{"user_description": "add a second LLM node that translates the summary to French", "pipeline_id": <id>, "version_id": <vid>}` |
| Skill | `generate_skill_draft` · `{"user_description": "A skill that reviews SQL queries for performance problems"}` |
| Project context | `generate_project_context_draft` · `{"user_description": "This project is a QA sandbox for testing ELITEA AI-assist features; users are QA engineers"}` |
| URL pattern | `POST {{base_url}}/api/v2/elitea_core/<endpoint>/prompt_lib/{project_id}` |
| Models | Claude Haiku 5.5; Claude Sonnet 5.5 + `reasoning_effort: high`; GPT-6.1 sol |
| Runs | 5 per request per model |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run pipeline create and edit 5 times per model | All 200 with `name`, `description`, `pipeline_yaml`; `validation_result.valid` is true; the edit keeps the original node and adds a translation node |
| 2 | Run the skill request 5 times per model | All 200 with non-empty `name`, `description`, `instructions` |
| 3 | Run the project context request 5 times per model | All 200 with `project_background` (2500 characters or fewer) and `activation_description` |
| 4 | In the UI, open **Pipelines → + Create → Build with AI**, enter the create description and generate, then approve | The flow editor opens with the generated nodes and no YAML errors |
| 5 | Open an existing skill, click **Edit with AI**, enter `add a check for missing indexes` and generate | The review shows updated instructions, without front-matter |
| 6 | In **Settings → Project context**, click **Build with AI** with the context description | The editor is filled with the draft |

## Expected Final State
All migrated endpoints return valid drafts for every model.

## Teardown
- Delete the pipeline created in step 4; discard UI drafts

## Pass/Fail Criteria

**Pass:**
- Every run is 200 with valid fields; limits and `validation_result` behave as before

**Fail:**
- Any parse or validation 422; a missing field; `validation_result` missing or invalid
