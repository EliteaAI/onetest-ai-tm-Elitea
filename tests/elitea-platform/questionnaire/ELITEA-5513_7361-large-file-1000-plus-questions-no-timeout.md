---
id: ELITEA-5513
title: "A file with 1,000+ questions is extracted without timing out"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5513: A file with 1,000+ questions is extracted without timing out

**Module:** Questionnaire (Extraction) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 AC7

**Objective:** Verify that a large questionnaire is extracted in windows within the agreed guideline (about 3,400 rows in about 15 minutes).

**Coverage:**
- Full Brind (~4,000 rows, 4 sheets)
- Progress during extraction
- No timeout or failed window
- Pause/resume keeps finished parts (optional)

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`
- Enough model budget for the project

## Test Data

| Field | Value |
|-------|-------|
| File | `Brind adatfeltöltő v3.1.xlsx` (full) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run with the full file and note the time. | Extraction progress grows window by window. |
| 2 | Wait for review. | Run reaches review in about 15 minutes or less; no failed windows in the events. |
| 3 | Spot-check 20 questions across the sheets. | Numbers and texts correct. |

## Expected Final State

Large files are handled.

## Pass/Fail Criteria

**Pass:**
- Review reached without timeout
- Time within the guideline

**Fail:**
- Timeout or failed run
- Big gaps in the list
