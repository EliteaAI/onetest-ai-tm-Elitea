---
id: ELITEA-5213
title: "Skill edited from chat shows Settings | Files – N, and the count, tree and open file match the skill page"
priority: critical
type: functional
module: skills
status: draft
execution_type: manual
tags: [feat:skills, eng:frontend, nfr:ui, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7760]
---

# ELITEA-5213: Skill edited from chat shows Settings | Files – N, and the count, tree and open file match the skill page

**Module:** skills · **Priority:** critical · **Type:** functional

**Objective:** Verify that a skill opened for editing from a chat has the `Settings | Files – N` tabs, N and the file tree match the skill page Files tab for the same version, a file opens on click, and a file link in SKILL.md opens the file in Files.

---

## Preconditions

- User is logged in to `{{base_url}}` with the Editor or Admin role in the project.
- Skill A from Test Data exists and is saved, with the files and Instructions from Test Data.
- A chat exists with Skill A (version `base`) added as a participant.

---

## Test Data

| Field | Value |
|-------|-------|
| Skill page URL | `{{base_url}}/app/skills/all/<skill_id>?view=files` |
| Skill A | `chat-files-skill` |
| Skill A files (version `base`) | `references/guide.md`, `scripts/run.py`, `assets/logo.png` (binary), `README.txt` (root) — 4 files |

Skill A Instructions body:

~~~markdown
# Chat files skill

Open [the guide](references/guide.md).
Run scripts/run.py when needed.
~~~

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Skill A on the skill page, click `Files – 4` and note the tree | The tree lists the folders `assets`, `references`, `scripts` first, then `README.txt` |
| 2 | Open the chat, hover Skill A in Participants and click ✎ (Edit) | The edit panel opens, the input shows **Editing…**. The panel has the tabs `Settings` and `Files – 4`; `Settings` is open and shows model, General and Instructions as before |
| 3 | Click `Files – 4` | The tree is the same as on the skill page in step 1 (same items, folders first) |
| 4 | Click `guide.md`, then `logo.png` | `guide.md` opens read-only with the same content as on the skill page. `logo.png` shows the binary card with `Download`, as on the skill page |
| 5 | Open `Settings` and click the `references/guide.md` link in the Instructions (preview) | The Files tab opens with `guide.md` open |

---

## Expected Final State

Skill A and the chat are unchanged.

---

## Pass/Fail Criteria

**Pass:**
- The chat edit panel has `Settings | Files – N`, and N, the tree and the open file match the skill page for the same version.
- A SKILL.md file link opens the file in the Files tab.

**Fail:**
- No Files tab, a wrong count, or a tree/file content that differs from the skill page.
- A file does not open, or the SKILL.md link does nothing or leaves the chat.

---

## Notes

- Covers AC1 and AC2 of EliteaAI/elitea_issues#7760 (grouped: both compare the chat panel with the skill page), plus the "links in SKILL.md" expected behaviour.
- Skill page Files tab baseline: ELITEA-4889, ELITEA-4890 (#7573).
- Steps are based on the issue text; they were not run against a build (no linked PR yet).
