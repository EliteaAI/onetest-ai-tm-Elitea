---
id: ELITEA-5268
title: "Non-admin user cannot use the scheduled evaluation API or set the project default dataset"
priority: medium
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5268: Non-admin user cannot use the scheduled evaluation API or set the project default dataset

**Objective:** Verify the access rules:
- `configuration.evaluation.auto.*` is for super_admin / admin in administration mode only, so a project editor gets **403** on every scheduled-evaluation admin endpoint and no admin page;
- in Project settings the Default dataset picker is disabled with the admin hint.

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A, User B (no platform admin role), T
- T has a shared dataset `SE Shared facts` on an agent `SE-5268-Data` (create it in this case)

## Test Data
| Endpoint (as User B) | Method |
|---|---|
| `admin/eval_auto/administration` | GET, PUT `{"fail_threshold": 1}`, POST |
| `admin/eval_auto_items/administration?project_id=<T>` | GET |
| `admin/eval_auto_items/administration/<T>/<agent id>` | GET |
| `admin/eval_auto_dataset/administration` | GET, PUT `{"probes": ["x"]}` |
| `elitea_core/eval_project_default_dataset/prompt_lib/<T>` | PUT `{"dataset_id": <SE Shared facts>}` |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | As User A: create `SE-5268-Data` with the shared dataset `SE Shared facts`; invite User B to T as **Editor** | B is an editor of T |
| 2 | As User B: call every endpoint in the test data | **403** for each; the settings and probes are unchanged (check as User A); no job is started |
| 3 | As User B: open `{{base_url}}/admin/app/agent-evaluation` | No Agent Evaluation tabs or Run now button |
| 4 | As User B: open T → Settings → General → **Evaluation** | The Default dataset picker is disabled, with a hint that only project admins can change it |
| 5 | As User A: remove User B from T | B is not a member |

## Expected Final State
User B changed nothing, and has no access to the environment-wide evaluation.

## Teardown
- Delete `SE-5268-Data`

## Pass/Fail Criteria

**Pass:**
- 403 on every endpoint
- No admin UI, and the picker is disabled for the editor

**Fail:**
- Any endpoint answers 200 to User B
- A setting or job changes
- The picker is enabled for an editor
