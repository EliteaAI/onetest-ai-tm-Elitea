---
id: ELITEA-5702
title: "A Word reference shows the section from the numbered heading styles and no page"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:indexer, issue:7355]
requirements: [7355]
---
# ELITEA-5702: A Word reference shows the section from the numbered heading styles and no page

**Module:** Questionnaire (Index: page and section) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7355 · **AC:** AC4

**Objective:** Verify that Word chunks carry the section of their numbered heading and no page fields.

**Coverage:**
- section_number and section_title from heading styles and numbering
- No page, page_number, page_number_from or page_number_to
- The reference in the app shows the section only

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session

## Test Data

| Field | Value |
|-------|-------|
| Word file | a .docx with numbered heading styles: "1 Overview", "2 Access cards", "2.1 Issue" (cards are issued by reception), "2.2 Loss" (a lost card is blocked the same day) |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the editor, upload the Word file to an Uploaded files source, run Clean sync and create a config with the source. | The source is OK and lists the file. |
| 2 | Ask in Chat: who issues access cards? | The reference shows section 2.1 Issue and no page. |
| 3 | Ask: how quickly is a lost access card blocked? | The reference shows section 2.2 Loss and no page. |
| 4 | API check (optional): run search_index in the toolkit of the source and look at the metadata of the chunks. | section_number and section_title match the heading of each chunk (1 Overview, 2 Access cards, 2.1 Issue, 2.2 Loss). No page fields. |

## Expected Final State

Word references name the section and no page.

## Pass/Fail Criteria

**Pass:**
- The sections match the headings
- No page is shown or stored

**Fail:**
- A page number on a Word reference
- A missing or wrong section
