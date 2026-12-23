---
id: ELITEA-5700
title: "A chunk that runs over two pages records the first and last page, and the answer shows the start page"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:indexer, issue:7355]
requirements: [7355]
---
# ELITEA-5700: A chunk that runs over two pages records the first and last page, and the answer shows the start page

**Module:** Questionnaire (Index: page and section) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7355 · **AC:** AC2

**Objective:** Verify that a chunk spanning two pages has page_number_from and page_number_to, and record how the app shows such a reference today.

**Coverage:**
- page_number_from and page_number_to on a chunk over pages 5 and 6
- The app shows one page, the start page (accepted for now)
- Chunks within one page have the same from and to

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- The source and config of ELITEA-5699

## Test Data

| Field | Value |
|-------|-------|
| Page break | page 5 of the bookmarked PDF ends with a short new top-level section ("3 Keys": key cabinets stay locked); it continues on page 6 ("3.1 Key cabinets": the key log is checked every Friday) |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In the toolkit of the source run search_index for the key log statement and look at the metadata of the chunk that holds it. | One chunk holds the end of page 5 and the start of page 6: page_number_from 5, page_number_to 6, page_number 5, page 4. |
| 2 | Look at a chunk that lies within one page. | page_number_from and page_number_to are both equal to page_number. |
| 3 | As the editor, ask in Chat: are key cabinets locked, and how often is the key log checked? | The answer gives both facts. The reference shows the start page, 5; no range "page 5-6" is shown. |
| 4 | Open the PDF in a viewer at the page named. | Page 5 holds the start of the quoted text; the key log text is on page 6. |

**Note:** The agreed behaviour of the story is one reference with a range, "page 5-6". The index stores the range but answers currently show only the start page. This is accepted for now and no issue is filed: do not fail the case for it, and update the case when the app shows the range. The answer text may name a sub-section of page 6 together with page 5, and may carry the Page mismatch flag.

## Expected Final State

The index holds the page range of the chunk; the answer points to the page where the chunk starts.

## Pass/Fail Criteria

**Pass:**
- page_number_from 5 and page_number_to 6 in the chunk
- The reference shows page 5

**Fail:**
- The chunk has no page_number_from / page_number_to or wrong values
- The reference shows a page that holds no part of the quoted text
