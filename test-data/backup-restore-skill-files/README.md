# Test data: project backup and restore carry skill files (#7477)

Test data for the cases in:

- `tests/elitea-platform/settings/backup-restore/`: ELITEA-5553 to ELITEA-5557
- `tests/automated-full-regression-ui/settings/backup-restore/`: ELITEA-5558 to ELITEA-5560
- the updated 2.0.8 cases ELITEA-4596, ELITEA-4602, ELITEA-4619 and ELITEA-4620

Repo path: `test-data/backup-restore-skill-files/` in `EliteaAI/onetest-ai-tm-Elitea`. No secrets.

These files live outside `tests/` on purpose: the index builder reads every `.md` under `tests/` as a test case.

## How the cases use this data

The steps and expected results in the cases are **generic**: they work with any skill that has attached files. The files here are the **worked example**. Each case says what the generic value is (for example "N = the number of distinct attached files") and what it is with this data (N = 5). With this data, the agent answers are exact, so a pass or fail is easy to see.

## Files

| File | What it is | Used by |
|---|---|---|
| `backup-check-skill.zip` | Skill **backup-check-skill** with 4 attached files: a reference, a Python script, a CSV and a template | All cases |
| `backup-check-skill-two.zip` | Skill **backup-check-skill-two** with 2 attached files. Its `templates/report-template.md` is byte-identical to skill 1's, so it is stored once | 5553–5557, 4602 |
| `chat-attachment-7477.txt` | A small text file to attach in a chat, so the backup also carries a chat attachment | 5553, 5554, 4619, 4620 |
| `src/` | The unzipped content of both ZIPs, for reading or rebuilding them | — |

Rebuild a ZIP by zipping its folder under `src/`, so the folder name is the top level inside the ZIP (for example `backup-check-skill/SKILL.md`).

### `backup-check-skill.zip`

| Path in the skill | Content |
|---|---|
| `SKILL.md` | Instructions: read `references/task-management-guidelines.md` and quote its code word, run `scripts/word_stats.py` on `assets/sample-data.csv` and report the `RESULT-7477` line, fill in `templates/report-template.md`. Never guess a value |
| `references/task-management-guidelines.md` | Contains `Code word: BLUE-FALCON-7477` |
| `scripts/word_stats.py` | Sums the `points` column of a CSV and prints `RESULT-7477: rows=<n> total_points=<sum>` |
| `assets/sample-data.csv` | 5 rows, points 10, 20, 30, 40, 50 |
| `templates/report-template.md` | `Code word`, `Script result`, `Status` placeholders |

The instructions mention `task-management-guidelines`. Before the #7722 fix, a safe backup replaced the whole instructions with `***REDACTED***` because of that text. The cases check the instructions survive.

### `backup-check-skill-two.zip`

| Path in the skill | Content |
|---|---|
| `SKILL.md` | Instructions: read `references/shared-glossary.md` and reply with the RESTORE definition |
| `references/shared-glossary.md` | `RESTORE: GREEN-OTTER-7477 means the files came back after restore.` |
| `templates/report-template.md` | Same bytes as skill 1's |

### Expected numbers with this data

| Value | With both ZIPs | With `backup-check-skill.zip` only |
|---|---|---|
| Distinct attached files (N) | **5** | **4** |
| Create Backup count line | `5 attached files · ~1.0 KB` | `4 attached files · ~<size>` |
| Restore into another project | `Skill attachments: 5 total, 0 present, 5 uploaded, 0 missing` | `4 total, 0 present, 4 uploaded, 0 missing` |

A skill with 2 versions (`base` and `v2`) has 2 file rows per file, but the counts are of distinct files, so N stays the same.

## Created by hand (copy-paste)

**Skill `backup-plain-skill`** (no files). Skills → Create:
- Name: `backup-plain-skill`
- Description: `Plain skill without files for backup tests`
- Instructions:
```
When this skill is used, reply exactly: PLAIN-SKILL-OK-7477
```

**Agent `backup-check-agent`.** Agents → Create, attach the skills `backup-check-skill`, `backup-check-skill-two` and `backup-plain-skill`, instructions:
```
You are a test agent for project backup and restore. Use ~backup-check-skill, ~backup-check-skill-two and ~backup-plain-skill exactly as their instructions say. Never guess values; if a file cannot be opened or a script cannot run, report the exact file and error.
```

**Run prompt** (send in a new chat with the agent):
```
Use all three skills. 1) ~backup-check-skill: give the code word and the exact RESULT-7477 line from the script. 2) ~backup-check-skill-two: give the RESTORE definition. 3) ~backup-plain-skill: give its reply. Answer as a numbered list.
```

**Expected answer** (the baseline):
1. `BLUE-FALCON-7477` and `RESULT-7477: rows=5 total_points=150`
2. `GREEN-OTTER-7477 means the files came back after restore.`
3. `PLAIN-SKILL-OK-7477`

Start a new chat each time: an agent may reuse earlier answers from the same chat instead of reading the files.

## Source project setup (Project A)

1. Team project. Skills → **Import** `backup-check-skill.zip`, then `backup-check-skill-two.zip`. The import preview lists each skill's files.
2. Open `backup-check-skill` → **Save as new version** `v2`. The skill now has 2 versions, `base` and `v2`, both with the files.
3. Create `backup-plain-skill` and `backup-check-agent` as above.
4. In a new chat with the agent, send the run prompt: the answer must match the baseline before you take any backup.
5. In a chat, attach `chat-attachment-7477.txt` and send any message.

## Backups made from Project A

| Name in the cases | Create Backup options | File |
|---|---|---|
| **File W** (with skill attachments) | Chats: **All chats with attachments**; Skill attachments: **Include attachments** | `elitea-backup-<id>-<slug>-safe-chats-files-<ts>.zip.enc` |
| **File N** (no skill attachments) | Chats: **Do not include chats**; Skill attachments: **Do not include attachments** | `elitea-backup-<id>-<slug>-safe-<ts>.sql.enc` |

With backup encryption off, the `.enc` suffix is missing (`.zip` / `.sql`). A backup with skill attachments is always a ZIP.

## Schedules (ELITEA-5557, ELITEA-5560)

Create them in the source project, from **Settings → Schedules → +** (pick the agent, pipeline or toolkit index in **What to Run**) or from the agent or pipeline editor's **Schedules** section:

| Schedule | What to Run | Setup |
|---|---|---|
| `bk-agent-schedule` | Agent `sched-agent` (instructions `Reply with OK`) | Starting input `Say OK`, Builder: every day at 09:00. Save, then **Run Now** once and wait for the run to finish |
| `bk-pipeline-schedule` | Any pipeline, e.g. `sched-pipeline` with one LLM node | Every day at 09:00. Save and never run it |
| `bk-index-schedule` | A toolkit index (e.g. an Artifact toolkit with one indexed file) | Every day at 09:00. Save |

Before the #7801 fix, a merge restore of a backup with any of these failed with `column "last_conversation_id" is of type integer but expression is of type text`.
