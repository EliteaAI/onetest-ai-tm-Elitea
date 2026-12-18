---
id: ELITEA-5568
title: "The checks add less than 1 second per question and never change the answer text"
priority: low
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-flags, issue:7364]
requirements: [7364]
---
# ELITEA-5568: The checks add less than 1 second per question and never change the answer text

**Module:** Questionnaire (Answer checks and flags) · **Priority:** Low · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7364 · **AC:** AC5

**Objective:** Verify the checks are code only.

**Coverage:**
- No model, search or database call in the checks
- Run duration per question not visibly longer with flags
- The answer text is not edited by the checks (only the separate rewording step changes it, flag reworded)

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

See `test-data/questionnaire-answer-flags/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Compare the answer duration of a flagged and an unflagged answer of similar length. | No meaningful difference (< 1 s). |
| 2 | Compare a flagged answer text (e.g. Page mismatch) with the Excel cell. | Same text; the flag is only a marker. |

## Expected Final State

Checks are cheap and leave the content to the reviewer.

## Pass/Fail Criteria

**Pass:**
- < 1 s added; text unchanged

**Fail:**
- Checks slow the run
- Text changed by a check
