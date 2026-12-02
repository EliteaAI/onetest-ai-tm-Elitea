---
id: ELITEA-5258
title: "Agents that need a person or have a broken credential are Not Evaluated with a reason, and the job still ends"
priority: critical
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5258: Agents that need a person or have a broken credential are Not Evaluated with a reason, and the job still ends

**Objective:** Verify the pre-flight fallback. An agent that can ask the user a question is **HITL_REQUIRED**, and an agent whose toolkit credential is gone is **AGENT_BROKEN**. Neither is run, the job still finishes, other agents are scored, and the dashboard lists both under Not Evaluated with the reason.

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A, project T, the live baseline

## Test Data
| Agent | Setup | Expected |
|---|---|---|
| `SE-5258-Asker` | Short-answer agent with the internal tool **Ask user** turned on | `not_evaluated` / `HITL_REQUIRED`, "The agent can ask the user a question" |
| `SE-5258-NoCred` | Short-answer agent with an MCP toolkit whose credential is deleted (steps 1–3) | `not_evaluated` / `AGENT_BROKEN`, "Toolkit "SE-5258 MCP" has no usable credential for the owner" |
| `SE-5258-Ok` | Short-answer agent | Scored (control) |
| MCP server URL | `https://example-server.modelcontextprotocol.io/mcp` | |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In T → **Credentials**, create an **MCP login** credential `se-5258-cred` with the MCP server URL; don't share it | Credential saved |
| 2 | In T → **Toolkits**, create an MCP toolkit `SE-5258 MCP` with that URL and the credential `se-5258-cred`; select the tool `echo` | Toolkit saved |
| 3 | Create `SE-5258-NoCred` with toolkit `SE-5258 MCP` attached, then delete the credential `se-5258-cred` | Agent saved; the credential is gone |
| 4 | Create `SE-5258-Asker` (Ask user tool on) and `SE-5258-Ok` | Agents saved |
| 5 | Admin → Agent Evaluation → **Overview** → **Run now**; wait for the job to finish | The job gets `finished_at`; `counters.queued = 3` |
| 6 | REST: latest items of the 3 agents | Asker: HITL_REQUIRED; NoCred: AGENT_BROKEN with the toolkit named; both with `eval_run_id = null`. Ok: passed / warning / failed with a run |
| 7 | **Agents** tab: project filter = T, Status = **Not Evaluated** | Exactly the Asker and NoCred rows (= REST `status=not_evaluated` for T); their Reason cells read "Needs human approval" and "Agent is broken" |
| 8 | **Run now** again without changing anything; wait for it to finish | `counters.queued = 0`, `blocked = 2` (both reasons wait for a new default version), `carried_forward = 1` |

## Expected Final State
Both agents are reported as Not Evaluated with a specific reason, no run was spent on them, and the job completed normally.

## Teardown
- Delete the 3 agents and the toolkit `SE-5258 MCP`

## Pass/Fail Criteria

**Pass:**
- The specific reason codes and details, with no eval run
- The job finishes, and the control agent is scored
- The dashboard shows them separately under Not Evaluated, and a repeat job holds them as blocked

**Fail:**
- The job fails, hangs or stays open
- An unevaluable agent is run, or is reported Passed / Failed
- The reason is `OTHER` or missing
