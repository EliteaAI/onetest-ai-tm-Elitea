---
id: ELITEA-5734
title: "A config with answer length Standard and at most 2 documents produces answers of at most 3 sentences citing at most 2 documents"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-style, issue:7975]
requirements: [7975]
---
# ELITEA-5734: A config with answer length Standard and at most 2 documents produces answers of at most 3 sentences citing at most 2 documents

**Module:** Questionnaire (Answer style) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7975 · **AC:** AC1

**Objective:** Verify that the answer length and the number of documents set on a config reach the run and hold for every answer.

**Coverage:**
- Config → Answer settings: Answer length Standard (2 to 3 sentences), Max policies cited 2
- The run event log names the rule used
- Every answer holds both limits
- Documents are counted, not pages or passages

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- At least one source whose documents are synced; several of its documents cover the same topics

## Test Data

| Field | Value |
|-------|-------|
| Source | a policy source with synthetic policy documents |
| Questionnaire | a questionnaire with 8 security questions; at least one has no answer in the source |
| Config | Answer length Standard: 2 to 3 sentences; Max policies cited 2 |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create a config with the source, open Answer settings, set Answer length to Standard: 2 to 3 sentences and Max policies cited to 2, and save. | The config is saved and shows both values after reload (API: answer_settings has answer_length standard and max_references 2). |
| 2 | Start a run of the questionnaire with this config, confirm the review and wait until the run finishes. | The run finishes. |
| 3 | On the run page choose Show events and find the line that starts the answering. | The line names the rule: answer length standard, at most 2 documents. |
| 4 | Open every answered and suggested row. Count the sentences of each answer and the different documents in its references. Several passages or pages of one document count as one document. | Each answer has at most 3 sentences and cites at most 2 documents. Most answers have 2 or 3 sentences. |
| 5 | Read the question that the source cannot answer. | It is Not found. It is not filled with an unrelated document to reach the number of references. |

**Note:** The 2 to 3 sentences are the rule given to the model; a shorter answer is not a failure. An answer longer than 3 sentences must carry the flag Long answer (ELITEA-5736).

## Expected Final State

All answers of the run are inside the two limits of the config.

## Pass/Fail Criteria

**Pass:**
- No answer has more than 3 sentences
- No answer cites more than 2 documents
- The event log names the rule

**Fail:**
- An answer is over a limit and has no flag
- An answer cites more than 2 documents
- The run uses other values than the config
