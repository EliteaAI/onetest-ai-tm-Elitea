---
id: ELITEA-5214
title: "Skill without files edited from chat shows Files – 0 and the empty state"
priority: high
type: functional
module: skills
status: draft
execution_type: manual
tags: [feat:skills, eng:frontend, nfr:ui, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7760]
---

# ELITEA-5214: Skill without files edited from chat shows Files – 0 and the empty state

**Module:** skills · **Priority:** high · **Type:** functional

**Objective:** Verify that a skill with no files, opened for editing from a chat, shows `Files – 0` and the same empty state as the skill page, without errors.

---

## Preconditions

- User is logged in to `{{base_url}}` with the Editor or Admin role in the project.
- Skill B from Test Data exists and is saved, with no files.
- A chat exists with Skill B added as a participant.

---

## Test Data

| Field | Value |
|-------|-------|
| Skill B | `chat-files-skill-empty` (no files) |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In the chat, open Skill B for editing (✎ in Participants) | The edit panel shows the tabs `Settings` and `Files – 0` |
| 2 | Click `Files – 0` | The empty state "No files yet" is shown, as on the skill page Files tab. No errors or endless loader |
| 3 | Open `Settings` | Model, General and Instructions are shown as before |

---

## Expected Final State

Skill B and the chat are unchanged.

---

## Pass/Fail Criteria

**Pass:**
- `Files – 0` and the empty state are shown; Settings still works.

**Fail:**
- The Files tab is missing, shows a wrong count, is blank, or shows an error.

---

## Notes

- Covers AC3 of EliteaAI/elitea_issues#7760. Skill page empty state: ELITEA-4889 step 6.
- Steps are based on the issue text; they were not run against a build (no linked PR yet).
