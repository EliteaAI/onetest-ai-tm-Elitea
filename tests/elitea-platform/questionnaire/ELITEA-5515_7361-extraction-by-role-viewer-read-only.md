---
id: ELITEA-5515
title: "Extraction by role: the viewer reads runs and the review; only editor and admin start runs or change the language"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5515: Extraction by role: the viewer reads runs and the review; only editor and admin start runs or change the language

**Module:** Questionnaire (Extraction) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 Roles

**Objective:** Verify the role rules around extraction: viewer read-only, editor and admin can start a run, cancel it and change the language.

**Coverage:**
- Viewer: runs list and review questions readable
- Viewer: no New run; language change and cancel → 403
- Editor/admin: same actions allowed (404 for a missing run, 200/202 for a real one)

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`
- Three users: project viewer, editor, admin

## Test Data

| Field | Value |
|-------|-------|
| Run | Any run in review (e.g. from ELITEA-5504) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As viewer open **Runs** and the run's review. | List and questions are shown; no **New run** button; no language selector change allowed. |
| 2 | (API) As viewer POST `runs/<id>/language` and `runs/<id>/cancel`. | 403 for both. |
| 3 | As editor, change the language of the run in review, then cancel it. | Both succeed. |
| 4 | As admin repeat step 3 on another run. | Both succeed. |

## Expected Final State

Only editor and admin change extraction results.

## Pass/Fail Criteria

**Pass:**
- Viewer refused with 403, editor/admin allowed

**Fail:**
- Viewer can start, cancel or relabel a run
- Editor refused
