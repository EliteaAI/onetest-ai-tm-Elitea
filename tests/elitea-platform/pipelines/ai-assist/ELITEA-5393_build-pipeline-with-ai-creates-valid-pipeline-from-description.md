---
id: ELITEA-5393
title: "Build with AI — Pipeline draft from a description is valid and can be applied and saved"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
size: M
tags: [r-2.0.9, feat:pipelines, eng:ai, feat:ai-providers]
requirements: ["EliteaAI/elitea_issues#7679"]
---

# ELITEA-5393: Build with AI — Pipeline draft from a description is valid and can be applied and saved

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify that "Build with AI" on a new pipeline turns a short description into a valid pipeline draft. The wizard shows the YAML, run settings, tools and summary; "Apply to Editor" fills the canvas without saving; and the pipeline can then be saved and run.

---

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role in the project
- The project has a default LLM model (Settings → Default model)

## Test Data

| Field | Value |
|-------|-------|
| Description | `A pipeline that takes a user question, classifies it as billing or technical with an LLM node, routes it to the matching LLM node that answers, then ends.` |
| Models to repeat with (smoke) | One shared Anthropic, one shared GPT, one DIAL Anthropic, one DIAL GPT model, each set as the project default |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Pipelines → "Add pipeline" → "Build with AI" | The create page opens and the "Create Pipeline with AI" modal opens automatically |
| 2 | Enter the description and click "Generate Draft" | A loading state "Building pipeline..." is shown, then the wizard opens with the steps Pipeline YAML / Run settings / Tools & Skills / Summary |
| 3 | Review the Pipeline YAML step | The YAML has an `entry_point` and nodes for classifying the question and answering billing and technical questions. No validation error banner is shown |
| 4 | Go to Summary | The name is filled in (max 32 characters) and so is the description |
| 5 | Click "Apply to Editor" | The modal closes; the canvas shows the generated nodes and connections; the pipeline is **not** saved yet (the unsaved-changes state is shown) |
| 6 | Save the pipeline | The pipeline is saved without errors and appears in the Pipelines list |
| 7 | Run the pipeline with the input `My invoice is wrong` | The run finishes without errors and the billing branch answers |
| 8 | Open the browser network tab and check the `generate_pipeline_draft` response from step 2 | Status 200; the body has `name`, `pipeline_yaml` and `validation_result` with no errors |
| 9 | Repeat steps 1–5 with each smoke model as the project default | A valid draft is generated for every model |

## Expected Final State

A new pipeline built by AI from the description is saved, valid and runnable.

## Pass/Fail Criteria

**Pass:**
- The draft is valid YAML on every model and opens on the canvas after "Apply to Editor"
- Nothing is saved until the user saves

**Fail:**
- A 422/500 error, an invalid YAML banner, an empty canvas after Apply, or a pipeline saved without user action
