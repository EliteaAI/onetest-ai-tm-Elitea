---
id: ELITEA-5520
title: "A file that is not a questionnaire (control mapping) gives no questions and a clear result"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5520: A file that is not a questionnaire (control mapping) gives no questions and a clear result

**Module:** Questionnaire (Extraction) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 AC5

**Objective:** Verify a reference workbook (control areas, coverage check, read me) is not turned into a list of questions.

**Coverage:**
- Taxonomy rows are not questions
- Coverage check and Read Me tabs
- Run result: 0 questions with a message, or the run stops before answering

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-24_control_mapping_not_questionnaire.xlsx` |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the file. | 0 questions (or a few, flagged for review) and a message that no questions were found; the skipped report lists the rows. |
| 2 | Try to confirm the review. | Confirm is not possible with 0 questions, or the run ends with a clear message. |

## Expected Final State

Non-questionnaires do not create answer work.

## Pass/Fail Criteria

**Pass:**
- 0 questions or a clear stop

**Fail:**
- Control areas turned into questions and answered
