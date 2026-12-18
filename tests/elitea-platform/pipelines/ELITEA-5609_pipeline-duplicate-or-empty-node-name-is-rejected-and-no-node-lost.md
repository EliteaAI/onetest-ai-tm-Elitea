---
id: ELITEA-5609
title: "Pipeline — A duplicate or empty node name is rejected with a message, and no node is lost"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, feat:pipeline_nodes, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7408]
---

# ELITEA-5609: Pipeline — A duplicate or empty node name is rejected with a message, and no node is lost

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify that every way of naming a node rejects a name that is already used or empty, and never drops a node silently.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role
- A saved pipeline with at least 3 nodes. Example: [qa-rn-references.yaml](../../../test-data/pipeline-rename-references/qa-rn-references.yaml) (5 nodes)

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Node to rename | any node | `Review` |
| Used name | the name of another node | `Summarize` |
| Node to copy | any node, for adding a duplicate | `Route` |
| Duplicate error | shown in the Name field and node YAML | "The name has been used by other nodes, please input a new name!" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a node → type a used name in **Name** | The duplicate error; Save is disabled; the node keeps its name |
| 2 | Clear the **Name** field | A required-name error; Save is disabled |
| 3 | Restore the name. Switch the panel to **YAML** → set `id` to a used name | The duplicate error; the change isn't applied |
| 4 | Close the panel. In the main **Yaml** view change that node's `id` to a used name → **Save** | A duplicate-name error is shown and Save is blocked; no node disappears |
| 5 | In the main **Yaml** view add a copy of a whole node block with the same `id` → **Save** | A duplicate-name error is shown; the node isn't silently dropped |
| 6 | Header **Discard** → reload | All nodes are there with their original names |

## Expected Final State

Duplicate and empty names are always rejected with a message; the pipeline keeps all its nodes.

## Teardown

- Delete the pipeline created for this case

## Pass/Fail Criteria

**Pass:**
- The Name field, node YAML and main Yaml view all show an error
- No node is lost

**Fail:**
- A duplicate is accepted, or a node disappears or isn't created without a message

## Notes

- Steps 4–5 fail until the duplicate node name bug (EliteaAI/elitea_issues#TBD) is fixed: today the node disappears after Save (step 4) or isn't created (step 5) with no warning
