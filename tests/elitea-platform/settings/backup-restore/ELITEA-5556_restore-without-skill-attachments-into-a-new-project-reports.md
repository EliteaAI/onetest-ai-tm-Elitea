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
- **Project A:** a team project whose skills have attached files, and an agent that uses them. Example setup:
  "Source project setup (Project A)" in the test data README.
- Two backups of Project A (README "Backups made from Project A", or ELITEA-5553 steps 6–7):
  **File N** ("Do not include attachments") and **File W** ("Include attachments").
- **Project C:** a **new** team project that has never had these skills.

### Test Data
Folder: `test-data/backup-restore-skill-files/` in this repo (see its `README.md`).

| Value | Generic | Example |
|---|---|---|
| N | Distinct attached files of Project A's skills | 5 |
| Missing file to open | Any attached file of a skill | `references/task-management-guidelines.md` of `backup-check-skill` |
| Agent / prompt | Agent using the skills, and a prompt that needs the files | `backup-check-agent` and the run prompt from the README |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project C, **Restore from the Backup** → File N → tick **Restore here anyway** and **Replace existing data - do not merge**. Select "Do not restore chats" if offered. Click **Preview**. | **"Dry run finished"**. **"Skill attachments: N total, 0 present, 0 uploaded, N missing (\<paths\>)"**: at most 5 paths are listed, then **"and more"**. No toast. **Example:** `5 total, 0 present, 0 uploaded, 5 missing (assets/sample-data.csv, assets/sample-data.csv, references/shared-glossary.md, references/task-management-guidelines.md, references/task-management-guidelines.md and more)` (a path repeats once per skill version). |
| 2 | Untick **Preview only** and click **Restore**. | The restore **completes** (not an error) with the same skill line. Warning toast: **"Restore completed. N skill attachment(s) could not be restored."** **Example:** `Restore completed. 5 skill attachment(s) could not be restored.` |
| 3 | Open Skills → a skill with files. | The skill and its files are listed. The instructions are intact. |
| 4 | Open one of its attached files. | It does not open. The message says the file **is missing** and how to recover: "The stored content of '\<path\>' is missing, for example because the project was restored from a backup without skill attachments; upload the file again (to a new version if this one is published) or restore a backup that includes skill attachments". It must **not** say "try again later" (#7726). **Example:** `<path>` = `references/task-management-guidelines.md`. |
| 5 | Start a new chat with the agent and send the run prompt. | The agent names the missing files and does not invent their content. It says the content is missing (restored without skill attachments) and that retrying will not help. It does not say "could not be fetched right now" (#7726). A skill without files still answers. **Example:** no `BLUE-FALCON-7477` or `RESULT-7477` line; `PLAIN-SKILL-OK-7477` is returned. |
| 6 | In Project C, open **Create a Backup** and select **Include attachments**. | Count line: **"N attached files, N cannot be read · ~0 B"** (#7802). **Example:** `5 attached files, 5 cannot be read · ~0 B`. |
| 7 | Click **Backup**. | The backup downloads. Warning toast: **"Backup created. N skill attachment(s) could not be included."**, not a plain "Backup downloaded." (#7802). |
| 8 | In Project C, **Restore from the Backup** → **File W** → tick **Restore here anyway** and **Replace**, untick Preview, and click **Restore**. | **"Skill attachments: N total, 0 present, N uploaded, 0 missing"**. No toast. |
| 9 | Open the same file again, then in a new chat send the run prompt. | The file opens. The agent's answer matches the baseline. **Example:** see "Expected answer" in the README. |

### Expected Final State
Missing skill attachments are reported clearly at every point (restore result, file view, agent, next backup), and a restore with attachments repairs them.

### Pass/Fail Criteria
**Pass:** The restore completes with N missing and the toast. The UI and the agent both say the file is missing, without "try again later". The next backup flags the N unreadable files with a count and a toast. The recovery restore uploads all N and the files open.
**Fail:** The restore fails or reports no missing files. No toast. A temporary-sounding message ("try again later" / "right now"). The backup counts the missing files as normal with no warning. The recovery restore does not bring the files back.
