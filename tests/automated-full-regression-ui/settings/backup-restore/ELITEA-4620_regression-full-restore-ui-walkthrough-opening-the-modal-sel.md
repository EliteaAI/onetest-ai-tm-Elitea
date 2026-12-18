---
id: ELITEA-4620
title: "[Regression] Full Restore UI walkthrough — opening the modal, selecting a file, confirming the Chats block reflects that file's content, running a real restore, and verifying the result summary"
priority: critical
type: regression
module: project-backup-restore
status: draft
execution_type: manual
tags: [feat:backup-restore, feat:skills, regression, r-2.0.8, r-2.0.9]
requirements: [EliteaAI/elitea_issues#6907, EliteaAI/elitea_issues#7477]
---

# ELITEA-4620: [Regression] Restore from the Backup: full E2E UI walkthrough, file-dependent Chats options, and the result summary

**Module:** Project Backup & Restore · **Priority:** Critical · **Type:** Regression

### Preconditions
- A project ("Project A") containing 1 chat: send a first message, then upload 1 file as the user. Back it up
  with **"All chats with attachments"** — this is the file used below. Project A also has 1 skill imported from
  a ZIP with attached files, and the backup uses **"Include attachments"**.
- A second, brand-new project ("Project B") with zero chats, to restore into.

### Test Data
The skill with attached files comes from `test-data/backup-restore-skill-files/` in this repo (see its `README.md`); the chat attachment can be any file. **Example:** import `backup-check-skill.zip` (N = 4) and attach `chat-attachment-7477.txt`; the skill line then reads `Skill attachments: 4 total, 0 present, 4 uploaded, 0 missing`, and in step 6 `references/task-management-guidelines.md` shows `Code word: BLUE-FALCON-7477`.

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project B, click **"Restore from the Backup"**. | Modal "Restore Project Data" opens, showing the description text with Project B's name, **"Choose a backup file"**, **"Preview only (no data is restored yet)"** checked by default, **"Replace existing data - do not merge"** unchecked, Cancel/Preview buttons. After the file is chosen (step 2), the foreign-data notice and **"Restore here anyway"** appear; tick it. With Replace unticked, the merge warning **"Merging a backup of another project can attach its agent and skill versions to this project's own. …"** is shown. |
| 2 | Click "Choose a backup file", select the Preconditions' file. | Filename and size shown. A **Chats** block appears: all 3 restore options enabled (file has attachments), default selection **"Restore all chats with attachments"**, info line **"Backup contains 1 chats · 1 attachments (~\<size\>)"**. |
| 3 | Leave Preview only checked, click **Preview**. | Dry-run result shown with statements/rows/tables plus **"Chats: 1 restored, 0 skipped"** and **"Skill attachments: \<N\> total, 0 present, \<N\> uploaded, 0 missing"**; nothing written yet (confirm Project B's chat count is still 0). |
| 4 | Uncheck **Preview only**, click **Restore**. | Real restore runs; button shows a loading state during the request. Result summary shown, reading in the form: **"Chats: 1 restored, 0 skipped (already exist) · Attachments: 1 uploaded, 0 failed"** and **"Skill attachments: \<N\> total, 0 present, \<N\> uploaded, 0 missing"**, alongside the existing statements/rows/tables line. |
| 5 | Check Project B's chat list and the restored attachment. | The chat now exists in Project B with its 1 message intact; the attachment opens/downloads correctly. |
| 6 | Open the restored skill in Project B and open one of its attached files. | The file opens with its content. |

### Expected Final State
The full Restore UI path — modal open, file-dependent Chats block, Preview dry run, real restore, and the result summary — works correctly end to end.

### Pass/Fail Criteria
**Pass:** Modal text/defaults exact; Chats block correctly reflects the uploaded file; Preview writes nothing; real restore's result summary (Chats, Attachments and Skill attachments lines) matches exactly; the chat, its attachment and the skill's files are genuinely restored and functional.
**Fail:** Any text/default mismatch, Chats block not reflecting the file's real content, Preview writing data, wrong/missing result summary line, or a broken/missing chat or attachment after restore.
