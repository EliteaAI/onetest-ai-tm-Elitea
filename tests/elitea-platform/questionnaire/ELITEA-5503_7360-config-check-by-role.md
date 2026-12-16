---
id: ELITEA-5503
title: "Config check by role: viewer sees the questions but cannot answer or continue"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7360, issue:7700]
requirements: [7360, 7700]
---
# ELITEA-5503: Config check by role: viewer sees the questions but cannot answer or continue

**Module:** Questionnaire (Config check) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7360 · **Task:** #7700 AC5-AC6

**Objective:** Verify that only editors and admins answer the check and continue a waiting run.

**Coverage:**
- Viewer: check visible read-only, no Save answers
- Viewer: answers / continue API → 403
- Editor: answers and continues

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A synced policy source with a large catalog (documents and categories), e.g. the EPAM policy SharePoint folder (about 400 documents, 3 Statement of Applicability files: Global, AIMS, PIMS); see `test-data/questionnaire-config-check/README.md`
- Viewer and Editor test users
- A config with an open line and a run waiting for clarification

## Test Data

| Field | Value |
|-------|-------|
| Users | viewer, editor |

See `test-data/questionnaire-config-check/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As **viewer**, open the config. | Check of the exclusions is shown read-only; no Save answers. |
| 2 | As viewer, open the waiting run. | Notice is shown; no Continue / answer controls. |
| 3 | As viewer, `POST configs/<id>/exclusions/answers` and `POST runs/<id>/continue`. | **403**. |
| 4 | As **editor**, answer and Continue. | Works; the run goes on. |

## Expected Final State

Only editors and admins change the check.

## Pass/Fail Criteria

**Pass:**
- Viewer read-only
- Editor can answer and continue

**Fail:**
- Viewer can answer or continue
- Editor blocked
