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
- **Project A:** team project with skill `backup-check-skill` (imported from `backup-check-skill.zip`) and
  skill `backup-check-skill-two` (imported from `backup-check-skill-two.zip`), so 5 distinct attached files.
  Has at least 1 chat with 1 attachment.
- **Project B:** team project with 1 skill created by hand (no attached files), e.g. `b-only-plain-skill`.

### Test Data
| Field | Value |
|---|---|
| URL | `{{base_url}}/app/` |
| Project A | 5 distinct skill attached files (~1 KB) |
| Project B | skills, no attached files |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project B, go to Settings → Back Up & Restore → **Create a Backup**. Look at the section below **Chats**. | A section titled **"Skill attachments"** with two options, in this order: **"Do not include attachments"** (selected) and **"Include attachments"**. Count line: **"No files attached to skills"**. |
| 2 | Hover over **"Include attachments"**. | The option is disabled. Tooltip: **"No files are attached to this project's skills"**. No "will not be in this backup" warning is shown. Close the modal. |
| 3 | In Project A, open **Create a Backup**. Do not change anything. | **"Do not include attachments"** is selected. Count line: **"5 attached files · ~1.0 KB"**. A warning is shown: **"Skill attachments will not be in this backup. Restored into another project, its skills list their attached files, but the files cannot be opened."** |
| 4 | Select **"All chats with attachments"** and **"Include attachments"**. | The skill warning disappears. The estimated size grows by the skill attachments' size. Each note sits under its own section. |
| 5 | Close the modal and open it again. | Both options are back to their defaults: "Do not include chats" and "Do not include attachments". |
| 6 | Select **"All chats with attachments"** + **"Include attachments"** and click **Backup**. | Toast **"Backup downloaded."** File: `elitea-backup-<id>-<slug>-safe-chats-files-<ts>.zip.enc` (`.zip` when backup encryption is off). Keep it as **File W** (with skill attachments). |
| 7 | Open the modal again. Select **"Do not include chats"** + **"Do not include attachments"**, open the browser DevTools → Network, and click **Backup**. | File: `elitea-backup-<id>-<slug>-safe-<ts>.sql.enc`, a plain SQL backup, not a ZIP. The backup request carries `include_skill_files=none`. Keep it as **File N** (no skill attachments). |
| 8 | Copy the backup request URL from step 7, change `include_skill_files=none` to `include_skill_files=abc`, and open it. | The response is an error: `{"ok": false, "error": "unknown include_skill_files option"}`. No file downloads. |

### Expected Final State
The Skill attachments section reflects the project's attached files. The default leaves them out with a clear warning, and each option produces the right file type. Files W and N are ready for ELITEA-5554 to 5556.

### Pass/Fail Criteria
**Pass:** The labels, order, default, count line, tooltip and warning match exactly. "Include attachments" gives a `.zip`/`.zip.enc`, and "Do not include" gives a `.sql`/`.sql.enc`. An unknown option value is rejected.
**Fail:** Wrong default or order, a missing or wrong warning or tooltip, "Include" selectable on a project without attached files, the wrong file type for either option, or an unknown option value accepted.
