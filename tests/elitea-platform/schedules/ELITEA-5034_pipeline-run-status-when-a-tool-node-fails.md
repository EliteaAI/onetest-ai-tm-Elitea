---
id: ELITEA-5034
title: "Pipeline runs — status when a toolkit node fails: Failed when the failure is the last step, and the expected rule when later nodes still answer"
priority: high
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:pipelines, issue:7434, issue:7303, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7434", "EliteaAI/elitea_issues#7303"]
---

# ELITEA-5034: Pipeline runs — status when a toolkit node fails: Failed when the failure is the last step, and the expected rule when later nodes still answer

**Module:** schedules · **Priority:** High · **Type:** Functional

**Objective:** Verify the #7434 status rule for **pipelines**: the run status comes from the last reply of the run. Check both shapes of a pipeline with a failing toolkit node. This also guards #7303 (a pipeline tool error must not hide behind Success).

**Open question for the PO (seen on DEV, 2026-11-30):** pipeline **P1** (toolkit node fails → LLM node "Say OK" → END) ends **Success**, because the last node gives a clean answer. #7303 expected **Failed** for a pipeline tool error. The pipeline has no error edge or handling, so the LLM node does not "recover"; it runs anyway. Decide which status is right.

---

## Preconditions

- Toolkit **TK-BAD** (GitHub with a wrong token, ELITEA-5032), linked to both pipelines.
- Pipeline **P1**: node "Read README" (toolkit TK-BAD, `read_file`, `file_path` = README) → node "Answer" (LLM, task "Say OK") → END.
- Pipeline **P2**: node "Read README" (same) → END.
- Paused schedules **S1** (P1) and **S2** (P2), run mode **Prompt**, prompt "Run".

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run Now **S2** (the failing node is the last step). | **Failed**. Log: "Pipeline started", "Tool call: TK-BAD · read_file" (error), "Run finished: failed (…)". The last message shows the tool error (401 Bad credentials) and is marked as an error. |
| 2 | Run Now **S1** (the failing node is followed by an LLM node). | **Record** the status. DEV 2026-11-30: **Success**, last message "OK", with the tool error in the log. Expected: per the PO decision above (Failed per #7303, unless the pipeline handles the error). |
| 3 | In S1's run log. | The tool call is logged at **error** level (AC3: tool errors stay visible). |
| 4 | Run P1 and P2 in a normal chat. | **Record** whether the chat answer is marked as an error for P2. |

---

## Expected Final State

The pipeline run status follows the agreed rule, and the tool error is always visible in the log.

---

## Pass/Fail Criteria

**Pass:**
- P2 fails. P1 matches the agreed rule. The tool error is visible in both.

**Fail:**
- P2 ends Success, or the tool error is not visible.

## Teardown

Delete S1 and S2.
