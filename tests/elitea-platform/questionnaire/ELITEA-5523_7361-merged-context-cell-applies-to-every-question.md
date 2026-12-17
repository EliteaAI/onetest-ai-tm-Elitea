---
id: ELITEA-5523
title: "One merged context cell for several questions: every question of the block gets that context"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5523: One merged context cell for several questions: every question of the block gets that context

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 Section 3 (context from the file)

**Objective:** Verify that a context paragraph in a merged cell spanning several question rows is attached as file context to each of those questions, whether the cell is left or right of the questions.

**Coverage:**
- Merged context cell left of the questions (area A, context B, number C, question D)
- Merged context cell right of the questions (column E)
- 3 blocks of 5 questions per sheet
- Context also on the 2nd-5th row of a merge, not only the first
- Context cell itself is not a question

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-29_merged_context_cell.xlsx` (sheets Left context and Right context, 30 questions; expected context per number in `EXPECTED.json`) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the file to review. | 30 questions C-1 … S-5 and RC-1 … RS-5; the context paragraphs are not questions. |
| 2 | Open C-1 and C-5 (first and last row of the first block). | Both show the context "Cloud hosting: the service runs in the vendor's own Azure tenant…". |
| 3 | Open RS-5 (Right context sheet). | Context = the Support paragraph of its block. |
| 4 | Answer the run (optional). | Answers use the block context (e.g. C-5 says data stays in the EU). |

## Expected Final State

Shared block context reaches every question.

## Pass/Fail Criteria

**Pass:**
- 30/30 questions with their block context

**Fail:**
- Only the first row of a merge gets the context
- Context paragraph counted as a question
- Right-side context ignored
