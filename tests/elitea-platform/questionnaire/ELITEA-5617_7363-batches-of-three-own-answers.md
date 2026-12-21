---
id: ELITEA-5617
title: "Questions are answered 2-3 per call, each with its own answer"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answering, issue:7363]
requirements: [7363]
---
# ELITEA-5617: Questions are answered 2-3 per call, each with its own answer

**Module:** Questionnaire (Answering) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7363 · **AC:** AC7

**Objective:** Verify the batching of one group and that answers are not mixed.

**Coverage:**
- Event "answering N of N questions with <model>, 3 per call, 4 in parallel, …, at most 3 documents"
- Each question its own text and references
- Questions of one group share a call

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-answering/README.md`
- A small uploaded-files source (primary) with about 10 security and HR policy documents (see the test-data README), one of them about patch management; an additional Jira source with issues about deploying Elitea in a Kubernetes playground
- Config **QA-Answering**: that primary source, then the additional Jira source; exclusion: the patch management document; Max references 3
- A finished run of `TD-32_answering_security.xlsx` with config QA-Answering (Confirm in review with no change)

## Test Data

| Field | Value |
|-------|-------|
| Run | 8 questions of one sheet |

See `test-data/questionnaire-answering/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the run events. | The answering line names 3 per call and the model. |
| 2 | Compare the 8 answers. | Each answers its own question; no text or reference of another question. |

## Expected Final State

Batching saves calls without mixing answers.

## Pass/Fail Criteria

**Pass:**
- Batch event and separate answers

**Fail:**
- An answer about another question
