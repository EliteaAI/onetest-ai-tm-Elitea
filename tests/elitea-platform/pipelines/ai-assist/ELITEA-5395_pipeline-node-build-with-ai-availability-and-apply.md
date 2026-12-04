---
id: ELITEA-5395
title: "Pipeline node Build / Edit with AI — button availability by state and applying a node draft"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
size: M
tags: [r-2.0.9, feat:pipelines, eng:ai]
requirements: []
---

# ELITEA-5395: Pipeline node Build / Edit with AI — button availability by state and applying a node draft

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify that the sparkle (✨) button in the node panel footer is enabled only when the node can be edited, shows the right reason when it is disabled, and that a generated node draft can be applied.

---

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role
- A saved pipeline with a model selected in run settings and at least one LLM node
- The same pipeline has a published version (or publish one for step 4)

## Test Data

| Field | Value |
|-------|-------|
| Requirement | `Summarize the input in one sentence.` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the saved pipeline (draft version) and click an LLM node | The node panel opens; the ✨ button in the footer is enabled. Its tooltip is "Edit with AI" for a configured node and "Build with AI" for an empty one |
| 2 | Click ✨, enter the requirement, click "Generate draft" | The hint "Usually takes 5–20 seconds" is shown, then a review with the node configuration |
| 3 | Click "Apply" | The node's configuration on the canvas is updated with the draft |
| 4 | Switch to the published version and open the node panel | ✨ is disabled with the tooltip "This version can't be edited" |
| 5 | Create a new pipeline, add an LLM node, and don't save | ✨ is disabled with the tooltip "Save the pipeline to use AI" |
| 6 | On a saved pipeline, clear the model in run settings | ✨ is disabled with the tooltip "Select a model for this pipeline to use AI" |
| 7 | Start a pipeline run and open the node panel while it runs | ✨ is disabled with the tooltip "Wait for the run to finish" |
| 8 | Log in as a Viewer and open the pipeline node | ✨ is disabled with the tooltip "You can't edit this pipeline" |

## Expected Final State

The node draft is applied on the editable version; in every blocked state the button is disabled with the matching reason.

## Pass/Fail Criteria

**Pass:**
- The draft is generated and applied
- All five blocked states show the button disabled with the correct tooltip

**Fail:**
- The button is usable in a blocked state, a tooltip is missing or wrong, or Apply doesn't change the node
