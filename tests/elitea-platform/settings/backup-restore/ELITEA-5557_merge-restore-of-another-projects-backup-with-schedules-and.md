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
- **Project S (source):** agent `sched-agent` (instructions `Reply with OK`) with a schedule (any cron, e.g. daily
  09:00, prompt `Say OK`) that was run once with **Run now**. Pipeline `sched-pipeline` with a schedule that has
  **never run**. Skill `backup-check-skill` with its files. If available, a toolkit with an index schedule.
- **Backup S:** from Project S with "Include attachments".
- **Project T (target):** a different team project with its **own** agent `t-agent` and skill `t-skill`
  (instructions `Reply exactly: T-ONLY`).

### Test Data
| Schedule variant | Expected after restore |
|---|---|
| Agent schedule, has run once | Restored. Last run empty |
| Pipeline schedule, never run | Restored |
| Toolkit index schedule (if available) | Restored |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project T, **Restore from the Backup** → Backup S → tick **Restore here anyway**. Leave **Replace existing data - do not merge** unticked. | The merge warning is shown: **"Merging a backup of another project can attach its agent and skill versions to this project's own. Restore it into a new project, or check "Replace existing data - do not merge"."** |
| 2 | Tick **Replace**, then untick it again. | The warning disappears when Replace is ticked and comes back when it is unticked. Leave it **unticked** (merge). |
| 3 | Click **Preview**. | **"Dry run finished"** with no error. The skill attachments line reports 5 uploaded. |
| 4 | Untick **Preview only** and click **Restore**. | **"Restore applied"**. No `insert failed` / `column "last_conversation_id" is of type integer but expression is of type text` error (#7801). |
| 5 | Open Settings → **Schedules**. | The agent, pipeline (and index) schedules are listed with their name, cron, timezone and prompt intact. The agent schedule's last run is **empty**, because its conversation is not part of the restore. |
| 6 | Open Project T's agents and skills. | `t-agent` and `t-skill` are unchanged (same versions, instructions and files). `sched-agent`, `sched-pipeline` and `backup-check-skill` are added as **separate** entities. No version of one is attached to the other (#7506). |
| 7 | Open `backup-check-skill` → any file, then run `t-skill` in a chat. | The restored skill's files open. `t-skill` still replies `T-ONLY`. |

### Expected Final State
The merge restore succeeds with schedules in the backup. Restored schedules are intact without a last-run link, and the target project's own content is untouched.

### Pass/Fail Criteria
**Pass:** No restore error. All schedules restored, with an empty last run. The merge warning behaves as described. The target's own agent and skill are unchanged, and the restored ones are separate and working.
**Fail:** The `last_conversation_id` type error or any insert failure. Schedules missing, or carrying the old last run. Any restored version attached to the target's own entities.
