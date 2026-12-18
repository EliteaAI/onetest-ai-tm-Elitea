---
id: ELITEA-5570
title: "Every answer is in English and in the questionnaire language; every question has an English version"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:translation, issue:7365]
requirements: [7365]
---
# ELITEA-5570: Every answer is in English and in the questionnaire language; every question has an English version

**Module:** Questionnaire (Translation) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7365 · **AC:** AC1

**Objective:** Verify the two answer texts and the English question text of a non-English run.

**Coverage:**
- Answered/Suggested: English answer and a local answer that differs from it
- Not found: the reason in English and in the local language
- Each question has an English version for reviewers
- The meaning is the same: numbers, sections and Yes/No kept

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-translation/README.md`
- An uploaded-files source (primary) with about 10 English security and HR policy PDFs (logging and monitoring, background checks, access to systems, physical security, ...)
- Config **QA-Translation**: that primary source; default settings (source language English)
- A finished run of `TD-36_translation_hu.xlsx` (Hungarian) with config QA-Translation (Confirm in review with no change)
- A finished run of `TD-37_translation_cs.xlsx` (Czech) with config QA-Translation

## Test Data

| Field | Value |
|-------|-------|
| Covered | H-1..H-4, C-1..C-3 |
| Not covered | H-5, C-4 (office on the Moon) |

See `test-data/questionnaire-translation/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the results of the Hungarian run. | Each Answered/Suggested answer shows English and Hungarian text; the Hungarian text is not a copy of the English one. |
| 2 | Open H-5. | Not found; the reason is shown in English and in Hungarian. |
| 3 | Open the question details. | Each question has its English version. |
| 4 | Compare 2-3 answers in both languages (a translator or a translation tool). | Same facts: numbers (e.g. 10 attempts), section numbers and Yes/No are kept. |
| 5 | Repeat steps 1-2 on the Czech run. | Same for Czech. |

## Expected Final State

The client gets answers in their language and reviewers can read them in English.

## Pass/Fail Criteria

**Pass:**
- Both texts on every answer; Not found reason translated

**Fail:**
- A missing local answer
- Local text identical to English
- Facts differ between the two texts
