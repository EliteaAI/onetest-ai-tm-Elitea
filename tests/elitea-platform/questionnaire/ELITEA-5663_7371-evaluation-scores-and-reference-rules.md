---
id: ELITEA-5663
title: "An evaluation scores coverage, references (two documents, page ±1, section), not-found agreement and gaps"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:evaluation, issue:7371]
requirements: [7371]
---
# ELITEA-5663: An evaluation scores coverage, references (two documents, page ±1, section), not-found agreement and gaps

**Module:** Questionnaire (Evaluation) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7371 · **AC:** AC2, AC3

**Objective:** Verify the scores of an evaluation and the reference rules.

**Coverage:**
- Coverage: answered or suggested among questions with an approved answer
- Reference accuracy: the cited references that are acceptable; page within ±1 or the same section; either of two documents
- Flag rate and error rate over the run
- Not-found agreement, false not-found, false positive
- Gaps are never scored; the app's answers to gaps are counted
- Unmatched gold and run questions
- Worst questions

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- The gold set G of ELITEA-5662 and run R

## Test Data

| Field | Value |
|-------|-------|
| Expected | the planned outcome of each row of G |

The gold files are built from the answers of one finished run, so every row has a known outcome.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Choose G and R, leave the judge off and click Start. | An evaluation opens with Scores. |
| 2 | Compare coverage, reference accuracy, flag rate, not-found agreement, false not-found and false positive with the planned rows. | Each value equals the count of the planned rows (e.g. 25 of 26 covered). |
| 3 | Check the row with two documents where the run cites only the second. | Reference right. |
| 4 | Check a page one off, a page far off, another document and a different section. | Right, missed, missed, missed. |
| 5 | Read Worst questions and the gaps line. | False positive, false not-found and reference misses listed; gaps not scored, the app's answers to gaps counted. |

## Expected Final State

The scores show how good the answers of a run are.

## Pass/Fail Criteria

**Pass:**
- Every score equals the planned count

**Fail:**
- A gap is scored
- A reference rule is not applied
