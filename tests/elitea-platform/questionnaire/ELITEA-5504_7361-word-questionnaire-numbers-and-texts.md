---
id: ELITEA-5504
title: "Word questionnaire with numbered questions gives the same numbers and texts"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5504: Word questionnaire with numbered questions gives the same numbers and texts

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 AC2

**Objective:** Verify that a .docx questionnaire (numbered list, headings, a question inside a table) is extracted with the client numbers and the exact texts.

**Coverage:**
- Numbered list items 1.1-2.3
- A request ("Please attach ...") counts as a question
- Question inside a table cell (3.1)
- Group = heading; file context = heading
- Location = file + paragraph

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-02_word_questionnaire_EN.docx` (7 questions 1.1, 1.2, 1.3, 2.1, 2.2, 2.3, 3.1) |
| Approved list | `EXPECTED.json` → TD-02_word_questionnaire_EN.docx |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | **New run** → pick a config → upload the Word file → **Start**. | Run syncs, extracts and stops at **Review questions**. |
| 2 | Open the review list. | 7 questions, numbers 1.1 … 3.1 exactly as in the file, texts equal to the approved list (≥ 95%, here 7/7). |
| 3 | Check 2.3 and 3.1. | 2.3 "Please attach the logging standard." is a question; 3.1 from the table cell is a question. |
| 4 | Check group and location of a few questions. | Group = the heading (e.g. "Access management"); location names the file and the paragraph. |

## Expected Final State

The review list equals the approved list.

## Pass/Fail Criteria

**Pass:**
- Same numbers and texts (≥ 95%)
- No extra rows
- Table question found

**Fail:**
- Numbers changed or generated although present
- Missing or extra questions
