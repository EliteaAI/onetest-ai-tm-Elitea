---
id: ELITEA-5555
title: "Restore a backup into its own project reports every skill attachment as present, uploads nothing, and leaves files and instructions unchanged, with or without skill attachments in the backup"
priority: high
type: functional
module: project-backup-restore
status: draft
execution_type: manual
tags: [feat:skills, feat:backup-restore, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7477, EliteaAI/elitea_issues#7722]
---

# ELITEA-5555: Same-project restore keeps skill attachments and instructions

**Module:** Project Backup & Restore · **Priority:** High · **Type:** Functional

### Preconditions
- User is logged in to `{{base_url}}` as a project admin.
- Project A, File W and File N as in ELITEA-5553 (both taken from Project A).

### Test Data
| Variant | Backup | Expected skill line |
|---|---|---|
| With skill attachments | File W | `5 total, 5 present, 0 uploaded, 0 missing` |
| Without skill attachments | File N | `5 total, 5 present, 0 uploaded, 0 missing` (the content is still stored in Project A) |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project A, open **Restore from the Backup** and choose **File W**. | No foreign-data notice, and no merge warning. |
| 2 | Tick **"Replace existing data - do not merge"**. Select **"Do not restore chats"**. Leave **Preview only** ticked and click **Preview**. | **"Dry run finished"**. Chat tables are listed as skipped. **"Skill attachments: 5 total, 5 present, 0 uploaded, 0 missing"**. |
| 3 | Untick **Preview only** and click **Restore**. | **"Restore applied"** with the same skill line. No toast. |
| 4 | Open `backup-check-skill` → `scripts/word_stats.py`, then look at its instructions. | The file opens. The instructions are unchanged, not `***REDACTED***` (#7722). |
| 5 | Repeat steps 1–4 with **File N**. | Same results: 5 present, 0 uploaded, 0 missing. No toast. Files open, and the instructions are unchanged. |
| 6 | Run the agent with the run prompt. | Same answer as the baseline. |

### Expected Final State
Restoring a project from its own backup, with or without skill attachments, changes nothing in its skills.

### Pass/Fail Criteria
**Pass:** Both variants report 5 present / 0 uploaded / 0 missing. Files open, and the instructions are identical to before the restore.
**Fail:** Any file reported missing or uploaded, a file unreadable after the restore, or the instructions changed or redacted.
