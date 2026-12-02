---
id: ELITEA-5264
title: "Agent whose owner lost project access is Not Evaluated with OWNER_UNAVAILABLE"
priority: high
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5264: Agent whose owner lost project access is Not Evaluated with OWNER_UNAVAILABLE

**Objective:** Verify that the scheduled evaluation runs as the author of the agent's default version. When that user is no longer a member of the project, the agent is reported **OWNER_UNAVAILABLE** with no run, and the Owner column shows that user.

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A (admin of T), User B (not a member of T), the live baseline

## Test Data
| Field | Value |
|---|---|
| Agent | `SE-5264-ByB`, created by **User B** |
| User B role in T | Editor (steps 1–3), then removed |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | As User A: Project settings → **Teammates** → invite User B to T as **Editor** | B is a member of T |
| 2 | As User B: create agent `SE-5264-ByB` in T (short-answer, no dataset) | The default version's author is User B |
| 3 | As User A: Admin → Agent Evaluation → **Run now**; wait for it to finish | `SE-5264-ByB` is scored; item `owner_id` = User B |
| 4 | As User B: create a version `v2` of the agent and make it the default | Default version v2, author User B |
| 5 | As User A: remove User B from T | B is not a member of T |
| 6 | **Run now**; wait for it to finish | The job finishes |
| 7 | REST: the agent's latest item | `not_evaluated` / `OWNER_UNAVAILABLE`, "The agent owner cannot run it…", `owner_id` = User B, `eval_run_id = null` |
| 8 | **Agents** tab: search `SE-5264-ByB` | Not Evaluated, Reason "Owner cannot run it", Owner column = User B's id |

## Expected Final State
The agent is held as Not Evaluated because its run identity has no access, and nothing ran under that user.

## Teardown
- Delete `SE-5264-ByB` (as User A)
- User B stays outside T

## Pass/Fail Criteria

**Pass:**
- OWNER_UNAVAILABLE with no run
- The owner shown is the version author

**Fail:**
- The agent is run (as B or as User A)
- The reason is wrong, or the job fails
