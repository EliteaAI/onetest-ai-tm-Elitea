---
id: ELITEA-4602
title: "Restore modal's file picker accepts .zip in addition to .enc/.sql, and the Chats option block's visibility, enabled/disabled options, and default selection correctly depend on what the uploaded backup file actually contains"
priority: critical
type: functional
module: project-backup-restore
status: draft
execution_type: manual
tags: [feat:backup-restore, feat:skills, r-2.0.8, r-2.0.9]
requirements: [EliteaAI/elitea_issues#6907, EliteaAI/elitea_issues#7477]
---

# ELITEA-4602: Restore modal: file-type acceptance and the Chats block's 3 content-dependent states

**Module:** Project Backup & Restore · **Priority:** Critical · **Type:** Functional

### Preconditions
- A project ("Project A") used to produce 3 backup files ahead of time:
  - **File 1:** back up Project A with **"Do not include chats"** selected.
  - **File 2:** in Project A, create 1 chat (any first message, no attachment), then back up with **"All
    chats without attachments"** selected.
  - **File 3:** in Project A, create 1 chat (any first message), upload 1 file as the user in it, then back
    up with **"All chats with attachments"** selected.
  - **File 4:** in Project A, import a skill from a ZIP with attached files, then back up with **"Do not
    include chats"** + **"Include attachments"**. With backup encryption off this is a plain `.zip`.

### Test Data
File 4 uses a skill with attached files from `test-data/backup-restore-skill-files/` in this repo (see its `README.md`). **Example:** import `backup-check-skill.zip`; then N = 4, and the step 5 line reads `Skill attachments: 4 total, 0 present, 4 uploaded, 0 missing`.

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | Open "Restore from the Backup" on any project. Open the native file picker. Confirm a `.zip.enc` file (File 3) and a skill-attachments backup (File 4, `.zip` or `.zip.enc`) are actually selectable, not filtered out by the dialog. | `.zip.enc` and `.zip` are selectable (in addition to the existing `.enc`/`.sql` support). |
| 2 | Upload **File 1**. | No Chats block is shown at all. Info text reads exactly: **"This backup does not contain chats."** The rest of the modal (Preview only checked by default, Replace unchecked by default, Cancel/Preview buttons) is unchanged from before #6907. |
| 3 | Clear and upload **File 2** instead. | A **Chats** block appears with: **"Do not restore chats"**, **"Restore all chats without attachments"** (both selectable) and **"Restore all chats with attachments"** shown **disabled**, tooltip **"This backup has no attachment files"**. Default selection: **"Restore all chats without attachments"**. An info line reads **"Backup contains 1 chats · 0 attachments"**. |
| 4 | Clear and upload **File 3** instead. | All three Chats options are now enabled. Default selection: **"Restore all chats with attachments"**. Info line reads **"Backup contains 1 chats · 1 attachments (~\<size\>)"**. |
| 5 | Clear and upload **File 4** into a different project, tick **Restore here anyway**, and click **Preview**. | No Chats block ("This backup does not contain chats."). The dry-run result includes the line **"Skill attachments: \<N\> total, 0 present, \<N\> uploaded, 0 missing"**. |

### Expected Final State
The Restore modal's Chats block correctly reflects exactly what each specific uploaded file contains, with the correct default in each of the 3 cases.

### Pass/Fail Criteria
**Pass:** All 5 steps match exactly for all 4 files.
**Fail:** Wrong block visibility, wrong enabled/disabled state, wrong default, `.zip` not selectable in the picker, or no Skill attachments line for File 4.
