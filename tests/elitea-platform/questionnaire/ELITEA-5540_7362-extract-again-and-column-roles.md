---
id: ELITEA-5540
title: "Extract again from review (and the column roles)"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7362, issue:7698]
requirements: [7362, 7698]
---
# ELITEA-5540: Extract again from review (and the column roles)

**Module:** Questionnaire (Review) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7362 · **Task:** #7698 —

**Objective:** Verify Extract again warns, drops the review changes and returns to review; the column roles can be closed.

**Coverage:**
- Warning dialog with Keep review
- Changes lost, list read again
- Back in review
- Change column roles can be closed (#8016)

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source. Test files: see `test-data/questionnaire-review/README.md` (files in `test-data/questionnaire-extraction/`)
- A run with `TD-21_evidence_requests.xlsx` (8 rows EVD0001001 … EVD0001008) that waits in **Review questions**

## Test Data

| Field | Value |
|-------|-------|
| Changes | edit EVD0001002, exclude EVD0001008 |

See `test-data/questionnaire-review/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Make the two changes; click **Extract again**. | Dialog "Your review changes will be lost" with **Keep review**. |
| 2 | Click **Extract again**. | Extraction runs; back in review; the edit and the exclusion are gone; 8 questions. |
| 3 | Click **Change column roles**, then try to go back without extracting. | A Cancel / Back closes the roles (#8016). |

## Expected Final State

A fresh list after a wrong extraction.

## Pass/Fail Criteria

**Pass:**
- Changes dropped only after the warning

**Fail:**
- No way back from the column roles (#8016)
