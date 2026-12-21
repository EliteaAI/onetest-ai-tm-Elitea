---
id: ELITEA-5661
title: "Changed prompts, models and run settings are really used by runs, chat and the other model features"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:settings, issue:7370]
requirements: [7370]
---
# ELITEA-5661: Changed prompts, models and run settings are really used by runs, chat and the other model features

**Module:** Questionnaire (Settings) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7370 · **AC:** AC2

**Objective:** Verify that every setting changes what the app does, not only the recorded version.

**Coverage:**
- A model per stage (extraction, vision, answering, translation, reviewer, judge, topics, proposals, config builder) is the model that is called: run model used, answer model, and the platform usage analytics
- A marker line added to a prompt shows in the output of that stage
- Run values: questions per call, parallel calls, answer length, results per query, cut-off, window rows, source language, model calls per question, AI reviewer switch
- Question and cost caps pause a run and are read live on Resume; the vision page cap stops a run before any model call
- Chat: earlier turns and labels switches
- Every changed value is reset at the end

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A throwaway config with one document source
- A small English and a small non-English questionnaire, a 2-page scanned PDF
- Access to the project usage analytics (`{{base_url}}/api/v2/usage/analytics/prompt_lib/<project_id>?date_from=…&date_to=…`)

## Test Data

| Field | Value |
|-------|-------|
| Markers | a line like "End every answer text with the marker QA-MARK." added to a prompt |

Use a throwaway config; restore every changed setting with Reset to default.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Note the model call counts of the usage analytics. | Counts per model listed. |
| 2 | Set other models for extraction, answering, translation and the AI reviewer, switch the reviewer on, add a marker line to the understanding, answering, translation and reviewer prompts, set questions per call 1 and answer length short; run the non-English questionnaire. | Run model used and every answer model are the new answering model; queries, answers, translations and review reasons carry the markers; the start event says 1 per call and short. |
| 3 | Read the usage analytics again. | The new models have new calls; the counts match the stages. |
| 4 | Set a question cap below the number of questions and start a run; then clear it and Resume. | The run pauses with "run cap: N questions"; after Resume it finishes. |
| 5 | Set the vision page cap to 1 and run the scanned PDF; raise it and run again with a vision model set. | First run fails naming the pages and the limit; the second reads the questions with the vision model. |
| 6 | Change the judge, proposals and config builder prompts and models, and use each feature. | Each output carries its marker and the analytics show the chosen model. |
| 7 | Switch chat labels off and earlier turns to 0; ask a chat question and a follow-up. | Labels are refused; the follow-up is answered without the earlier question. |
| 8 | Reset every changed setting. | Only settings that were changed before the test differ from the shipped values. |

## Expected Final State

Every setting the page offers changes the app in the way its label says.

## Pass/Fail Criteria

**Pass:**
- Each changed setting shows its effect

**Fail:**
- A stage calls another model than set
- A prompt change has no effect
- A setting stays changed after reset
