---
id: ELITEA-5555
title: "Answers avoid negative wording; otherwise they are reworded or flagged"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answering, issue:7363]
requirements: [7363]
---
# ELITEA-5555: Answers avoid negative wording; otherwise they are reworded or flagged

**Module:** Questionnaire (Answering) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7363 · **AC:** AC3

**Objective:** Verify the positive-wording rule: no "not", "however", "but" unless it can't be avoided, then a flag.

**Coverage:**
- Answered/Suggested text has no negative words
- A negative first wording is rewritten once (flag `reworded`)
- Still negative → flag `negative_wording`
- A "no information" phrase about a document is not counted

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-answering/README.md`
- A small uploaded-files source (primary) with about 10 security and HR policy documents (see the test-data README), one of them about patch management; an additional Jira source with issues about deploying Elitea in a Kubernetes playground
- Config **QA-Answering**: that primary source, then the additional Jira source; exclusion: the patch management document; Max references 3
- A finished run of `TD-32_answering_security.xlsx` with config QA-Answering (Confirm in review with no change)
- A finished run of `TD-32b_answering_product.xlsx` on a Jira source with stub issues (summary only)

## Test Data

| Field | Value |
|-------|-------|
| Runs | TD-32 and TD-32b |

See `test-data/questionnaire-answering/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Read every Answered or Suggested answer of the TD-32 run. | No negative words, or a flag. |
| 2 | Read the TD-32b answers (stub issues). | e.g. "leaves open whether …" with flag `reworded`, or "provides no details" with flag `negative_wording`. |

## Expected Final State

Answers read positively, and the exceptions are visible.

## Pass/Fail Criteria

**Pass:**
- No unflagged negative wording

**Fail:**
- "not" / "however" / "but" with no flag
