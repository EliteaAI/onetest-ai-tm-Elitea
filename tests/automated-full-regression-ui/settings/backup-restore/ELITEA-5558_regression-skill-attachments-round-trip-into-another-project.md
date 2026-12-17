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
- **Project A:** `backup-check-skill` (imported from `backup-check-skill.zip`) and agent `backup-check-agent`
  using it (skill and agent as in ELITEA-5554 Test Data).
- **Project B:** a different team project without these skills.

### Steps
| # | Action | Expected Result |
|---|---|---|
| 1 | In Project A, **Create a Backup** → **Include attachments** → **Backup**. | A `.zip.enc` (or `.zip`) file downloads. Toast **"Backup downloaded."** |
| 2 | In Project B, **Restore from the Backup** → that file → tick **Restore here anyway** and **Replace existing data - do not merge** → untick **Preview only** → **Restore**. | **"Restore applied"** with **"Skill attachments: \<N\> total, 0 present, \<N\> uploaded, 0 missing"**. No toast. |
| 3 | In Project B, open `backup-check-skill`. Open `references/task-management-guidelines.md` and check the instructions. | The file opens and contains `Code word: BLUE-FALCON-7477`. The instructions match Project A and are not `***REDACTED***`. |
| 4 | Start a chat with `backup-check-agent` and send: `Use ~backup-check-skill: give the code word and the exact RESULT-7477 line from the script.` | The answer contains `BLUE-FALCON-7477` and `RESULT-7477: rows=5 total_points=150`. |

### Expected Final State
A skill with attached files and a script works in another project after backup and restore.

### Pass/Fail Criteria
**Pass:** 0 missing. The file opens. The instructions are intact. The agent returns both values.
**Fail:** Any file missing or unreadable, the instructions redacted, or the script not run.
