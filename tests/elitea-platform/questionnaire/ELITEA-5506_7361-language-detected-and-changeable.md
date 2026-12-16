---
id: ELITEA-5506
title: "The detected language is shown and the user can change it without a new extraction"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5506: The detected language is shown and the user can change it without a new extraction

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 AC6

**Objective:** Verify automatic language detection and the language change in review and after extraction.

**Coverage:**
- Hungarian Word → language hu
- English → en
- Change in review: label changes (review language), no new model call
- Bad code refused
- Change needs the current review revision
- Event "language changed from hu to de"

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-02-HU_word_questionnaire_HU.docx` (7 Hungarian questions) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the Hungarian Word file to review. | Language shown: **Hungarian** (hu); 7 questions with the Hungarian texts. |
| 2 | Change the language to German in the review. | Label shows German; the run events list "language changed from hu to de"; the questions are **not** extracted again (model call count unchanged). |
| 3 | (API) Send an invalid code, and a change without the review revision. | 400 with a clear message for both. |
| 4 | Confirm the review. | The next steps (answering, translation) use German as the questionnaire language. |

## Expected Final State

Language is detected and editable; extraction is not repeated.

## Pass/Fail Criteria

**Pass:**
- Correct detection
- Change only relabels
- Next steps use the new language

**Fail:**
- Wrong language
- Change re-extracts the questions
- Change is lost after Confirm
