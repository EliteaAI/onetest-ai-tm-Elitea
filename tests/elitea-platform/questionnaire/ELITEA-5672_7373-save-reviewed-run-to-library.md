---
id: ELITEA-5672
title: "A reviewed export of a finished run is saved to the answer library with answer, references, approver and date"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-library, issue:7373]
requirements: [7373]
---
# ELITEA-5672: A reviewed export of a finished run is saved to the answer library with answer, references, approver and date

**Module:** Questionnaire (Answer library) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7373 · **AC:** AC1

**Objective:** Verify that approved answers of a run can be saved to the library.

**Coverage:**
- Save to library section on the run page of a finished run
- Upload the reviewed Excel export of that run
- Each row with an answer and a reference in the run sources becomes an entry
- Skipped: a blank or "not found" answer, a row with no reference left, a reference to a document outside the run sources
- Entry fields: question, answer, references (document, pages, version at approval), approved by, approved at
- The same question saved again updates its entry (saved vs updated counts)
- A confidential run cannot be saved

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A throwaway config C with a throwaway source S of a few small policy documents
- A finished run R of C with about 10 English questions
- The Excel export of R, edited by a reviewer into E1

## Test Data

| Field | Value |
|-------|-------|
| E1 | 8 rows with a confirmed or corrected answer and a document; 1 row set to "not found"; 1 row with the documents cell emptied |
| Expected | saved 8, skipped 2 |

The policy documents are small synthetic files made for the test, so every expected answer is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open R, find Save to library and upload E1. | Saved 8, updated 0, skipped 2. |
| 2 | Open Library in the app menu. | 8 new entries; each shows the question, answer, references with pages, Approved by (the uploader) and the date. |
| 3 | Change one answer in E1 and upload it again. | Saved 0, updated 8, skipped 2; the changed entry shows the new answer and a new date. |
| 4 | Try Save to library on a confidential finished run. | Refused; nothing is saved. |

## Expected Final State

Only reviewed answers with a valid reference reach the library, each with its approver and date.

## Pass/Fail Criteria

**Pass:**
- Counts and entry fields as described

**Fail:**
- A not found or reference-less row is saved
- An entry lacks its approver, date or document version
