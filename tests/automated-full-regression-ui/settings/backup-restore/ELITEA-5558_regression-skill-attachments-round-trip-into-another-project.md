---
id: ELITEA-5558
title: "[Regression] Skill attachments round trip into another project keeps files, script execution and instructions"
priority: critical
type: regression
module: project-backup-restore
status: draft
execution_type: manual
tags: [feat:skills, feat:backup-restore, regression, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7477, EliteaAI/elitea_issues#7722]
---

# ELITEA-5558: [Regression] Skill attachments round trip into another project

**Module:** Project Backup & Restore · **Priority:** Critical · **Type:** Regression

### Preconditions
- User is logged in to `{{base_url}}` as a project admin of both projects.
- **Project A:** a skill with attached files (a reference file and a Python script), and an agent that uses it.
  Example: import `backup-check-skill.zip`, and create `backup-check-agent` with that skill attached
  (instructions in the test data README).
- **Project B:** a different team project without this skill.

### Test Data
Folder: `test-data/backup-restore-skill-files/` in this repo (see its `README.md`).

| Value | Generic | Example (`backup-check-skill.zip`) |
|---|---|---|
| N | Distinct attached files of the skill | 4 |
| Reference file content | A known line in a reference file | `Code word: BLUE-FALCON-7477` in `references/task-management-guidelines.md` |
| Script output | A known line printed by the script | `RESULT-7477: rows=5 total_points=150` |
| Prompt | A prompt that needs the file and the script | `Use ~backup-check-skill: give the code word and the exact RESULT-7477 line from the script.` |

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project A, **Create a Backup** → **Include attachments** → **Backup**. | A `.zip.enc` (or `.zip`) file downloads. Toast **"Backup downloaded."** |
| 2 | In Project B, **Restore from the Backup** → that file → tick **Restore here anyway** and **Replace existing data - do not merge** → untick **Preview only** → **Restore**. | **"Restore applied"** with **"Skill attachments: N total, 0 present, N uploaded, 0 missing"**. No toast. **Example:** `4 total, 0 present, 4 uploaded, 0 missing`. |
| 3 | In Project B, open the skill. Open its reference file and look at the instructions. | The file opens with its content. The instructions match Project A and are not `***REDACTED***`. **Example:** the file shows `Code word: BLUE-FALCON-7477`. |
| 4 | Start a new chat with the agent and send the prompt. | The answer contains the reference file's value and the script's output. **Example:** `BLUE-FALCON-7477` and `RESULT-7477: rows=5 total_points=150`. |

### Expected Final State
A skill with attached files and a script works in another project after backup and restore.

### Pass/Fail Criteria
**Pass:** 0 missing. The file opens. The instructions are intact. The agent returns both values.
**Fail:** Any file missing or unreadable, the instructions redacted, or the script not run.
