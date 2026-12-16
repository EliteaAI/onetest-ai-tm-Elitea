---
id: ELITEA-5496
title: "An exclusion that names one document or a whole category is resolved and shown (Clear)"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7360, issue:7700]
requirements: [7360, 7700]
---
# ELITEA-5496: An exclusion that names one document or a whole category is resolved and shown (Clear)

**Module:** Questionnaire (Config check) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7360 · **Task:** #7700 AC1

**Objective:** Verify that a typed exclusion that matches exactly one document, or names a category, is resolved without a question and the match is shown.

**Coverage:**
- Exact file name
- Different case, spaces, no extension
- Category line ("all <category> documents") with document count
- Shown as "<line> → <match>"
- Run does not stop for it

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A synced policy source with a large catalog (documents and categories), e.g. the EPAM policy SharePoint folder (about 400 documents, 3 Statement of Applicability files: Global, AIMS, PIMS); see `test-data/questionnaire-config-check/README.md`
- A config on the policy source

## Test Data

| Field | Value |
|-------|-------|
| Lines | `QA Procedure D` / `qa root doc` (small source) or a unique policy title; `all Data Privacy documents` |

See `test-data/questionnaire-config-check/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add the lines to **Exclusions, one per line**, **Save**. | New version; **Check of the exclusions** lists each line as `<line> → <document>` / `→ Category: Data Privacy (N documents)`; no question for them. |
| 2 | Change the case and spacing of a line (e.g. `qa root doc` for `QA_RootDoc.pdf`), **Save**. | Still resolved to the same single document. |
| 3 | Start a run with only these lines. | The run does not stop at the config check (no "Waiting for clarification"). |

## Expected Final State

Clear lines are resolved and shown; nothing is asked.

## Pass/Fail Criteria

**Pass:**
- One document or a category resolves without a question
- The match is shown next to the line

**Fail:**
- A unique name is asked
- The resolved document is not shown
- Category not recognised
