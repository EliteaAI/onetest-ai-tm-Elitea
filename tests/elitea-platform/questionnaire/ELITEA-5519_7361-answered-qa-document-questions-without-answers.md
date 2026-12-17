---
id: ELITEA-5519
title: "An already answered Q&A document gives the questions only, not the answers"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5519: An already answered Q&A document gives the questions only, not the answers

**Module:** Questionnaire (Extraction) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 AC2 / AC5

**Objective:** Verify a Word Q&A (numbered headings as questions, answer paragraphs and tables under them) and the same content as Markdown (not a listed format).

**Coverage:**
- Numbered heading = question (1.1 … 2.3)
- Answer paragraphs and the certification table are not questions
- Title and intro skipped
- .md: refused with a clear message or read like the Word file

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| Files | `TD-23_answered_qa.docx` (7 questions), `TD-23_answered_qa.md` (same content) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the Word file to review. | 7 questions 1.1 … 2.3; no answer line, no table row. |
| 2 | Start a run with the .md file. | A clear message with the supported types (or the same 7 questions); no silent failure. |

## Expected Final State

Answers already in a file never become questions.

## Pass/Fail Criteria

**Pass:**
- 7/7, no answers counted
- .md handled clearly

**Fail:**
- Answers or table rows counted
- .md run fails silently
