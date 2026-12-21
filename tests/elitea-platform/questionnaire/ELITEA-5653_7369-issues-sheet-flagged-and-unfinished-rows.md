---
id: ELITEA-5653
title: "The Issues sheet lists exactly the flagged and unfinished rows with their reason"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:excel-export, issue:7369]
requirements: [7369]
---
# ELITEA-5653: The Issues sheet lists exactly the flagged and unfinished rows with their reason

**Module:** Questionnaire (Excel export) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7369 · **AC:** AC3

**Objective:** Verify the rows and reasons of the Issues sheet.

**Coverage:**
- Rows with status Suggested, Not found, Error or Pending, or with any flag, and nothing else
- An excluded row is never an issue
- Reason: the status (with the not-found or error reason) and one line per flag in plain words
- A Not found row on Answers has no answer, references or owner; its reason is in Note

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a questionnaire (e.g. TD-38, 30 questions) with Answered, Suggested and Not found answers, several flags and references from a document source and a Jira or Confluence source
- R has Answered rows without flags

## Test Data

| Field | Value |
|-------|-------|
| Run | R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the Issues sheet. | Columns Question No., Group, Question, Status, Flags, Reason, Search step, Feedback, Feedback comment. |
| 2 | Filter the Answers sheet to Suggested, Not found, Error, Pending, then to non-empty Flags. | Together the same question numbers as on Issues. |
| 3 | Read the reasons of a Not found row and of a flagged row. | "Not found: <reason>"; the flag in words (e.g. Page mismatch). |
| 4 | Find the Not found row on Answers. | Answer and References empty; the reason in Note. |

## Expected Final State

Reviewers start with the list of rows that need work.

## Pass/Fail Criteria

**Pass:**
- Issues = flagged or unfinished rows

**Fail:**
- A clean Answered row on Issues
- A flagged row missing
