---
id: ELITEA-5601
title: "Compare Versions — Tools step shows the toolkits, agents and pipelines used by each version's nodes"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5601: Compare Versions — Tools step shows the toolkits, agents and pipelines used by each version's nodes

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify the Tools step: tools come from the pipeline's nodes, are matched by name, and one-side-only tools are marked.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role in a team project
- A pipeline with two versions whose nodes use: one toolkit used by both versions, one agent used only by the open version, one pipeline used only by the compared version
- Example: toolkit `QA-CV-Artifact` (Artifact, bucket `qa-cv`), agent `QA-CV-Agent` (any instructions), pipeline `QA-CV-Sub` from [qa-cv-sub.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-sub.yaml); then versions from [qa-cv-tools.base.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-tools.base.yaml) and [qa-cv-tools.v2.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-tools.v2.yaml)

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Shared tool | a toolkit used in a node of both versions | `QA-CV-Artifact` |
| Open-version-only tool | an agent used only in the open version | `QA-CV-Agent` |
| Compared-version-only tool | a pipeline used only in the compared version | `QA-CV-Sub` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Compare the two versions → go to step 3 **Tools** | The Tools step opens |
| 2 | Read the cards | The shared tool is on both sides in one row; each one-side-only tool is on its own side only |
| 3 | Look at the one-side-only cards | They're marked as only in that version |
| 4 | Hover a card → **Open … in new tab** | That toolkit, agent or pipeline opens in a new tab |
| 5 | Look for a **Project context** row anywhere in the compare | There is none (pipelines have no project context setting) |
| 6 | Compare two versions with the same tools | "No differences in this section." |

## Expected Final State

The Tools step reflects the tools used by each version's nodes.

## Teardown

- Delete the pipelines, versions, schedules and tools created for this case

## Pass/Fail Criteria

**Pass:**
- Tools come from nodes and are matched by name
- One-side-only tools are marked
- No Project context row

**Fail:**
- A tool is missing or not matched
- A Project context row is shown

## Notes

- Step 5 fails until EliteaAI/elitea_issues#7669 (remove the Project context row for pipelines) is fixed
- A deleted agent doesn't get a "Not available" card; accepted for now and not checked here
