# Test data: Agent Evaluation from chat history (#7483)

Used by ELITEA-5217 to ELITEA-5235 (`tests/elitea-platform/agents/evaluation-from-chat-history/`).

## Accounts and project

| Role | Requirement |
|------|-------------|
| User A | Super Admin (reaches `/admin/app/agent-evaluation`) and Admin of team project **T** |
| User B | A second user who is not a member of T. Added as Viewer (ELITEA-5222) or Editor (ELITEA-5227) and removed afterwards |
| Project T | A **team** project. The scheduled job skips personal projects |

## Shared, env-wide settings

The eval-auto settings (Admin → Agent Evaluation → Configuration) and the input guardrail config apply to the whole environment.
- Save `GET admin/eval_auto/administration` as a baseline before the suite.
- Scope every job to **allow [T]** (`project_scope_mode` allow, `project_ids` [T]).
- Restore the baseline after the suite, and turn T's consent off.

## REST endpoints (the oracle)

| Purpose | Endpoint |
|---------|----------|
| Settings, Run now | `admin/eval_auto/administration` |
| Latest item per agent | `admin/eval_auto_items/administration?project_id=<T>` (filters `mode`, `reason`) |
| One agent's item history | `admin/eval_auto_items/administration/<T>/<app id>` |
| Project consent | `elitea_core/eval_history_consent/prompt_lib/<T>` (GET/PUT `history_evaluation_consent`) |
| Run, results, executions | `eval_run?include=snapshot`, `eval_results`, `eval_case_executions` |
| Chats | `conversation` |

## Agents and stored chats

All agents are simple short-answer agents (any small model, no toolkits). Chats are private chats of User A, created before the job they are used in.

| Agent | Stored turns | Expected (default settings) | Cases |
|-------|--------------|-----------------------------|-------|
| `HE-Traffic` | T1, T2, T3: 2 turns each. TE: 3 turns in a `source=evaluation` chat containing `EVALCHAT-7483` | Scored, sampled 3, eligible 6 | 5219, 5220, 5222, 5235 |
| `HE-Quiet` | Q1: 1 turn | `NO_TRAFFIC`; live in hybrid | 5219, 5221 |
| `HE-EvalOnly` | E1 (`source=evaluation`), E2 (`meta.evaluation_run_id`): 2 turns each | `NO_TRAFFIC`; live in hybrid | 5219, 5221 |
| `HE-Asker` | A1–A3: 1 turn each, left waiting on `ask_user` | `HITL_REQUIRED` | 5219, 5221 |
| `HE-Broken` | B1: 3 turns, every reply `is_error` (message-level model name that does not exist) | `AGENT_BROKEN` | 5223, 5232, 5235 |
| `HE-Mixed` | 1 errored + 3 good turns in 2 chats | Scored from the 3 good turns | 5223 |
| `HE-Edge` | D1, D2: 2 turns each | Boundary of min turns | 5224 |
| `HE-Versioned` | V1, V2 (2 turns each) on v1; v2 is then made default | Version filter | 5225 |
| `HE-Sched` | S1: 3 × `[Scheduled execution triggered]` + 2 real turns | `NO_TRAFFIC` | 5226 |
| `HE-Guard` | G1: 3 good turns (+4 blocked in the case) | Scored, `excluded.guardrail` 4 | 5228 |
| `HE-Ordered` | O1: 5 turns `ORD-1`…`ORD-5` in order | `recent` → ORD-4, ORD-5 | 5229, 5233 |
| `HE-Caps` | C1–C3: 3 turns each | Sampled 6 with caps | 5230 |
| `HE-Sparse` | N1: 1 turn | `NO_TRAFFIC` | 5232 |
| `HE-Pipe` (pipeline) | P1: 2 turns | Never evaluated | 5234 |

## Default history settings

Window 28 days, max turns 10, min turns 3, max 2 turns per conversation, max share per user 0.34, strategy `stratified`, turns from the default version.
With one user the per-user cap is floor(0.34 × 10) = 3; held-back turns fill up to min turns.

## Notes

- **Carry-forward:** a scored agent gets no new item in later jobs. To repeat a job case, create a fresh agent. History reasons (`NO_TRAFFIC`, `AGENT_BROKEN`, `HITL_REQUIRED`) are retried every job.
- **Create fixtures per case:** every job queues every due agent in T, so an agent created early can be scored by another case's job.
- **Overview "By mode":** the count can stay stale until a page reload.
- **Not masked, by design (D15):** personal data inside sampled turns is not masked.
