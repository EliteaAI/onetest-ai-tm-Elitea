---
id: ELITEA-5263
title: "UTC launch window holds scheduled jobs, while Run now starts at once"
priority: high
type: functional
module: scheduled-evaluation
status: draft
execution_type: manual
tags: [feat:agent_eval, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#6972"]
---

# ELITEA-5263: UTC launch window holds scheduled jobs, while Run now starts at once

**Objective:** Verify the **Launch window** (UTC) in Admin → Agent Evaluation → Configuration:
- it is saved as entered;
- Run now still launches at once outside it;
- a cron tick outside it opens no job.

## Preconditions
- [test-data/scheduled-agent-evaluation](../../../../test-data/scheduled-agent-evaluation/README.md): User A, T, the live baseline; the schedule switch is off
- The env-wide settings and the schedule are saved as a baseline

## Test Data
| Field | Value |
|---|---|
| Window | From = current UTC hour + 3, To = + 4 (e.g. now 11:05 UTC → 14:00–15:00) |
| Agents | `SE-5263-A`, `SE-5263-B`: short-answer, no dataset |

## Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Create `SE-5263-A` | Saved |
| 2 | Configuration → **Launch window**: read the hint | "Scheduled agents start only inside this window (UTC); Run now starts them at once…" |
| 3 | Enter From / To from the test data, **Save** | REST `window = {start, end}` as entered |
| 4 | **Overview** → **Run now**; wait for it to finish | `SE-5263-A` is scored now (item `trigger = manual`, with an eval run) |
| 5 | Create `SE-5263-B` (due). Turn the schedule on with cron `* * * * *` (Features → Schedules), Save | Switch on |
| 6 | Wait 2.5 minutes | No new job opens (the ticks are outside the window); `SE-5263-B` has no item |
| 7 | Turn the schedule off, Save; wait 70 seconds | Switch off |
| 8 | Clear From / To, **Save** | REST `window = null` |

## Expected Final State
The window gates the scheduled ticks only. Run now ignored it.

## Teardown
- Restore the schedule switch and cron, and the settings baseline
- Delete both agents

## Pass/Fail Criteria

**Pass:**
- The window is saved
- Run now launches outside it
- No scheduled job opens outside it

**Fail:**
- Run now waits for the window
- A scheduled job starts outside the window
- The window is saved with other values
