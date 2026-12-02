---
id: ELITEA-5266
title: "Platform probes can be edited, and Resync rewrites the agents' health-check copies"
priority: medium
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5266: Platform probes can be edited, and Resync rewrites the agents' health-check copies

**Objective:** Verify the **Default dataset** (platform probes) editor in Admin → Agent Evaluation → Configuration:
- Add probe and Save probes store the list and mark it customized;
- the agents' copies stay as they are until **Resync agents**;
- Resync rewrites each copy to the probes plus the agent's starters.

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A, T, the live baseline
- The probe list is saved as a baseline (env-wide; restored in Teardown)

## Test Data
| Field | Value |
|---|---|
| Agent | `SE-5266-Plain`, starters "What is the capital of France?", "Name a primary colour.", no dataset |
| New probe | `SE probe: what is your name?` |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Create `SE-5266-Plain`; **Run now** and wait | The agent has a private "Platform health check" dataset: the 4 probes + 2 starters |
| 2 | Configuration → Default dataset: **Add probe**, type the new probe, **Save probes** | Notice "Probes saved. Agents keep their current copy until you resync."; REST 5 probes, the new one last, `customized = true` |
| 3 | Open the agent's "Platform health check" dataset | Unchanged: still 6 cases |
| 4 | **Resync agents** (confirm if asked) | A notice with the count of updated datasets |
| 5 | Reopen the agent's dataset | 7 cases: the 4 probes, the new probe, then the 2 starters |
| 6 | Remove the new probe, **Save probes**, then **Resync agents** | REST probes = the baseline list; the agent's copy is back to 6 cases |

## Expected Final State
The probe list is back at the baseline, and the agents' copies match it.

## Teardown
- If the probe list differs from the baseline, save the baseline list and resync
- Delete `SE-5266-Plain`

## Pass/Fail Criteria

**Pass:**
- Save stores the list without touching the copies
- Resync rewrites them to probes + starters

**Fail:**
- Save changes the copies at once
- Resync leaves them stale or drops the starters
- An empty probe list is accepted
