---
id: ELITEA-5215
title: "Switching the skill participant version in chat updates the Files count and list"
priority: high
type: functional
module: skills
status: draft
execution_type: manual
tags: [feat:skills, eng:frontend, nfr:ui, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7760]
---

# ELITEA-5215: Switching the skill participant version in chat updates the Files count and list

**Module:** skills · **Priority:** high · **Type:** functional

**Objective:** Verify that when the participant's skill version is changed in the chat, the Files tab of the edit panel shows the count and files of the newly selected version.

---

## Preconditions

- User is logged in to `{{base_url}}` with the Editor or Admin role in the project.
- Skill A from Test Data exists with two versions that have different files.
- A chat exists with Skill A (version `base`) added as a participant.

---

## Test Data

| Field | Value |
|-------|-------|
| Skill A | `chat-files-skill` |
| Version `base` | 4 files: `references/guide.md`, `scripts/run.py`, `assets/logo.png`, `README.txt` |
| Version `v2` | 2 files: `references/guide.md`, `references/extra.md` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Skill A for editing from the chat and click `Files – 4` | The tree shows the 4 files of `base` |
| 2 | Close the edit panel, switch the participant version to `v2` and open it for editing again | The tab shows `Files – 2`; the tree shows only `references/guide.md` and `references/extra.md` |
| 3 | Switch the participant version back to `base` and open Files | `Files – 4` and the files of `base` are shown again; no file from `v2` remains |

---

## Expected Final State

The participant uses version `base`. Skill A versions are unchanged.

---

## Pass/Fail Criteria

**Pass:**
- The count and file list always follow the selected participant version.

**Fail:**
- The files of the previous version are still shown, or the count does not match the selected version.

---

## Notes

- Covers AC4 of EliteaAI/elitea_issues#7760.
- If the version can be switched while the edit panel stays open, also check that the list updates without reopening it.
- Steps are based on the issue text; they were not run against a build (no linked PR yet).
