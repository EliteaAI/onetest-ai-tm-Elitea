---
id: ELITEA-5394
title: "Edit with AI — Pipeline edit applies only the requested change, keeps other nodes, and can be saved as a new version"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
size: M
tags: [r-2.0.9, feat:pipelines, eng:ai, feat:ai-providers]
requirements: ["EliteaAI/elitea_issues#7679"]
---

# ELITEA-5394: Edit with AI — Pipeline edit applies only the requested change, keeps other nodes, and can be saved as a new version

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify that "Edit with AI" on a saved pipeline uses the pipeline's own model, changes only what the user asked for, keeps the existing nodes, and can be applied to the editor or saved as a new version.

---

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role
- A saved pipeline exists with a router that sends questions to a `billing` branch and a `technical` branch (for example, the pipeline from ELITEA-5393)
- A model is selected in the pipeline's run settings

## Test Data

| Field | Value |
|-------|-------|
| Edit request | `Add a third route 'other' for questions that are neither billing nor technical, answered by a new LLM node that politely says it cannot help.` |
| New version name | `ai-edit-other-route` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the pipeline and click "Edit with AI" on the canvas toolbar | The "Edit Pipeline with AI" modal opens with a text input |
| 2 | Enter the edit request and click "Generate Draft" | "Generating pipeline changes..." is shown, then the wizard opens |
| 3 | In the browser network tab, check the `generate_pipeline_draft` request | The body has `pipeline_id`, `version_id` and `llm_settings` with the pipeline's selected model |
| 4 | Review the Pipeline YAML step | A new `other` route and its LLM node are added; the `billing` and `technical` nodes are still there and unchanged |
| 5 | Click "Apply to Editor" | The canvas shows 3 branches; nothing is saved yet |
| 6 | Click "Edit with AI" again, generate the same request, then use "Save as New Version" with the version name | A new version `ai-edit-other-route` is created and selected; the base version is unchanged |
| 7 | Run the new version with the input `What is the weather?` | The `other` branch answers that it cannot help |

## Expected Final State

The pipeline has a new version with the added route; the original nodes and the base version are unchanged.

## Pass/Fail Criteria

**Pass:**
- Only the requested change is made
- The request uses the pipeline's model
- Apply and Save as New Version both work

**Fail:**
- Existing nodes are removed or changed, the YAML is invalid, the base version is modified, or the draft request uses a model other than the pipeline's
