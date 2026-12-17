---
id: ELITEA-5552
title: "Joined context over the limit: overall cut first, then group; warning in the run"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:context-management, issue:7358]
requirements: [7358]
---
# ELITEA-5552: Joined context over the limit: overall cut first, then group; warning in the run

**Module:** Questionnaire (Contexts) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7358 · **AC:** clarification

**Objective:** Verify the size limit per question (setting `context.max_chars_per_question`).

**Coverage:**
- Overall block cut first, then group
- Question, run and file blocks never cut
- Warning event "the context of N questions was shortened"

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-contexts/README.md`
- Logged in as admin (the setting is admin only)
- Setting Context characters per question = 2,000

## Test Data

| Field | Value |
|-------|-------|
| Overall | a 20,000-character context |
| Group | a short context |

See `test-data/questionnaire-contexts/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run one question with both contexts. | Event: the context of 1 question was shortened to the limit of 2000 characters. |
| 2 | Open the run's contexts. | The overall text is cut; the group text is whole. |

## Expected Final State

Long contexts never break a run.

## Pass/Fail Criteria

**Pass:**
- Cut order and warning as listed

**Fail:**
- Run fails
- Question context cut
