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
- **Project A:** `backup-check-skill` (2 versions: `base` and `v2`), `backup-check-skill-two`, `backup-plain-skill`
  and agent `backup-check-agent` using all three (see Test Data). 1 chat with 1 attachment. In a chat
  with the agent, the run prompt returns the baseline answer (step 8).
- **File W** from Project A: "All chats with attachments" + "Include attachments" (ELITEA-5553 step 6).
- **Project B:** a different team project that has never had these skills.

### Test Data
| Field | Value |
|---|---|
| Backup | File W (`…-safe-chats-files-<ts>.zip.enc`) |
| Skill `backup-check-skill` | ZIP with `SKILL.md` + `references/task-management-guidelines.md` (contains `Code word: BLUE-FALCON-7477`), `scripts/word_stats.py` (sums the `points` column of a CSV and prints `RESULT-7477: rows=<n> total_points=<sum>`), `templates/report-template.md`, `assets/sample-data.csv` (5 rows, points 10–50). Its instructions: read the reference file and quote the code word, run the script on the CSV, fill in the template. Two versions: `base` and `v2` |
| Skill `backup-check-skill-two` | ZIP with `SKILL.md` + `references/shared-glossary.md` (`RESTORE: GREEN-OTTER-7477 means the files came back after restore.`) + `templates/report-template.md` byte-identical to skill 1's. Instructions: read the glossary and reply with the RESTORE definition |
| Skill `backup-plain-skill` | Created by hand, no files. Instructions: `When this skill is used, reply exactly: PLAIN-SKILL-OK-7477` |
| Agent `backup-check-agent` | Uses all three skills. Instructions: `Use ~backup-check-skill, ~backup-check-skill-two and ~backup-plain-skill exactly as their instructions say. Never guess values; if a file cannot be opened or a script cannot run, report the exact file and error.` |
| Run prompt | `Use all three skills. 1) ~backup-check-skill: give the code word and the exact RESULT-7477 line from the script. 2) ~backup-check-skill-two: give the RESTORE definition. 3) ~backup-plain-skill: give its reply. Answer as a numbered list.` |
| Distinct skill files | 5 |
| Expected code word | `BLUE-FALCON-7477` |
| Expected script line | `RESULT-7477: rows=5 total_points=150` |
| Text that was wrongly redacted (#7722) | `references/task-management-guidelines.md` in the skill instructions |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project B, Settings → Back Up & Restore → **Restore from the Backup**, choose File W. | The file is accepted. The notice **"This data was backed up from project \<A id\>. If you restore it to "\<Project B\>" (project \<B id\>), you will put foreign data into the project."** and the checkbox **"Restore here anyway"** are shown. |
| 2 | Tick **Restore here anyway**. Select **"Restore all chats with attachments"**. Leave **Preview only** ticked and click **Preview**. | **"Dry run finished"**. The result includes **"Attachments: 1 uploaded, 0 failed"** and **"Skill attachments: 5 total, 0 present, 5 uploaded, 0 missing"**. No toast. Project B's Skills page is unchanged. |
| 3 | Untick **Preview only** and click **Restore**. | **"Restore applied"** with the same Chats, Attachments and Skill attachments lines. No warning toast. The button reads **"Restored"**. |
| 4 | In Project B, open Skills. | `backup-check-skill`, `backup-check-skill-two` and `backup-plain-skill` are listed. `backup-check-skill` has both versions, `base` and `v2`. |
| 5 | Open `backup-check-skill` (`v2`, then `base`) → its files. | All 4 files are listed with their nested paths (`assets/`, `references/`, `scripts/`, `templates/`) and every file opens. `references/task-management-guidelines.md` contains `Code word: BLUE-FALCON-7477`. |
| 6 | Look at the **instructions** of `backup-check-skill` and `backup-check-skill-two`. | Both match Project A word for word. `backup-check-skill` still says `Read references/task-management-guidelines.md …` and is **not** `***REDACTED***` (#7722). |
| 7 | Export `backup-check-skill` from Project B. Compare each file with the original ZIP (e.g. sha256). | All 4 attached files are identical to the source. `SKILL.md` contains the full instructions. |
| 8 | In Project B, start a new chat with `backup-check-agent` and send the run prompt. | 1) `BLUE-FALCON-7477` and `RESULT-7477: rows=5 total_points=150`. 2) `GREEN-OTTER-7477 means the files came back after restore.` 3) `PLAIN-SKILL-OK-7477`. Same as in Project A. |
| 9 | Open the restored chat that has the attachment. | The chat and its attachment are present, and the attachment opens. |

### Expected Final State
Project B holds the skills with all their files, the full instructions, and a working agent. The skill attachments and the chat attachment were both carried by the same backup.

### Pass/Fail Criteria
**Pass:** Preview creates nothing, and the restore reports 5 uploaded / 0 missing. Every file opens and is identical to the source. The instructions are intact, and the agent's answer matches the baseline.
**Fail:** Any file missing, unreadable (503/410) or different. Instructions redacted or changed. A version or path dropped. The agent unable to read a file or run the script.
