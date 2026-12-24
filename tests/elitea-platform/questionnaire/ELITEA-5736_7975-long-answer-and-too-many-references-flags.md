---
id: ELITEA-5736
title: "Answers over the limits are flagged Long answer or Too many references, and a stored answer never cites more documents than the limit"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-style, issue:7975]
requirements: [7975]
---
# ELITEA-5736: Answers over the limits are flagged Long answer or Too many references, and a stored answer never cites more documents than the limit

**Module:** Questionnaire (Answer style) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7975 · **AC:** AC3

**Objective:** Verify the guard behind the two limits: the flags are available on the answers list and no stored answer is over the document limit.

**Coverage:**
- Flags long_answer (Long answer) and too_many_references (Too many references), priority Low
- Filtering the answers by these flags
- Documents beyond the limit are dropped from the references

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- Finished runs made with a limit of 1 and of 2 documents (see ELITEA-5734 and ELITEA-5735)

## Test Data

| Field | Value |
|-------|-------|
| Flag names | long_answer, too_many_references |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | API: GET runs/<id>/answers?flag=long_answer on each run. | 200. The list holds only answers flagged long_answer; it is usually empty. |
| 2 | API: GET runs/<id>/answers?flag=too_many_references on each run. | 200. The list holds only answers flagged too_many_references; it is usually empty. |
| 3 | On the run page read Flags in this run and the Flag filter. | A flag that occurs in the run is listed as Long answer or Too many references with its count, and choosing it shows exactly those rows. A flag that no answer has is not offered. |
| 4 | On each run, count the different documents in the references of every answer. | No answer cites more documents than the limit of its config version. |
| 5 | For every answer, compare its number of sentences with the answer length of the run. | Each answer longer than the top of the range (Short 2, Standard 3, Detailed 5) has the flag Long answer. |
| 6 | If a row has one of the two flags, open it. | Long answer: the text is kept as written and is longer than the range. Too many references: the extra documents are not in the references and the number shown is the limit. The review priority from this flag alone is Low. |

**Note:** The limits are stated to the model, so a live answer over them is rare and cannot be forced from the app. A run with no such flag passes when steps 1, 2, 4 and 5 hold.

## Expected Final State

Over-limit answers are marked for the reviewer and the document limit holds in every stored answer.

## Pass/Fail Criteria

**Pass:**
- Both flag filters work
- No answer cites more documents than the limit
- Every over-long answer is flagged

**Fail:**
- An answer cites more documents than the limit
- An answer longer than the range has no flag
- A flag filter returns rows without that flag or an error
