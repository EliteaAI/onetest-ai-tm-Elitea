---
id: ELITEA-5699
title: "A PDF reference shows the page as a PDF viewer numbers it, and labels printed on the page are ignored"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:indexer, issue:7355]
requirements: [7355]
---
# ELITEA-5699: A PDF reference shows the page as a PDF viewer numbers it, and labels printed on the page are ignored

**Module:** Questionnaire (Index: page and section) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7355 · **AC:** AC1, AC5

**Objective:** Verify that page_number is the 1-based page of the PDF viewer (page stays 0-based), whatever label is printed on the page.

**Coverage:**
- page_number = page + 1 on every PDF chunk
- Printed labels (roman numerals, "Page 7 of 9") do not change the page number
- The reference in the app shows the viewer page

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session

## Test Data

| Field | Value |
|-------|-------|
| Bookmarked PDF | a generated 8-page PDF with bookmarks and misleading printed labels: page 1 "Page iv", page 2 "Page 1 of 9", page 3 "Page 2 of 9", page 4 "Page 3 of 9", page 5 "Page 7 of 9" |
| Facts | made-up statements on known pages, e.g. who the handbook applies to (page 2), visitors are escorted (page 4), key cabinets stay locked (page 5), who signs the key handover form (page 8) |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the editor, open Sources, add an Uploaded files source and upload the bookmarked PDF. Run Clean sync and wait until it ends. | The source is OK and lists the file. |
| 2 | Create a config with this source. Open Chat on the config and ask about the statement on page 2. | The answer is correct. The reference shows page 2, not the printed 1. |
| 3 | Ask about the statement on page 4. | The reference shows page 4, not the printed 3. |
| 4 | Ask about the statement on page 5. | The reference shows page 5, not the printed 7. |
| 5 | Ask about the statement on page 8. Then open the PDF in a viewer and go to each page named by a reference. | The reference shows page 8. Every page named holds the quoted text. |
| 6 | Optionally start a run with the same questions, open the results and download the Excel. | Run results and Excel show the same page numbers as Chat. |
| 7 | API check (optional): in ELITEA Toolkits open the toolkit of the source (GET `sources/<id>` gives toolkit_id and index_name) and run search_index for the page 5 statement. | The raw chunk has page_number 5 and page 4. On every chunk of the file page_number is page + 1. |

## Expected Final State

Every page number shown or returned is the page of the PDF viewer.

## Pass/Fail Criteria

**Pass:**
- The references show pages 2, 4, 5 and 8
- page_number = page + 1 in the raw chunks

**Fail:**
- A reference shows a printed label or the 0-based page
- The quoted text is not on the page named
