---
id: ELITEA-5557
title: "Merge restore of another project's backup with schedules and skills completes, restores the schedules without a last run, shows the merge warning, and attaches nothing to the target's own entities"
priority: critical
type: functional
module: project-backup-restore
status: draft
execution_type: manual
tags: [feat:skills, feat:backup-restore, cross-project, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7477, EliteaAI/elitea_issues#7801, EliteaAI/elitea_issues#7506]
---

# ELITEA-5557: Merge restore with schedules and skills into a project with its own content

**Module:** Project Backup & Restore · **Priority:** Critical · **Type:** Functional

### Preconditions
- User is logged in to `{{base_url}}` as a project admin of both projects.
- **Project S (source):** a team project with:
  - an **agent schedule** that has run once (**Run Now**);
  - a **pipeline schedule** that has never run;
  - a **toolkit index schedule**;
  - a skill with attached files.
  Example setup: the "Schedules" table in the test data README for the 3 schedules, and
  `backup-check-skill.zip` for the skill.
- **Backup S:** a backup of Project S with "Include attachments".
- **Project T (target):** a different team project with its **own** agent and skill. Example: agent `t-agent`
  and skill `t-skill` with the instructions `Reply exactly: T-ONLY`.

### Test Data
Folder: `test-data/backup-restore-skill-files/` in this repo (see its `README.md`, section "Schedules").

| Schedule variant | Example in the README | Expected after restore |
|---|---|---|
| Agent schedule, has run once | `bk-agent-schedule` on agent `sched-agent` | Restored. Last run empty |
| Pipeline schedule, never run | `bk-pipeline-schedule` on pipeline `sched-pipeline` | Restored. Never run |
| Toolkit index schedule | `bk-index-schedule` on an Artifact toolkit index | Restored |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project T, **Restore from the Backup** → Backup S → tick **Restore here anyway**. Leave **Replace existing data - do not merge** unticked. | The merge warning is shown: **"Merging a backup of another project can attach its agent and skill versions to this project's own. Restore it into a new project, or check "Replace existing data - do not merge"."** |
| 2 | Tick **Replace**, then untick it again. | The warning disappears when Replace is ticked and comes back when it is unticked. Leave it **unticked** (merge). |
| 3 | Click **Preview**. | **"Dry run finished"** with no error. The Skill attachments line reports every file as uploaded. **Example:** `4 total, 0 present, 4 uploaded, 0 missing` with `backup-check-skill.zip` only. |
| 4 | Untick **Preview only** and click **Restore**. | **"Restore applied"**. No `insert failed` error, and no `column "last_conversation_id" is of type integer but expression is of type text` (#7801). |
| 5 | Open Settings → **Schedules**. | All 3 schedules are listed with their name, What to Run, cron, timezone and starting input intact. The agent schedule's **Last run** is empty, because its run conversation is not part of the restore. |
| 6 | Open Project T's agents and skills. | Project T's own agent and skill are unchanged (same versions, instructions and files). The restored agent, pipeline and skill are added as **separate** entities, and no version of one is attached to the other (#7506). **Example:** `t-agent` and `t-skill` unchanged; `sched-agent`, `sched-pipeline` and `backup-check-skill` added. |
| 7 | Open a file of the restored skill, then use Project T's own skill in a new chat. | The restored file opens. Project T's own skill still answers as before. **Example:** `t-skill` replies `T-ONLY`. |

### Expected Final State
The merge restore succeeds with schedules in the backup. The restored schedules are intact without a last-run link, and the target project's own content is untouched.

### Pass/Fail Criteria
**Pass:** No restore error. All 3 schedules restored, with the agent schedule's last run empty. The merge warning behaves as described. The target's own agent and skill are unchanged, and the restored ones are separate and working.
**Fail:** The `last_conversation_id` type error or any insert failure. A schedule missing, or carrying the old last run. Any restored version attached to the target's own entities.
