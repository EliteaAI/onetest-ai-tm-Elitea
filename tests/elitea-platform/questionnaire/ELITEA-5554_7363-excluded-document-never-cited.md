---
id: ELITEA-5554
title: "An excluded document is never searched or cited, even for the question it answers best"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answering, issue:7363]
requirements: [7363]
---
# ELITEA-5554: An excluded document is never searched or cited, even for the question it answers best

**Module:** Questionnaire (Answering) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7363 · **AC:** AC2

**Objective:** Verify the config exclusion holds at every search step.

**Coverage:**
- Event "1 exclusions are applied to the search"
- Event "N search hits of excluded documents ... were dropped"
- The patching question is answered from another document or Not found
- No answer of the run cites the excluded document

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
| Question | A-4 "How quickly are critical security patches installed on servers?" |
| Excluded | the patch management document |

See `test-data/questionnaire-answering/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the run events. | "1 exclusions are applied to the search" and the dropped-hits line. |
| 2 | Open A-4. | No reference to the excluded document; answered from another document, or Not found. |
| 3 | Check every answer of the run. | No reference names the excluded document. |

## Expected Final State

Excluded documents never reach an answer.

## Pass/Fail Criteria

**Pass:**
- Excluded document never cited

**Fail:**
- The excluded document cited at any step
