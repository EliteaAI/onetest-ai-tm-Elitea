---
id: ELITEA-5743
title: "Answer text that starts with =, +, - or @ is written into the client file as text, never as a formula"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:fill-original, issue:7974]
requirements: [7974]
---
# ELITEA-5743: Answer text that starts with =, +, - or @ is written into the client file as text, never as a formula

**Module:** Questionnaire (Fill original file) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7974 · **AC:** AC5

**Objective:** Verify the formula safety of the filled copy.

**Coverage:**
- Text starting with =, +, - and @
- No cell of the output columns becomes a formula or a link
- Answer library text is written the same way as a generated answer

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- A throwaway config with a synced source of synthetic policy documents, Answer library set to `Library first, then search` and Show suggestions on
- Four answer library entries whose questions equal the four questions of the workbook (see ELITEA-5672)

## Test Data

| Field | Value |
|-------|-------|
| File | a small workbook, sheet Security, header row `Number`, `Question`, `Answer`, `Evidence`; 4 question rows; columns Answer and Evidence are empty |
| Library answers | `=1+1 is checked yearly`, `+1 review per quarter applies`, `- Access is reviewed monthly`, `@security-team owns the control` |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Library, choose Edit on each of the four entries, replace the answer with one of the four texts and save. | Each entry shows its new answer. |
| 2 | Start a run of the workbook with the config and wait until it finishes. | The four rows take the library answers (From library) with the texts as edited. |
| 3 | Click Fill original file, keep Answer and Evidence and click Fill file. | 4 rows written. |
| 4 | Download the filled file, click each Answer cell and read the formula bar. | Each cell is plain text that shows the library text with an apostrophe in front, for example `'=1+1 is checked yearly`. Nothing is calculated, no error value is shown and Excel does not ask to repair or enable content. |

**Note:** The library is used because a generated answer that starts with one of these characters cannot be forced. Delete the four entries after the test (admin).

## Expected Final State

No text from an answer can run as a formula in the client file.

## Pass/Fail Criteria

**Pass:**
- All four cells are text
- No formula is created

**Fail:**
- A cell is a formula or shows a calculated or error value
- Excel reports a problem when opening the file
