---
id: ELITEA-5593
title: "Compare Versions — Entry shown only for pipelines with 2+ versions and for users who can edit"
priority: critical
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5593: Compare Versions — Entry shown only for pipelines with 2+ versions and for users who can edit

**Module:** pipelines · **Priority:** critical · **Type:** functional

**Objective:** Verify that **Compare versions** is offered for a pipeline only when it has at least 2 versions and the user can edit it, the same rules as for agents.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role in a team project (User A)
- A second user (User B) whose role in the same project can be set to Viewer and to Editor
- Pipeline P1 with only 1 version, and pipeline P2 with 2 or more versions (example data: see the Test Data links)
- A pipeline with 2 or more versions in User A's private project

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| P1 | 1 version | a pipeline from [qa-cv-compare.base.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.base.yaml) |
| P2 | 2+ versions | the same pipeline plus version `v2` from [qa-cv-compare.v2.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.v2.yaml) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User A, open P1 and look at the header actions (next to Share and Fork) | **Compare versions** isn't shown |
| 2 | Open P2 | **Compare versions** is shown between Share and Fork |
| 3 | Switch P2 to another version | **Compare versions** is shown on every version |
| 4 | Set User B to **Viewer**; as User B open P2 | **Compare versions** isn't shown |
| 5 | Set User B to **Editor**; as User B reload P2 | **Compare versions** is shown and opens the dialog |
| 6 | As User A, open the pipeline in the private project | **Compare versions** is shown |

## Expected Final State

Compare versions is visible only for pipelines with 2+ versions, for users who can edit.

## Teardown

- Delete the pipelines, versions, schedules and tools created for this case
- Set User B back to its original role

## Pass/Fail Criteria

**Pass:**
- Hidden for 1 version and for a Viewer
- Shown for 2+ versions for an Editor, Admin and private owner

**Fail:**
- Shown for 1 version or for a Viewer
- Hidden for an Editor, Admin or private owner
