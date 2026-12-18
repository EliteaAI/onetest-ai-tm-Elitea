---
id: ELITEA-5559
title: "[Regression] Restore without skill attachments reports them missing with a clear message, and a later restore with attachments fills them in"
priority: high
type: regression
module: project-backup-restore
status: draft
execution_type: manual
tags: [feat:skills, feat:backup-restore, regression, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7477, EliteaAI/elitea_issues#7726]
---

# ELITEA-5559: [Regression] Missing skill attachments after restore, and recovery

**Module:** Project Backup & Restore · **Priority:** High · **Type:** Regression

### Preconditions
- User is logged in to `{{base_url}}` as a project admin.
- **Project A:** a skill with attached files. Example: import `backup-check-skill.zip`.
- Two backups of Project A: **File N** with **"Do not include attachments"** and **File W** with
  **"Include attachments"** (README "Backups made from Project A").
- **Project C:** a new team project.

### Test Data
Folder: `test-data/backup-restore-skill-files/` in this repo (see its `README.md`).

| Value | Generic | Example (`backup-check-skill.zip`) |
|---|---|---|
| N | Distinct attached files of the skill | 4 |
| File to open | Any attached file | `references/task-management-guidelines.md` |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project C, restore **File N**: tick **Restore here anyway** and **Replace**, untick **Preview only**, click **Restore**. | The restore completes with **"Skill attachments: N total, 0 present, 0 uploaded, N missing (\<paths\>)"**. Toast **"Restore completed. N skill attachment(s) could not be restored."** **Example:** `4 total, 0 present, 0 uploaded, 4 missing (…)`. |
| 2 | Open the skill → an attached file. | The message says the stored content **is missing** and suggests uploading the file again or restoring a backup that includes skill attachments. It does not say "try again later". |
| 3 | Restore **File W** into Project C the same way. | **"N total, 0 present, N uploaded, 0 missing"**. No toast. |
| 4 | Open the same file again. | It opens with its content. **Example:** `Code word: BLUE-FALCON-7477`. |

### Expected Final State
Missing skill attachments are reported clearly and are repaired by a restore that includes them.

### Pass/Fail Criteria
**Pass:** The missing files are reported with a toast, and the message says "missing". The second restore uploads them and the file opens.
**Fail:** A restore error, no missing report or toast, a "try again later" message, or the files still missing after the second restore.
