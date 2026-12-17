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
- From Project A (with `backup-check-skill`): one backup with **"Do not include attachments"** (File N) and one
  with **"Include attachments"** (File W).
- **Project C:** a new team project.

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project C, restore **File N** (tick **Restore here anyway** and **Replace**, untick **Preview only**, **Restore**). | The restore completes with **"Skill attachments: \<N\> total, 0 present, 0 uploaded, \<N\> missing (\<paths\>)"**. Toast **"Restore completed. \<N\> skill attachment(s) could not be restored."** |
| 2 | Open `backup-check-skill` → `references/task-management-guidelines.md`. | The message says the stored content **is missing** and suggests uploading the file again or restoring a backup that includes skill attachments. No "try again later". |
| 3 | Restore **File W** into Project C the same way. | **"\<N\> total, 0 present, \<N\> uploaded, 0 missing"**. No toast. |
| 4 | Open the same file again. | It opens. |

### Expected Final State
Missing skill attachments are reported clearly and can be repaired by a restore that includes them.

### Pass/Fail Criteria
**Pass:** Missing files are reported with a toast, and the message says "missing". The second restore uploads them and the file opens.
**Fail:** A restore error, no missing report or toast, a "try again later" message, or the files still missing after the second restore.
