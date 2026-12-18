---
id: ELITEA-5560
title: "[Regression] Merge restore of a backup with schedules completes and restores the schedules"
priority: critical
type: regression
module: project-backup-restore
status: draft
execution_type: manual
tags: [feat:skills, feat:backup-restore, regression, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7477, EliteaAI/elitea_issues#7801]
---

# ELITEA-5560: [Regression] Merge restore with schedules

**Module:** Project Backup & Restore · **Priority:** Critical · **Type:** Regression

### Preconditions
- User is logged in to `{{base_url}}` as a project admin of both projects.
- **Project S:** an agent with a schedule that has run once (**Run Now**). Example: `bk-agent-schedule` on
  agent `sched-agent`, from the "Schedules" table in the test data README.
- A backup of Project S (any options).
- **Project T:** a different team project with at least 1 agent of its own.

### Test Data
Folder: `test-data/backup-restore-skill-files/` in this repo (see its `README.md`, section "Schedules").

| Value | Generic | Example |
|---|---|---|
| Schedule | Agent schedule that has run once | `bk-agent-schedule`: starting input `Say OK`, every day at 09:00 |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project T, **Restore from the Backup** → the backup → tick **Restore here anyway**. Leave **Replace existing data - do not merge** unticked. Untick **Preview only** and click **Restore**. | **"Restore applied"**. No `column "last_conversation_id" is of type integer but expression is of type text` error. |
| 2 | Open Settings → **Schedules**. | The restored schedule is listed with its name, agent, cron and starting input. Its **Last run** is empty. **Example:** `bk-agent-schedule`, `Say OK`, every day at 09:00. |
| 3 | Open Project T's own agent. | It is unchanged. |

### Expected Final State
A merge restore with schedules succeeds, and the schedules arrive intact.

### Pass/Fail Criteria
**Pass:** No error. The schedule is restored with an empty last run. The target's own agent is unchanged.
**Fail:** Any restore error, or a missing or changed schedule.
