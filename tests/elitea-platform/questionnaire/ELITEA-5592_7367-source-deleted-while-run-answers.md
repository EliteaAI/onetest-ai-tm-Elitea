---
id: ELITEA-5592
title: "A source deleted while a run answers with it does not break the run"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:run-history, issue:7367]
requirements: [7367]
---
# ELITEA-5592: A source deleted while a run answers with it does not break the run

**Module:** Questionnaire (Run history) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7367 · **AC:** AC1

**Objective:** Verify that a run whose source is deleted during answering finishes and stays readable.

**Coverage:**
- The admin delete succeeds while the run answers
- The run finishes with no errors and its Excel export
- After it, clone and re-run are refused with the deleted-source message

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Throwaway source S2 (uploaded files) and config C2 using it
- A project admin

## Test Data

| Field | Value |
|-------|-------|
| File | TD-38 (30 questions) so answering takes a few minutes |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As editor start a run R on C2 with TD-38 and confirm the questions. | R is answering. |
| 2 | While R answers, as admin delete S2 and confirm. | Deleted; C2 gets a new version without S2. |
| 3 | Wait for R to finish. | Finished with every question answered or not found, no errors; Excel created. |
| 4 | Click Clone run on R. | Refused: a source of this run was deleted; create a new run. |

## Expected Final State

A running questionnaire is not lost when someone deletes its source.

## Pass/Fail Criteria

**Pass:**
- R finishes and stays readable

**Fail:**
- R fails, hangs or loses answers
