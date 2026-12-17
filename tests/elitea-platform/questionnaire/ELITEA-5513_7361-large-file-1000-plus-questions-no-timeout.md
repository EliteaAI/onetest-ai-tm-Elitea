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

**Objective:** Verify that a large questionnaire is extracted in windows and reaches review without a timeout or a failed window.

**Coverage:**
- 1,200 questions in 3 sheets with section rows and extra columns
- Extraction in windows (about 50 rows each)
- No timeout or failed window
- All questions kept with their ids

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-27_large_1200q_3sheets.xlsx` (synthetic, 1,200 questions R1-0001 …; rebuild with `make_td27_large.py`) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run with the file and note the time. | Extraction progress grows window by window. |
| 2 | Wait for review. | Run reaches review with no failed window in the events (on dev: under 2 minutes, 24 model calls). |
| 3 | Compare with `EXPECTED.json` or spot-check 20 questions across the sheets. | 1,200 questions, ids and texts correct; section rows skipped. |

## Expected Final State

Large files are handled.

## Pass/Fail Criteria

**Pass:**
- Review reached without timeout
- All 1,200 questions present

**Fail:**
- Timeout or failed run
- Big gaps in the list
