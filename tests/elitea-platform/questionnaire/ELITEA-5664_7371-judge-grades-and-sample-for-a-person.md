---
id: ELITEA-5664
title: "The AI judge grades answers Correct, Partly correct or Wrong and lists a sample for a person to check"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:evaluation, issue:7371]
requirements: [7371]
---
# ELITEA-5664: The AI judge grades answers Correct, Partly correct or Wrong and lists a sample for a person to check

**Module:** Questionnaire (Evaluation) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7371 · **AC:** AC2

**Objective:** Verify the judge grades and the spot-check sample.

**Coverage:**
- Grades 2/1/0 with a reason; Correct, Partly correct and Wrong shares
- Gaps and intended not found rows are not judged
- A sample of judged answers with question, approved answer, answer, grade and reason
- The same sample seed for every evaluation of a gold set
- Reviewer feedback counts next to the scores

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- The gold set G and run R; G has one approved answer that contradicts the run and one that is more detailed than the run answer

## Test Data

| Field | Value |
|-------|-------|
| Sample | 10 |

The gold files are built from the answers of one finished run, so every row has a known outcome.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start an evaluation of R with Grade the answers with the judge model on and 10 answers to check. | Judge grades with shares. |
| 2 | Read the contradicting and the more detailed rows. | Wrong and Partly correct, each with a reason. |
| 3 | Read Answers for a person to check. | 10 judged answers with all five columns. |

## Expected Final State

The judge grades can be checked by a person.

## Pass/Fail Criteria

**Pass:**
- Grades and sample as described

**Fail:**
- A gap is judged
- No reason given
