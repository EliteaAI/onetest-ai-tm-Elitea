---
id: ELITEA-5507
title: "PDF questionnaire with a text layer produces the questions with their numbers"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7687]
requirements: [7361, 7687]
---
# ELITEA-5507: PDF questionnaire with a text layer produces the questions with their numbers

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7687 AC3

**Objective:** Verify extraction from a text PDF: numbers, texts, page location, no header/footer rows.

**Coverage:**
- Text-layer PDF (no vision call)
- Numbers and texts = approved list
- Location = file + page
- Running headers/footers and page numbers skipped

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-03_pdf_text_questionnaire_EN.pdf` (7 questions) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the PDF to review. | 7 questions with numbers 1.1 … 3.1 and the approved texts. |
| 2 | Check the location of a question. | File and page number are shown. |
| 3 | Check the skipped report. | Title, instructions and page header/footer lines are skipped, not questions. |

## Expected Final State

The PDF list equals the approved list.

## Pass/Fail Criteria

**Pass:**
- ≥ 95% numbers and texts
- Page location kept

**Fail:**
- Missing questions
- Header or footer lines counted
