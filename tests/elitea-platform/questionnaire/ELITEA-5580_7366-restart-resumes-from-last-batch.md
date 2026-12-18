---
id: ELITEA-5580
title: "After a platform or worker restart the run resumes and processes only the unanswered questions"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:long-runs, issue:7366]
requirements: [7366]
---
# ELITEA-5580: After a platform or worker restart the run resumes and processes only the unanswered questions

**Module:** Questionnaire (Long runs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7366 · **AC:** AC2

**Objective:** Verify the checkpoint and lease takeover after a restart.

**Coverage:**
- During the restart the run keeps its stage
- After the restart the run continues by itself in about 1-2 minutes
- Only the unanswered questions are sent
- A batch that was in flight may be sent again; no answered question is lost

## Preconditions

- Logged in to {{base_url}} as a project editor (the user who starts the run)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-long-runs/README.md`
- An uploaded-files source with about 10 English security and HR policy PDFs, and a config **QA-Long** that uses it with default settings (3 questions per call, 4 parallel calls)
- Permission to restart the questionnaire worker or the platform of the test environment

## Test Data

| Field | Value |
|-------|-------|
| File | TD-38, or the large file for a longer window |

See `test-data/questionnaire-long-runs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run, Confirm, wait until some questions are done; note the count. | Answering. |
| 2 | Restart the worker / platform. | The run stays in Answering. |
| 3 | Wait until the platform is back, then 2 more minutes. | The run continues without Resume; the history shows the stage started again and "answering N of M" with N = M minus the questions done before. |
| 4 | Wait for the end and open the answers. | One answer per question; the answers from before the restart are unchanged. |

## Expected Final State

A crash never means starting over.

## Pass/Fail Criteria

**Pass:**
- Resumed by itself; nothing answered twice

**Fail:**
- Run stuck or failed after the restart
- All questions sent again
