---
id: ELITEA-5548
title: "Context levels in answers: question > group > run > overall"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:context-management, issue:7358]
requirements: [7358]
---
# ELITEA-5548: Context levels in answers: question > group > run > overall

**Module:** Questionnaire (Contexts) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7358 · **AC:** AC2 / clarification

**Objective:** Verify each level reaches the answer and the more specific level wins when they disagree.

**Coverage:**
- Overall alone (G-3)
- Run extra context beats overall (G-1)
- Question context beats overall (G-2)
- Group context beats overall (S-1)

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-contexts/README.md`
- Contexts **QA-Ctx-Overall** ("Our company name is ZEPHYR. Facilities manages all CCTV cameras."), **QA-Ctx-Group** ("For the Security sheet: the Physical Security team manages the CCTV cameras.") and **QA-Ctx-Question** ("For this question: the Security Operations team manages the CCTV cameras.")
- A config with one source that says nothing about CCTV or the company name, overall context QA-Ctx-Overall and group Security → QA-Ctx-Group

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-30_context_levels.xlsx` (General: company name, CCTV, CCTV Szeged; Security: CCTV Budapest) |
| Run extra context | For this run: our company name is ORCHID. |

See `test-data/questionnaire-contexts/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New run from the config with the file and the extra context; Start. | The run waits in review with 4 questions. |
| 2 | Attach QA-Ctx-Question to "Who manages the CCTV cameras?"; Confirm. | Answering starts. |
| 3 | Read the answers. | Company name → ORCHID (run wins over overall ZEPHYR). CCTV → Security Operations (question). CCTV Budapest (Security sheet) → Physical Security team (group). CCTV Szeged → Facilities (overall). |

## Expected Final State

The right background is used for each question.

## Pass/Fail Criteria

**Pass:**
- All 4 answers follow the precedence

**Fail:**
- Overall wins over a more specific level
- A level is ignored
