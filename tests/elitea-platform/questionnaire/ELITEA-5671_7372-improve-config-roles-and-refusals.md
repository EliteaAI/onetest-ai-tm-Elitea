---
id: ELITEA-5671
title: "Only editors and admins upload and decide proposals, and wrong uploads are refused"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:config-proposals, issue:7372]
requirements: [7372]
---
# ELITEA-5671: Only editors and admins upload and decide proposals, and wrong uploads are refused

**Module:** Questionnaire (Improve config) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7372 · **AC:** –

**Objective:** Verify access and refusals of the improve-config section.

**Coverage:**
- Viewer: sees the section but no Upload or Accept; every write call 403
- Editor: uploads, generates and decides
- The section is shown only on a finished run with a config
- Refused: a workbook with no Answers sheet, a file that was not uploaded, a run of another config, a run that is not finished, an unknown kind

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- An editor and a viewer of the project
- Run R of config C and a finished run of another config

## Test Data

| Field | Value |
|-------|-------|
| Files | an examples file uploaded as Reviewed export |

The reviewed files are edited copies of the app's own export of one finished run, so every change is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the viewer open R and try the upload and accept API. | No upload button; 403. |
| 2 | As the editor upload E1 to R and generate. | The import and proposals are created. |
| 3 | Upload the examples file as Reviewed export. | Refused: the workbook has no sheet Answers. |
| 4 | Import a file for the run of another config through C. | Refused: the run belongs to another config. |

## Expected Final State

Only allowed users change a config, and a wrong file never creates an import.

## Pass/Fail Criteria

**Pass:**
- Access and refusals as described

**Fail:**
- A viewer changes the config
- A wrong file creates an import
