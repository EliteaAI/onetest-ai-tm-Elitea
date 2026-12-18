---
id: ELITEA-5553
title: "Create Backup: the Skill attachments section shows the right default, count, warning and disabled state, and each option downloads the right file type"
priority: high
type: functional
module: project-backup-restore
status: draft
execution_type: manual
tags: [feat:skills, feat:backup-restore, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7477]
---

# ELITEA-5553: Create Backup: Skill attachments section, options and download type

**Module:** Project Backup & Restore · **Priority:** High · **Type:** Functional

### Preconditions
- User is logged in to `{{base_url}}` as a project admin.
- **Project A:** a team project whose skills have attached files (skills imported from a ZIP), and at least
  1 chat with 1 attachment. Example setup: "Source project setup (Project A)" in the test data README.
- **Project B:** a team project that has skills, but none with attached files (skills created by hand only).
  Example: one skill created by hand, e.g. `backup-plain-skill`.

### Test Data
Folder: `test-data/backup-restore-skill-files/` in this repo (see its `README.md`).

| Value | Generic | Example (with `backup-check-skill.zip` + `backup-check-skill-two.zip`) |
|---|---|---|
| N | Number of distinct attached files of Project A's skills | 5 |
| Size | Total size of those files | ~1.0 KB |
| Chat attachment | Any file attached in a chat | `chat-attachment-7477.txt` |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project B, go to Settings → Back Up & Restore → **Create a Backup**. Look at the section below **Chats**. | A section titled **"Skill attachments"** with two options, in this order: **"Do not include attachments"** (selected) and **"Include attachments"**. Count line: **"No files attached to skills"**. |
| 2 | Hover over **"Include attachments"**. Close the modal. | The option is disabled. Tooltip: **"No files are attached to this project's skills"**. No "will not be in this backup" warning is shown. |
| 3 | In Project A, open **Create a Backup**. Do not change anything. | **"Do not include attachments"** is selected. Count line: **"N attached files · ~\<size\>"**. A warning is shown: **"Skill attachments will not be in this backup. Restored into another project, its skills list their attached files, but the files cannot be opened."** **Example:** `5 attached files · ~1.0 KB`. |
| 4 | Select **"All chats with attachments"** and **"Include attachments"**. | The skill warning disappears. The estimated size grows by the skill attachments' size. Each note sits under its own section. |
| 5 | Close the modal and open it again. | Both options are back to their defaults: "Do not include chats" and "Do not include attachments". |
| 6 | Select **"All chats with attachments"** + **"Include attachments"** and click **Backup**. | Toast **"Backup downloaded."** The file is a ZIP: `elitea-backup-<id>-<slug>-safe-chats-files-<ts>.zip.enc` (`.zip` when backup encryption is off). Keep it as **File W**. **Example:** `elitea-backup-763-project-backup-test-safe-chats-files-20261123-142139.zip.enc`. |
| 7 | Open the modal again. Select **"Do not include chats"** + **"Do not include attachments"**. Open the browser DevTools → Network and click **Backup**. | The file is a plain SQL backup, not a ZIP: `elitea-backup-<id>-<slug>-safe-<ts>.sql.enc`. The backup request carries `include_skill_files=none`. Keep it as **File N**. **Example:** `elitea-backup-763-project-backup-test-safe-20261123-142354.sql.enc`. |
| 8 | Copy the backup request URL from step 7, change `include_skill_files=none` to an unknown value (e.g. `include_skill_files=abc`), and open it. | The response is an error and no file downloads: `{"ok": false, "error": "unknown include_skill_files option"}`. |

### Expected Final State
The Skill attachments section reflects the project's attached files. The default leaves them out with a clear warning, and each option produces the right file type. Files W and N can be used by ELITEA-5554 to 5556.

### Pass/Fail Criteria
**Pass:** The labels, order, default, count line, tooltip and warning match. "Include attachments" gives a `.zip`/`.zip.enc`, and "Do not include" gives a `.sql`/`.sql.enc`. An unknown option value is rejected.
**Fail:** Wrong default or order, a missing or wrong warning or tooltip, "Include" selectable on a project without attached files, the wrong file type for either option, or an unknown option value accepted.
