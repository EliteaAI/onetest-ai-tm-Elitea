---
id: ELITEA-5572
title: "Excel: English question and local answer columns for a non-English run, none for an English run"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:translation, issue:7365]
requirements: [7365]
---
# ELITEA-5572: Excel: English question and local answer columns for a non-English run, none for an English run

**Module:** Questionnaire (Translation) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7365 · **AC:** AC1

**Objective:** Verify the export columns of a translated run.

**Coverage:**
- "Question (English)" right after "Question"
- "Answer (Hungarian)" right after "Answer (English)"
- Not found: both reasons in the Note column
- English run: no extra columns

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-translation/README.md`
- An uploaded-files source (primary) with about 10 English security and HR policy PDFs (logging and monitoring, background checks, access to systems, physical security, ...)
- Config **QA-Translation**: that primary source; default settings (source language English)
- A finished run of `TD-36_translation_hu.xlsx` (Hungarian) with config QA-Translation (Confirm in review with no change)
- A finished run of any English questionnaire with config QA-Translation

## Test Data

| Field | Value |
|-------|-------|
| Runs | Hungarian run, English run |

See `test-data/questionnaire-translation/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Download the Excel of the Hungarian run and open the Answers sheet. | Columns: Question, Question (English), ..., Answer (English), Answer (Hungarian), References ... |
| 2 | Check the H-5 row. | Answer cells empty; the Note column has the English and the Hungarian reason. |
| 3 | Download the Excel of the English run. | No "Question (English)" and no second answer column. |

## Expected Final State

The export is ready to send in the client's language.

## Pass/Fail Criteria

**Pass:**
- Columns as listed

**Fail:**
- Missing, empty or misplaced local columns
- Extra columns on an English run
