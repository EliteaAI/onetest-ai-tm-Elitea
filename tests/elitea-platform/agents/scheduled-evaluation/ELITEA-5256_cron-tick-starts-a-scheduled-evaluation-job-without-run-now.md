---
id: ELITEA-5256
title: "Cron tick starts a scheduled evaluation job without Run now, and the switch stops it"
priority: critical
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5256: Cron tick starts a scheduled evaluation job without Run now, and the switch stops it

**Objective:** Verify that the **Agent Evaluation Scheduling** switch and cron in Admin → Features → Schedules start a job on their own. The job's items and eval runs must be marked as scheduled, and turning the switch off must stop further jobs.

## Preconditions
- Accounts, project T, the live baseline and the REST endpoints: [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md)
- The env-wide settings and the schedule switch are saved as a baseline (restored in Teardown)
- The schedule is **off**: REST `eval_auto_run_enabled = false`

## Test Data
| Field | Value |
|---|---|
| Agents (create in T) | `SE-5256-A`, `SE-5256-B`: the short-answer agent from the test data, no dataset |
| Cron | `* * * * *` (every minute, UTC) |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | As User A, create agents `SE-5256-A` and `SE-5256-B` in T and save them | Both agents exist; neither has an evaluation item yet |
| 2 | Admin → Agent Evaluation → **Configuration**: set the live baseline (Mode Live, Projects = Only the listed projects [T]), **Save** | Settings saved; REST `mode=live`, `project_scope_mode=allow`, `project_ids=[T]` |
| 3 | Note the newest job id: REST `GET admin/eval_auto_items/administration?project_id=<T>` → `job.id` | Job id J0 recorded |
| 4 | Open Admin → **Features** → **Schedules**, expand the **Agent Schedules** card | The card shows the **Agent Evaluation Scheduling Enabled** switch (off); there is no cron field |
| 5 | Turn the switch on | The **Agent Evaluation Scheduling Cron** field appears |
| 6 | Set the cron to `* * * * *` and click **Save** | REST `eval_auto_run_enabled = true`, `eval_auto_run_cron = "* * * * *"` |
| 7 | Don't click Run now. Wait up to 5 minutes, polling the items endpoint | A new job (id > J0) appears with `trigger = scheduled` and `started_by = null` |
| 8 | Turn the switch off and click **Save** | REST `eval_auto_run_enabled = false` |
| 9 | Wait until the job has `finished_at` | `counters.queued = 2`; both agents have a finished item of this job with `trigger = scheduled` |
| 10 | Open each item's eval run: REST `eval_run/prompt_lib/<T>/<eval_run_id>` | `trigger_type = scheduled` |
| 11 | Wait 2 more minutes | No job newer than the one from step 7 |

## Expected Final State
One scheduled job evaluated both agents of T. The schedule is off, and no further job was opened.

## Teardown
- Restore the schedule switch and cron to the baseline (Features → Schedules → Save)
- Restore the Agent Evaluation settings baseline
- Delete agents `SE-5256-A` and `SE-5256-B`

## Pass/Fail Criteria

**Pass:**
- A job starts from the cron alone, with `trigger = scheduled` and no `started_by`
- Items and eval runs are marked `scheduled`
- No job starts after the switch is turned off

**Fail:**
- No job within 5 minutes of turning the switch on
- The job is `manual`, or `started_by` is set
- A job starts after the switch is off (allow for one tick already due at the moment of saving)
