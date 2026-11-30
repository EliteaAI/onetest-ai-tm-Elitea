---
id: ELITEA-5033
title: "Agent runs — the run is Failed when the agent can't recover: step limit reached, model error, or a failed child agent"
priority: critical
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:agents, issue:7434, issue:7446, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7434", "EliteaAI/elitea_issues#7446"]
---

# ELITEA-5033: Agent runs — the run is Failed when the agent can't recover: step limit reached, model error, or a failed child agent

**Module:** schedules · **Priority:** Critical · **Type:** Functional

**Objective:** Verify #7434 AC2: when the run does not complete, it is still **Failed**. The cases listed in indexer_worker #180: the agent loops on the failing tool until the **step limit**, the **model call** fails, or a **nested child agent** fails.

---

## Preconditions

- As ELITEA-5032: toolkit **TK-BAD** (GitHub, wrong token).
- Agent **AN** ("no recover") with TK-BAD. Instructions: "Call read_file for 'README' in the GitHub repo. If it fails, call it again. Repeat forever. Never write any text answer, only tool calls."
- Agent **AM** (no tools) on a version whose model is broken or unknown (e.g. a model that answers 400 on this env).
- Agent **AP** (parent) with agent **AN** added as a child agent. Instructions: "Ask the child agent to read the README and return its answer."
- Paused schedules **SN** (AN), **SM** (AM), **SP** (AP).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run Now **SN**. Wait for the end. | **Failed**. The run log has one "Tool call: TK-BAD · read_file" error line per call, up to the step limit (25 by default), then "Run finished: failed (…)". |
| 2 | Open SN's run response. | The last message says that the maximum tool iterations were reached. It is marked as an error. |
| 3 | Check the failure reason of step 1. | **Record** the text. On DEV (2026-11-12) it was "The step 'read_file' of github could not be completed…". It does not mention the step limit (minor). |
| 4 | Check notifications. | The owner gets a "run failed" notice with a link. |
| 5 | Run Now **SM**. | **Failed**; the reason names the model step (#7446: never Success after a model error). |
| 6 | Run Now **SP**. | **Failed**: a failed nested child fails the parent. **Record** whether the parent's log shows the child's tool calls (indexer_worker #180 notes that a failed child leaves no `tool_call` event in the parent run). |
| 7 | Change AN's instructions so it gives up after 2 tries and answers "GAVE UP" (a recovery). Run Now SN. | **Success**: a final text answer after errors is a recovery (ELITEA-5032). |

---

## Expected Final State

SN, SM and SP failed with readable reasons; the changed SN succeeded.

---

## Pass/Fail Criteria

**Pass:**
- Every run that did not produce a final answer is Failed, with a reason.

**Fail:**
- A run that hit the step limit, a model error or a failed child ends Success.

## Teardown

Delete SN, SM, SP. Restore AN's instructions.
