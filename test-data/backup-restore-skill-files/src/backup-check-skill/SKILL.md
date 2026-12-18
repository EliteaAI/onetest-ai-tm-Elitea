---
name: backup-check-skill
description: Test skill for EL-7477. Reads its reference file and runs its Python script on its sample data.
---

# Backup check skill

When this skill is used:

1. Read `references/task-management-guidelines.md` and quote its **code word** exactly.
2. Run the Python script `scripts/word_stats.py` with `assets/sample-data.csv` as its only argument. Report the exact line the script prints that starts with `RESULT-7477`.
3. Fill in `templates/report-template.md` with the code word and the script result, and reply with the filled report only.

Do not guess any value. If a file cannot be opened or the script cannot run, say exactly which file failed and the error you got.
