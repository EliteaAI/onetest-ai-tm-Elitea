---
id: ELITEA-5508
title: "Scanned PDF and screenshots (.png/.jpg) are read by the vision model with their numbers"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7687]
requirements: [7361, 7687]
---
# ELITEA-5508: Scanned PDF and screenshots (.png/.jpg) are read by the vision model with their numbers

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7687 AC3

**Objective:** Verify the vision path: an image-only PDF and two kinds of screenshots give the approved questions.

**Coverage:**
- Scanned PDF (2 pages, no text layer)
- Screenshot of Excel rows (A.5.1 …)
- Screenshot of a web form (Q1-Q3)
- Numbers taken from the image, never generated when visible
- Vision model = admin setting or project default
- Pages counted against the limit

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`
- A vision-capable model is set in admin Settings (model.vision) or is the project default

## Test Data

| Field | Value |
|-------|-------|
| Files | `TD-04_scanned_pdf_questionnaire_EN.pdf` (7), `TD-05_screenshot_excel_rows.png` (5), `TD-05b_screenshot_webform.png` (3) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the scanned PDF to review. | 7 questions with the approved numbers and texts (≥ 95%). |
| 2 | Run the Excel-rows screenshot. | 5 questions numbered A.5.1, A.5.15, A.5.18, A.8.15, A.7.4 (the Req. ID column, not the row number 1-5 and not gen-N), with their texts. |
| 3 | Run the web-form screenshot. | 3 questions numbered Q1, Q2, Q3 exactly as in the form, with their texts; the number is not left in the text. |

## Expected Final State

Images and scans are standard inputs.

## Pass/Fail Criteria

**Pass:**
- All three files meet ≥ 95%

**Fail:**
- Vision path fails or misses numbers
- Text from the image is wrong
