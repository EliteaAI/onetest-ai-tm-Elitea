---
id: ELITEA-5216
title: "Save, Discard and the rest of the chat skill edit panel work as before with the Files tab added"
priority: critical
type: regression
module: skills
status: draft
execution_type: manual
tags: [feat:skills, eng:frontend, nfr:ui, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7760]
---

# ELITEA-5216: Save, Discard and the rest of the chat skill edit panel work as before with the Files tab added

**Module:** skills · **Priority:** critical · **Type:** regression

**Objective:** Verify that adding the Files tab does not change Save, Discard, closing the panel and running the skill in the chat edit panel.

---

## Preconditions

- User is logged in to `{{base_url}}` with the Editor or Admin role in the project.
- Skill A `chat-files-skill` exists and is saved, with files (see ELITEA-5213).
- A chat exists with Skill A added as a participant.

---

## Test Data

| Field | Value |
|-------|-------|
| Skill A | `chat-files-skill` |
| Marker | `CHAT-EDIT-MARKER` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Skill A for editing from the chat, change the Description and add `CHAT-EDIT-MARKER` to the Instructions | Save and Discard become active |
| 2 | Switch to `Files`, then back to `Settings` | The unsaved changes are kept |
| 3 | Click `Discard` and confirm | The changes are removed; Settings shows the saved values |
| 4 | Repeat step 1 and click `Save` | The save succeeds as before. The skill page shows the new Description and Instructions, and the same files |
| 5 | Close the edit panel and send `hello` in the chat | **Editing…** disappears from the input. The skill replies using the saved Instructions |
| 6 | Restore the original Description and Instructions | Skill A is back to its original state |

---

## Expected Final State

Skill A has its original Description, Instructions and files.

---

## Pass/Fail Criteria

**Pass:**
- Save, Discard, tab switching, closing the panel and running the skill behave as on dev; files are not changed by Save.

**Fail:**
- Unsaved changes are lost on tab switch, Save/Discard fail or behave differently, or files are lost or changed after Save.

---

## Notes

- Covers AC5 of EliteaAI/elitea_issues#7760. Skill page equivalent: ELITEA-4892 (#7573).
- Catalog (read-only) participants: ELITEA-4252 — recheck that no edit actions appear on the Files tab for them.
- Steps are based on the issue text; they were not run against a build (no linked PR yet).
