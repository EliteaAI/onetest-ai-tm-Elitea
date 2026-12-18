---
id: ELITEA-4619
title: "[Regression] Full Create Backup UI walkthrough — section text, modal defaults, all 3 Chats options' exact filenames, and the 'Backup downloaded.' toast"
priority: critical
type: regression
module: project-backup-restore
status: draft
execution_type: manual
tags: [feat:backup-restore, feat:skills, regression, r-2.0.8, r-2.0.9]
requirements: [EliteaAI/elitea_issues#6907, EliteaAI/elitea_issues#7477]
---

# ELITEA-4619: [Regression] Create Backup: full E2E UI walkthrough, download, and toast

**Module:** Project Backup & Restore · **Priority:** Critical · **Type:** Regression

### Preconditions
- A project ("Project A") containing 1 chat with 1 attachment (upload 1 file as the user after any first
  message).
- Project A also has 1 skill imported from a ZIP with attached files.

### Test Data
The skill with attached files comes from `test-data/backup-restore-skill-files/` in this repo (see its `README.md`); the chat attachment can be any file. **Example:** import `backup-check-skill.zip` (N = 4) and attach `chat-attachment-7477.txt`; the step 2 count line then reads `4 attached files · ~<size>`.

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Go to Settings → General → Back Up & Restore section. Read its description text. | Reads exactly: **"Back up this project's data to be able to restore it, if needed. Your backup will be downloaded as an encrypted file and will include agents, pipelines, toolkits, MCP servers and skills, and optionally all chats with or without their attachments. Credentials, tokens and other secrets will be excluded from this backup file and cannot be restored."** **"Create a Backup"** and **"Restore from the Backup"** buttons are present. |
| 2 | Click **"Create a Backup"**. | Modal "Create Project Backup" opens; "Do not include chats" and "Do not include attachments" selected by default; the Skill attachments count line shows **"\<N\> attached files · ~\<size\>"** and the warning **"Skill attachments will not be in this backup. …"**; Cancel/Backup present; no file downloads yet. |
| 3 | Select **"Do not include chats"**, click Backup. | Button shows **"Preparing..."** and disables while in flight. Downloads `elitea-backup-<id>-<slug>-safe-<ts>.sql.enc` (no `-chats-` segment). Toast **"Backup downloaded."** appears. |
| 4 | Reopen, select **"All chats without attachments"**, click Backup. | Downloads `elitea-backup-<id>-<slug>-safe-chats-<ts>.sql.enc`. Toast **"Backup downloaded."** appears again. |
| 5 | Reopen, select **"All chats with attachments"**, click Backup. | Downloads `elitea-backup-<id>-<slug>-safe-chats-files-<ts>.zip.enc`. Toast **"Backup downloaded."** appears again. |
| 6 | Reopen, select **"Do not include chats"** + **"Include attachments"**, click Backup. | Downloads `elitea-backup-<id>-<slug>-safe-<ts>.zip.enc`: no `-chats` segment, and `.zip` because skill attachments are included. Toast **"Backup downloaded."** |

### Expected Final State
The full Create Backup UI path — section text, modal, all 3 filename patterns, and the download-confirmation toast — works correctly end to end.

### Pass/Fail Criteria
**Pass:** Section/modal text matches exactly; all 4 downloads succeed with the exact correct filename pattern (steps 3–5 with skill attachments left out, step 6 a ZIP with them); the "Backup downloaded." toast appears every time.
**Fail:** Any text mismatch, wrong filename/extension, missing/wrong toast, or any download failing.
