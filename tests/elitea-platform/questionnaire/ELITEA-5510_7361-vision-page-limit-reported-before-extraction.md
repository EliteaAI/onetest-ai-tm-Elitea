---
id: ELITEA-5510
title: "Scanned file above the vision page limit: clear message before extraction, nothing read partly"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7687]
requirements: [7361, 7687]
---
# ELITEA-5510: Scanned file above the vision page limit: clear message before extraction, nothing read partly

**Module:** Questionnaire (Extraction) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7687 —

**Objective:** Verify the per-run limit of vision pages (admin setting, default 50).

**Coverage:**
- 60-page scan > 50
- Run fails before any model call
- Message names the pages and the limit
- No questions saved
- Admin can change extraction.max_vision_pages

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`
- Admin setting **Vision pages per run** = 50 (default)

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-04b_scanned_pdf_60_pages_over_limit.pdf` (60 image pages) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run with the 60-page scan. | Run **Failed** with "60 pages need the vision model and the limit is 50 (extraction.max_vision_pages): the run is not started". |
| 2 | Open the review / questions. | No questions (nothing was read partly). |
| 3 | (Admin) Raise the limit to 60 and start a new run. | Extraction runs (about one vision call per page). |

## Expected Final State

The limit protects cost; the user sees why.

## Pass/Fail Criteria

**Pass:**
- Message before extraction
- Nothing saved

**Fail:**
- Partial extraction
- Silent failure or unclear message
