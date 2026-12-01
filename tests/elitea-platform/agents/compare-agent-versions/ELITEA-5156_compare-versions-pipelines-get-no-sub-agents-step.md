---
id: ELITEA-5156
title: "Compare Versions — Pipeline comparison keeps its own steps and gets no Sub-agents step"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7179, "feat: agent-publishing", "feat: agent-studio"]
requirements: ["EliteaAI/elitea_issues#7179", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5156: Compare Versions — Pipeline comparison keeps its own steps and gets no Sub-agents step

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify that the sub-agent loading added for agents is not applied to pipelines.

**Coverage:**
- A pipeline with an agent node and a nested pipeline: only the existing pipeline steps
- The YAML and run settings steps still render

## Preconditions
- Pipeline `PIPE-Compare` with 2 versions. Both versions contain an agent node (linked to `Helper`) and a nested pipeline node, and the versions differ in YAML.

## Test Data
| Field | Value |
|-------|-------|
| Pipelines page | `{{base_url}}/app/pipelines` |
| Pipeline | `PIPE-Compare` (`v1`, `v2`) |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `PIPE-Compare` → ⋮ → **Compare versions** → select the other version → **Compare** | The wizard opens |
| 2 | Read the step indicator | The existing pipeline steps only. No **Sub-agents** step |
| 3 | Open each step | The YAML diff and run settings / schedules render as before, with no errors |
| 4 | Check the browser console and the network (optional) | No version-detail requests for the `Helper` sub-agent are triggered by the compare |

## Expected Final State
The pipeline compare is unchanged by #7179.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- No Sub-agents step, and all pipeline steps work

**Fail:**
- A Sub-agents step appears for a pipeline, or the pipeline steps break
