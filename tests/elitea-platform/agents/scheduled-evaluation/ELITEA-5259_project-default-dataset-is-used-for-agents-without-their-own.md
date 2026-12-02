---
id: ELITEA-5259
title: "Project default dataset accepts shared datasets only and is used for agents without their own"
priority: critical
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5259: Project default dataset accepts shared datasets only and is used for agents without their own

**Objective:** Verify Project settings → General → Evaluation → **Default dataset**:
- it offers shared datasets only;
- a private one is refused;
- an agent with two suites, none of them flagged, is evaluated on it (tier `project`) instead of the platform health check.

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A (project admin of T), the live baseline
- T has no project default dataset

## Test Data
| Entity | Value |
|---|---|
| Helper agent | `SE-5259-Data`: owns datasets `SE Shared facts` (**shared**) and `SE Private facts` (not shared) |
| Agent under test | `SE-5259-ProjDef`: suites `SE-5259 suite A` on `SE Set A` and `SE-5259 suite B` on `SE Set B`, neither flagged for auto-evaluation |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Create `SE-5259-Data`; in Evaluate → Datasets create `SE Shared facts` (mark it shared) and `SE Private facts` (not shared), with the cases from the test data | Both datasets listed |
| 2 | Create `SE-5259-ProjDef` with the 2 suites; leave **Include in auto-evaluation** off on both | Suites saved |
| 3 | Project settings → General → **Evaluation** → open **Default dataset** | Options: "None (platform health check)", `SE Shared facts`; `SE Private facts` is **not** offered |
| 4 | Pick `SE Shared facts` | Saved on change; REST `eval_project_default_dataset` → `dataset_id` = SE Shared facts |
| 5 | REST: `PUT eval_project_default_dataset/prompt_lib/<T>` with the private dataset's id | **400**; the default stays SE Shared facts |
| 6 | Admin → Agent Evaluation → **Run now**; wait for it to finish | Job finished |
| 7 | REST: latest item of `SE-5259-ProjDef` | `dataset_tier = project`, scored, with an eval run |
| 8 | REST: that run's snapshot | `dataset_id` = SE Shared facts; cases "What is 2 + 2?", "What is the capital of Italy?" |
| 9 | **Agents** tab: search `SE-5259-ProjDef` | The Dataset column reads "Project default dataset" |

## Expected Final State
T has a shared project default dataset, and an agent without a dataset of its own is evaluated on it.

## Teardown
- Set Default dataset back to **None (platform health check)**
- Delete both agents (their datasets and suites go with them)

## Pass/Fail Criteria

**Pass:**
- Only shared datasets are offered and accepted
- The agent is evaluated on the project default (tier `project`)

**Fail:**
- A private dataset is offered or saved
- The agent runs on the platform health check or on one of its unflagged suites
