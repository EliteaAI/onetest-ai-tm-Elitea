---
id: ELITEA-5633
title: "Regression — Pipeline compare Tools step matches the tools used in nodes and marks one-side-only tools"
priority: high
type: regression
module: pipelines
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5633: Regression — Pipeline compare Tools step matches the tools used in nodes and marks one-side-only tools

**Module:** pipelines · **Priority:** high · **Type:** regression

**Objective:** Automatable check that the Tools step is built from each version's nodes, matches shared tools by name and marks tools used by only one version.

Manual source: ELITEA-5601.

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role
- The test creates a toolkit, an agent, a sub-pipeline and a pipeline with two versions, and deletes them after. Example: toolkit `autotest_cv_artifact_<sfx>` (Artifact), agent `autotest_cv_agent_<sfx>`, pipeline `autotest_cv_sub_<sfx>` from [qa-cv-sub.yaml](../../../test-data/pipeline-compare-versions/qa-cv-sub.yaml), then versions from [qa-cv-tools.base.yaml](../../../test-data/pipeline-compare-versions/qa-cv-tools.base.yaml) and [qa-cv-tools.v2.yaml](../../../test-data/pipeline-compare-versions/qa-cv-tools.v2.yaml) with the `toolkit_name` / `tool` values replaced by the created names

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Shared tool | a toolkit used in a node of both versions | the Artifact toolkit (node `List`) |
| Open-version-only tool | an agent used only in the open version | the agent (node `Ask`, base) |
| Compared-version-only tool | a pipeline used only in the compared version | the sub-pipeline (node `Sub`, v2) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `base` → **Compare versions** → `v2` → **Compare** → go to step 3 **Tools** | The Tools step opens |
| 2 | Read the cards | The shared toolkit is in one row on both sides |
| 3 | Read the one-side-only cards | The agent is only on the left and the sub-pipeline only on the right; each is marked as only in that version |
| 4 | Look for a **Project context** row in the compare | There is none |

## Expected Final State

The Tools step reflects the tools used by each version's nodes.

## Teardown

- Delete the created pipelines, agent and toolkit

## Pass/Fail Criteria

**Pass:**
- Shared and one-side-only tools are shown and marked correctly
- No Project context row

**Fail:**
- A tool is missing, not matched, or not marked
- A Project context row is shown

## Notes

- Step 4 fails until EliteaAI/elitea_issues#7669 (remove the Project context row for pipelines) is fixed
