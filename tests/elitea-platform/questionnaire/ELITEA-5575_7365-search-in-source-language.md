---
id: ELITEA-5575
title: "Non-English questions are searched in the source language (English)"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:translation, issue:7365]
requirements: [7365]
---
# ELITEA-5575: Non-English questions are searched in the source language (English)

**Module:** Questionnaire (Translation) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7365 · **AC:** –

**Objective:** Verify a Hungarian or Czech question finds English documents: the search queries are written in the source language.

**Coverage:**
- Setting Search advanced → Source language (default English) decides the query language, not the questionnaire language
- The original question is kept for the answer and the translation
- Answers have English references from the English sources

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
| Example | H-2 "Végeznek háttérellenőrzést ..." → queries like "pre-employment background checks" |

See `test-data/questionnaire-translation/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the details (search queries) of H-1..H-4 of the Hungarian run. | All queries are in English. |
| 2 | Do the same for C-1..C-3 of the Czech run. | All queries are in English. |
| 3 | Check the references. | Each covered question has references from the English policies. |

## Expected Final State

Non-English questionnaires are answered from English sources as well as English ones.

## Pass/Fail Criteria

**Pass:**
- English queries; covered questions answered

**Fail:**
- Queries in Hungarian/Czech with default settings
- Covered questions Not found only because of the language
