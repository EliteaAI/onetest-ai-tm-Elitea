---
id: ELITEA-5666
title: "Evaluation is admin-only, and wrong input is refused with a clear message"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:evaluation, issue:7371]
requirements: [7371]
---
# ELITEA-5666: Evaluation is admin-only, and wrong input is refused with a clear message

**Module:** Questionnaire (Evaluation) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7371 · **AC:** –

**Objective:** Verify access and the refusals of the evaluation area.

**Coverage:**
- Editors and viewers: every gold-set and evaluation call 403; the page says only project admins can open it
- Refused: a non-Excel file, an empty name, a mapping without number, question and answer, a sample over 200, an unknown gold set
- A sheet with no approved answers is shown under Unscored groups

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- An editor and a viewer of the project
- The gold set G with an added sheet that has no approved answers

## Test Data

| Field | Value |
|-------|-------|
| Files | a Word file, G |

The gold files are built from the answers of one finished run, so every row has a known outcome.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the editor and the viewer open Evaluation and call the gold-set and evaluation API. | The page says only admins; every call 403. |
| 2 | As the admin load a Word file as a gold set. | Refused: only .xlsx files. |
| 3 | Load G with a mapping that names only the number column. | Refused: the mapping needs the number, question and answer columns. |
| 4 | Start an evaluation with 500 answers to check. | Refused: 0 to 200. |
| 5 | Evaluate R against G with the unanswered sheet. | Unscored groups lists that sheet with its question count. |

## Expected Final State

Only admins measure quality; wrong input never creates a gold set.

## Pass/Fail Criteria

**Pass:**
- Access and refusals as described

**Fail:**
- An editor reads the evaluations
- A wrong file creates a gold set
