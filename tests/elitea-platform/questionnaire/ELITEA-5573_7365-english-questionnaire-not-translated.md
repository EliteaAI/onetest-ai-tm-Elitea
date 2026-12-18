---
id: ELITEA-5573
title: "An English questionnaire skips translation"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:translation, issue:7365]
requirements: [7365]
---
# ELITEA-5573: An English questionnaire skips translation

**Module:** Questionnaire (Translation) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7365 · **AC:** AC4

**Objective:** Verify no translation cost or text for an English run.

**Coverage:**
- Run history: "translation skipped: the questionnaire language is English or unknown"
- No local answer texts
- Translation cost only on non-English runs

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-translation/README.md`
- An uploaded-files source (primary) with about 10 English security and HR policy PDFs (logging and monitoring, background checks, access to systems, physical security, ...)
- Config **QA-Translation**: that primary source; default settings (source language English)
- A finished run of any English questionnaire with config QA-Translation
- A finished run of `TD-36_translation_hu.xlsx` (Hungarian) with config QA-Translation (Confirm in review with no change)

## Test Data

| Field | Value |
|-------|-------|
| Runs | English run, Hungarian run |

See `test-data/questionnaire-translation/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the history of the English run. | "translation skipped" is logged; there is no translating step. |
| 2 | Open its answers. | English text only. |
| 3 | Open the history of the Hungarian run. | A translating step ran; its cost is part of the run cost. |

## Expected Final State

English questionnaires pay nothing for translation.

## Pass/Fail Criteria

**Pass:**
- Skipped and logged

**Fail:**
- A translation step or local text on an English run
