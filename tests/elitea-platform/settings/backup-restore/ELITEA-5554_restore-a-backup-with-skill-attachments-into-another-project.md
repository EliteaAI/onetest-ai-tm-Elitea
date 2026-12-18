---
id: ELITEA-5554
title: "Restore a backup with skill attachments into another project: files are uploaded, open with identical content, the agent reads them and runs the script, and the instructions are kept"
priority: critical
type: functional
module: project-backup-restore
status: draft
execution_type: manual
tags: [feat:skills, feat:backup-restore, cross-project, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7477, EliteaAI/elitea_issues#7722]
---

# ELITEA-5554: Cross-project restore carries skill attachments, and the skills keep working

**Module:** Project Backup & Restore · **Priority:** Critical · **Type:** Functional

### Preconditions
- User is logged in to `{{base_url}}` as a project admin of both projects.
- **Project A (source):** a team project with:
  - a skill with attached files, including a reference file and a Python script, and **2 versions**;
  - a second skill whose attached files include one file identical to a file of the first skill;
  - a skill without files;
  - an agent that uses all three skills;
  - 1 chat with 1 attachment.
  Example setup: "Source project setup (Project A)" in the test data README. Before the backup, the agent's
  answer to the run prompt matches the baseline.
- **File W:** a backup of Project A with "All chats with attachments" + "Include attachments" (ELITEA-5553 step 6).
- **Project B (target):** a different team project that has never had these skills.

### Test Data
Folder: `test-data/backup-restore-skill-files/` in this repo (see its `README.md`).

| Value | Generic | Example |
|---|---|---|
| N | Distinct attached files in the backup | 5 (`report-template.md` is shared by both skills and stored once) |
| Skill with files | Skill with a reference file and a script, 2 versions | `backup-check-skill`, versions `base` and `v2` |
| Reference file | A file whose content the agent must quote | `references/task-management-guidelines.md` → `Code word: BLUE-FALCON-7477` |
| Script | A Python script with a known output | `scripts/word_stats.py` on `assets/sample-data.csv` → `RESULT-7477: rows=5 total_points=150` |
| Agent / prompt | Agent using the skills, and a prompt that needs the files | `backup-check-agent` and the run prompt from the README |
| Instructions text that was wrongly redacted (#7722) | Instructions containing `sk-` + 16 or more characters inside a word | `Read references/task-management-guidelines.md …` |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project B, Settings → Back Up & Restore → **Restore from the Backup**, choose File W. | The file is accepted. The notice **"This data was backed up from project \<A id\>. If you restore it to "\<Project B\>" (project \<B id\>), you will put foreign data into the project."** and the checkbox **"Restore here anyway"** are shown. |
| 2 | Tick **Restore here anyway**. Select **"Restore all chats with attachments"**. Leave **Preview only** ticked and click **Preview**. | **"Dry run finished"**. The result includes the chat attachments line and **"Skill attachments: N total, 0 present, N uploaded, 0 missing"**. No toast. Project B's Skills page is unchanged. **Example:** `Attachments: 2 uploaded, 0 failed · Skill attachments: 5 total, 0 present, 5 uploaded, 0 missing`. |
| 3 | Untick **Preview only** and click **Restore**. | **"Restore applied"** with the same Chats, Attachments and Skill attachments lines. No warning toast. The button reads **"Restored"**. |
| 4 | In Project B, open Skills. | Every skill of the backup is listed, and each one has all its versions. **Example:** `backup-check-skill` (`base` and `v2`), `backup-check-skill-two`, `backup-plain-skill`. |
| 5 | Open each version of the skill with files → its files. | All files are listed with their nested paths and every file opens. **Example:** `assets/sample-data.csv`, `references/task-management-guidelines.md`, `scripts/word_stats.py`, `templates/report-template.md`, and the reference file shows `Code word: BLUE-FALCON-7477`. |
| 6 | Open the instructions of every restored skill. | They match Project A word for word. None is `***REDACTED***` (#7722). **Example:** `backup-check-skill` still says `Read references/task-management-guidelines.md …`. |
| 7 | Export the skill with files from Project B and compare each attached file with the source (e.g. sha256 against the files in `src/`). | Every attached file is identical to the source. `SKILL.md` contains the full instructions. |
| 8 | In Project B, start a new chat with the agent and send the run prompt. | The answer matches the baseline from Project A. **Example:** 1) `BLUE-FALCON-7477` and `RESULT-7477: rows=5 total_points=150` 2) `GREEN-OTTER-7477 means the files came back after restore.` 3) `PLAIN-SKILL-OK-7477`. |
| 9 | Open the restored chat that has the attachment. | The chat and its attachment are present, and the attachment opens. **Example:** `chat-attachment-7477.txt`. |

### Expected Final State
Project B holds the skills with all their files and versions, the full instructions, and a working agent. The skill attachments and the chat attachment were both carried by the same backup.

### Pass/Fail Criteria
**Pass:** Preview creates nothing, and the restore reports N uploaded / 0 missing. Every file opens and is identical to the source. The instructions are intact, and the agent's answer matches the baseline.
**Fail:** Any file missing, unreadable or different. Instructions redacted or changed. A version or path dropped. The agent unable to read a file or run the script.
