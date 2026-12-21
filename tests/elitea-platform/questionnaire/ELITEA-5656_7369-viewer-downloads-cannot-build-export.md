---
id: ELITEA-5656
title: "A viewer downloads the run Excel but cannot build a new export"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:excel-export, issue:7369]
requirements: [7369]
---
# ELITEA-5656: A viewer downloads the run Excel but cannot build a new export

**Module:** Questionnaire (Excel export) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7369 · **AC:** –

**Objective:** Verify the viewer rights on exports.

**Coverage:**
- Download Excel works for a viewer
- The API refuses a new export for a viewer (403)

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a questionnaire (e.g. TD-38, 30 questions) with Answered, Suggested and Not found answers, several flags and references from a document source and a Jira or Confluence source
- A viewer of the project

## Test Data

| Field | Value |
|-------|-------|
| Run | R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the viewer open R and click Download Excel. | The file downloads. |
| 2 | Send POST runs/<id>/exports as the viewer. | 403. |

## Expected Final State

Readers get the file without writing new files.

## Pass/Fail Criteria

**Pass:**
- Download yes, build no

**Fail:**
- No download
- Viewer builds an export
