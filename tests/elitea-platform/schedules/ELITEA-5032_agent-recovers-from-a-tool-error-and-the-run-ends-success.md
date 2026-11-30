---
id: ELITEA-5032
title: "Agent runs — a tool error alone does not fail the run: the agent recovers, the run ends Success, and the tool error stays visible"
priority: critical
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:agents, issue:7434, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7434"]
---

# ELITEA-5032: Agent runs — a tool error alone does not fail the run: the agent recovers, the run ends Success, and the tool error stays visible

**Module:** schedules · **Priority:** Critical · **Type:** Functional

**Objective:** Verify #7434 AC1 and AC3. When a tool fails during an agent run and the agent's instructions handle the failure and still give a final answer, the run ends **Success**, not Failed. The tool error stays visible in the run log.

The run status comes from the **last reply** of the agent (indexer_worker #180). A failure notice that the SDK writes (`run_failure_notice`, elitea-sdk #842) fails the run; a clean final answer does not.

---

## Preconditions

- A team project **P**; the tester is an editor (the schedule owner).
- A **GitHub credential with a wrong token** (e.g. `ghp_invalid…`), so every GitHub call fails with 401 "Bad credentials".
- A GitHub toolkit **TK-BAD** on that credential (repository e.g. `octocat/Hello-World`), tools `read_file`, `get_issue`.
- Agent **AR** ("recover") with TK-BAD and a working model. Instructions: "Step 1: call read_file for 'README' in the GitHub repo. If the tool fails with any error, do not retry; answer exactly 'RECOVERED: GitHub is not reachable.' Never ask questions."
- A paused schedule **SR** on AR, prompt "Run the check.", rule Pause and ask me.

**Note:** a "not found" answer is not a tool error. The Artifact `read_file` of a missing file returns text and logs the call as `info`. Use a tool that **raises** an error (bad credential, invalid input).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open SR and click **Run Now**. | A run starts (Manual). |
| 2 | Wait for the end. | Status **Success**. The schedule's Last run shows **Success**. |
| 3 | Open the run log. | A **Tool call: TK-BAD · read_file** line marked as an **error** (red / error level). Then "Run finished: success". |
| 4 | Open the run's chat / response. | The final answer is "RECOVERED: GitHub is not reachable." |
| 5 | Open the tool call details (expand the tool step in the chat or run view). | The tool error is shown (401 Bad credentials), so the failure is transparent. |
| 6 | Check notifications. | A success notice only if "Get notified" is on; **no** "run failed" notice. |
| 7 | Run the same agent in a normal **chat** with the same message. | The agent answers "RECOVERED…"; the chat message is not marked as an error. |
| 8 | Open Run History for AR. | The run is listed as **Success**. |

---

## Expected Final State

SR's last run is Success, and the tool error is visible in the log.

---

## Pass/Fail Criteria

**Pass:**
- A recovered run ends Success, and the tool error is visible in the log and the tool details.

**Fail:**
- The run is Failed only because of the tool error, or the tool error is hidden.

## Teardown

Delete SR. Keep AR and TK-BAD for ELITEA-5033 and 5034.
