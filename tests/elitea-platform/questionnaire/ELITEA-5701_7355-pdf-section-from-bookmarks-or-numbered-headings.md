---
id: ELITEA-5701
title: "A PDF reference shows the deepest heading above the start of the text, from bookmarks or numbered headings, and none when there is no heading"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:indexer, issue:7355]
requirements: [7355]
---
# ELITEA-5701: A PDF reference shows the deepest heading above the start of the text, from bookmarks or numbered headings, and none when there is no heading

**Module:** Questionnaire (Index: page and section) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7355 · **AC:** AC3

**Objective:** Verify that section_number and section_title of PDF chunks come from the bookmarks, or from numbered headings when there are no bookmarks, and are left out when nothing is found.

**Coverage:**
- Bookmarks give the section
- Numbered headings give the section in a PDF without bookmarks
- The deepest heading above the start of the chunk, appendix numbers kept
- No heading, no section: it is never guessed

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session

## Test Data

| Field | Value |
|-------|-------|
| Bookmarked PDF | the 8-page PDF of ELITEA-5699: bookmarks "1 Scope" (page 2), "2 Visitors" and "2.1 Visitor badges" (page 3), "2.2 Escorts" (page 4), "3 Keys" (page 5), "4 Alarms" (page 7), "Appendix D Forms" and "Appendix D.2 Key handover form" (page 8); the title page has no heading |
| Numbered PDF | a PDF with no bookmarks and numbered headings only: "1 Purpose", "2 Rules", "2.1 Paper", "2.2 Screens" (page 3) |
| Plain PDF | a PDF with no headings at all, one made-up statement per page |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the editor, upload the three PDFs to an Uploaded files source, run Clean sync and create a config with the source. | The source is OK with 3 files. |
| 2 | In Chat ask about a statement of each of these sections of the bookmarked PDF: 1 Scope, 2.2 Escorts, 4 Alarms. | The references show sections 1 Scope, 2.2 Escorts and 4 Alarms with pages 2, 4 and 7. |
| 3 | Ask about the key handover form (under Appendix D.2 on page 8). | The reference shows section Appendix D Forms, page 8. The appendix number is kept. It is the heading above the start of the chunk, which begins at Appendix D. |
| 4 | Ask about the screen lock statement of the numbered PDF. | The reference shows section 2.2 Screens, page 3. |
| 5 | Ask about a statement of the plain PDF. | The reference shows the page and no section. |
| 6 | API check (optional): run search_index in the toolkit of the source and compare section_number and section_title of the chunks with the headings of the files. | Each chunk has the deepest heading above its first line. Chunks of the plain PDF and of the title page have no section_number and no section_title. |

**Note:** The section is the one where the text of the chunk starts. A chunk can begin in a section and also hold a later sub-section of the same page; it then keeps the section of its start.

## Expected Final State

Sections come from the document and are absent where the document has none.

## Pass/Fail Criteria

**Pass:**
- Sections match the bookmarks or numbered headings above the start of the text
- No section for the plain PDF and the title page

**Fail:**
- A wrong or invented section
- A missing section where a heading stands above the text
- An appendix number is lost
