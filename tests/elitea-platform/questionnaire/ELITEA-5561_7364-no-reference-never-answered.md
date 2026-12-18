---
id: ELITEA-5561
title: "An answer with no reference is never Answered or Suggested"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-flags, issue:7364]
requirements: [7364]
---
# ELITEA-5561: An answer with no reference is never Answered or Suggested

**Module:** Questionnaire (Answer checks and flags) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7364 · **AC:** AC1

**Objective:** Verify that code, not the model, decides: an answer whose citations are all lost becomes Not found with the flag no_reference.

**Coverage:**
- Every Answered/Suggested answer has at least one reference
- Exception: a Suggested answer from background context only, flag context_only
- No reference left → Not found, the text kept as a note, reason "no reference cited", flag no_reference (high)
- All citations to excluded documents → Not found, reason "the cited documents are excluded"

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-answer-flags/README.md`
- A small uploaded-files source (primary) with about 10 security and HR policy PDFs with numbered sections (see the test-data README), one of them about patch management; an additional Jira source with issues about deploying Elitea in a Kubernetes playground
- Config **QA-Flags**: that primary source, then the additional Jira source; exclusion: the patch management document; Max references 1; Answer length short
- A finished run of `TD-34_answer_flags.xlsx` with config QA-Flags (Confirm in review with no change)

## Test Data

| Field | Value |
|-------|-------|
| Run | TD-34 with QA-Flags |
| Other runs | any finished runs of the project |

See `test-data/questionnaire-answer-flags/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open every answer of the run with status Answered or Suggested. | Each has at least one reference, or the flag Context only. |
| 2 | Filter the answers by flag No reference (if any). | Each is Not found, its text shown as a note, reason "no reference cited", priority high. |
| 3 | Repeat on 2-3 older finished runs. | No Answered or Suggested answer without a reference. |

## Expected Final State

Answers without evidence never look approved.

## Pass/Fail Criteria

**Pass:**
- No Answered/Suggested answer without a reference or context_only

**Fail:**
- An Answered or Suggested answer with 0 references and no context_only flag
- no_reference on a status other than Not found
