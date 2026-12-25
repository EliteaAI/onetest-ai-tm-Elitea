---
id: ELITEA-5735
title: "Changing the config to Short and 1 document gives shorter answers with 1 document on a re-run, and the first run does not change"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-style, issue:7975]
requirements: [7975]
---
# ELITEA-5735: Changing the config to Short and 1 document gives shorter answers with 1 document on a re-run, and the first run does not change

**Module:** Questionnaire (Answer style) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7975 · **AC:** AC2

**Objective:** Verify that a change of the answer style is used by a re-run with the latest config version, or by a second config, and only there.

**Coverage:**
- Answer length Short (1 to 2 sentences), Max policies cited 1
- Re-run with the latest version of the config
- The original run keeps its answers
- The same result with a second config

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- A finished run made with Answer length Standard and Max policies cited 2 (see ELITEA-5734); at least one of its answers cites 2 documents

## Test Data

| Field | Value |
|-------|-------|
| Source | a policy source with synthetic policy documents |
| Questionnaire | a questionnaire with 8 security questions; at least one has no answer in the source |
| New values | Answer length Short: 1 to 2 sentences; Max policies cited 1 |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the config of the finished run, set Answer length to Short: 1 to 2 sentences and Max policies cited to 1, and save. | A new config version is saved. The version page names Max policies cited: 1 and Answer length: short. |
| 2 | Open the finished run, tick Select all rows on this page (or Select all <n> filtered), choose Re-run selected, pick Latest version and choose Re-run. | A new run holds the selected questions and starts. |
| 3 | Wait until it finishes, choose Show events and find the line that starts the answering. | The line names the rule: answer length short, at most 1 document. |
| 4 | Open every answered and suggested row. Count the sentences of each answer and the different documents in its references. Several passages or pages of one document count as one document. | Each answer has at most 2 sentences and cites exactly 1 document. |
| 5 | Compare the answers with those of the first run. | The answers are shorter or of the same length, none is longer than 2 sentences, and the rows that cited 2 documents now cite 1. |
| 6 | Open the first run. | Its answers, references and event log are unchanged. |
| 7 | Optionally: create a second config with the same source, Short and 1, and start a run with the same file. | The event log and the answers follow Short and 1, as in steps 3 and 4. |

**Note:** Short allows 1 to 2 sentences, so many answers still have 2 sentences. That is inside the rule. Choosing Same version as the original run keeps the old values.

## Expected Final State

The re-run has short answers with one document each; the first run is as before.

## Pass/Fail Criteria

**Pass:**
- The re-run holds both new limits
- The first run is unchanged

**Fail:**
- The re-run with the latest version uses the old values
- An answer cites 2 documents
- The first run changes
