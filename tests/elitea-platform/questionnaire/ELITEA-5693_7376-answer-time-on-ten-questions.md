---
id: ELITEA-5693
title: "Nine of ten typical chat answers arrive within 60 seconds"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:chat, issue:7376]
requirements: [7376, 7710]
---
# ELITEA-5693: Nine of ten typical chat answers arrive within 60 seconds

**Module:** Questionnaire (Chat) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7376 · **Task:** EliteaAI/elitea_issues#7710 · **AC:** AC7

**Objective:** Verify the answer time of the chat on typical questions.

**Coverage:**
- Time from Send until the answer is shown
- Median and slowest answer
- Progress text and Cancel while waiting

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (viewers have no chat)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config with synced policy documents as sources
- No long run is using the workers of the environment

## Test Data

| Field | Value |
|-------|-------|
| Questions | 10 typical questions the documents answer, including 2-3 follow-ups |

Use small synthetic policy documents with made-up facts, so every expected result is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Pick the config, ask the 10 questions one by one and time each from Send until the answer is shown. | While waiting, the progress text and Cancel are shown. Each question ends with an answer, not with an error. |
| 2 | Write down the 10 times; work out the median and the slowest. | At least 9 of the 10 answers took 60 seconds or less. |
| 3 | Record the median, the slowest time and the environment in the test result. | The values are recorded. |

## Expected Final State

Typical answers arrive within about a minute.

## Pass/Fail Criteria

**Pass:**
- 9 of 10 answers within 60 seconds

**Fail:**
- 2 or more answers take longer than 60 seconds
- An answer stays waiting or ends with an error
