---
id: ELITEA-5556
title: "Restore without skill attachments into a new project reports the files missing with a toast, shows a clear 'missing' message in the UI and the agent, the next backup flags them, and a restore with attachments fills them in"
priority: critical
type: functional
module: project-backup-restore
status: draft
execution_type: manual
tags: [feat:skills, feat:backup-restore, cross-project, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7477, EliteaAI/elitea_issues#7726, EliteaAI/elitea_issues#7802]
---

# ELITEA-5556: Missing skill attachments: restore report, error message, backup warning and recovery

**Module:** Project Backup & Restore · **Priority:** Critical · **Type:** Functional

### Preconditions
- User is logged in to `{{base_url}}` as a project admin.
- File N and File W from Project A (ELITEA-5553).
- **Project C:** a **new** team project that has never had these skills.

### Test Data
| Field | Value |
|---|---|
| First restore | File N (no skill attachments) |
| Recovery restore | File W (with skill attachments) |
| Missing file to open | `references/task-management-guidelines.md` |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project C, **Restore from the Backup** → File N → tick **Restore here anyway** and **Replace existing data - do not merge**. Select "Do not restore chats" if offered. Click **Preview**. | **"Dry run finished"**. **"Skill attachments: 5 total, 0 present, 0 uploaded, 5 missing (\<paths\>…)"**, listing at most 5 paths and then **"and more"**. No toast. |
| 2 | Untick **Preview only** and click **Restore**. | The restore **completes** (not an error) with the same skill line. Warning toast: **"Restore completed. 5 skill attachment(s) could not be restored."** |
| 3 | Open Skills → `backup-check-skill`. | The skill and its 4 files are listed. The instructions are intact. |
| 4 | Open `references/task-management-guidelines.md`. | It does not open. The message says the file **is missing**: "The stored content of 'references/task-management-guidelines.md' is missing, for example because the project was restored from a backup without skill attachments; upload the file again (to a new version if this one is published) or restore a backup that includes skill attachments". It must **not** say "try again later" (#7726). |
| 5 | Start a chat with `backup-check-agent` and send the run prompt. | The agent says which files are missing, without inventing the code word or the script result. It reports that the content is missing (restored without skill attachments) and that retrying will not help, not that it "could not be fetched right now" (#7726). `PLAIN-SKILL-OK-7477` is still returned. |
| 6 | In Project C, open **Create a Backup** and select **Include attachments**. | Count line: **"5 attached files, 5 cannot be read · ~0 B"** (#7802). |
| 7 | Click **Backup**. | The backup downloads. Warning toast: **"Backup created. 5 skill attachment(s) could not be included."**, not a plain "Backup downloaded." (#7802). |
| 8 | In Project C, **Restore from the Backup** → **File W** → tick **Restore here anyway** and **Replace**, untick Preview, and click **Restore**. | **"Skill attachments: 5 total, 0 present, 5 uploaded, 0 missing"**. No toast. |
| 9 | Open `references/task-management-guidelines.md` again, then run the agent. | The file opens. The agent's answer matches the baseline. |

### Expected Final State
Missing skill attachments are reported clearly at every point (restore result, file view, agent, next backup), and a restore with attachments repairs them.

### Pass/Fail Criteria
**Pass:** The restore completes with 5 missing and the toast. The UI and the agent both say the file is missing, without "try again later". The next backup flags the 5 unreadable files with a count and a toast. The recovery restore uploads all 5 and the files open.
**Fail:** The restore fails or reports no missing files. No toast. A temporary-sounding message ("try again later" / "right now"). The backup counts the missing files as normal with no warning. The recovery restore does not bring the files back.
