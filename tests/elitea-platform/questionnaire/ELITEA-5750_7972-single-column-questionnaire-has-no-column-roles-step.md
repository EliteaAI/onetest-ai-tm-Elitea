---
id: ELITEA-5750
title: "A single-column questionnaire is extracted with no Column roles step"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:column-roles, issue:7972]
requirements: [7972]
---
# ELITEA-5750: A single-column questionnaire is extracted with no Column roles step

**Module:** Questionnaire (Column roles) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7972 · **AC:** AC5

**Objective:** Verify that an ordinary questionnaire goes through extraction as before, with no extra step.

**Coverage:**
- No Column roles step for a sheet with one column
- Extraction and review as usual

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config with at least one synced knowledge source

## Test Data

| Field | Value |
|-------|-------|
| File | a workbook with one sheet `Questions`: header `Question` in A1 and 4 invented question rows below it |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New run: pick the config, upload the file and click Start sync and extraction. | No Column roles section. The run starts at once, with no other click. |
| 2 | Wait for Review questions. | The 4 questions are listed. The header row is not a question. |
| 3 | Read the event log. | No sheet is `read by column roles`. |

## Expected Final State

The single-column file is handled by the AI extraction.

## Pass/Fail Criteria

**Pass:**
- No extra step
- All 4 questions extracted

**Fail:**
- The Column roles step is shown
- A question is missing or the header is extracted as a question
