---
id: ELITEA-5514
title: "Excel with the question id in the first column keeps that id as the client number"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5514: Excel with the question id in the first column keeps that id as the client number

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 Section 3 / AC1

**Objective:** Verify that a simple sheet laid out as ID | Question | Answer gives the ids from column A as client numbers, not generated numbers or file context.

**Coverage:**
- Id in column A (D-1, G-1)
- Instruction row above the header
- Two sheets
- number_generated = false for every row
- Id not copied into file context

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| Files | `TD-19_duplicates.xlsx` (Security: D-1..D-6, General: G-1) and a 1-question sheet such as `1q_policy_ai.xlsx` |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `TD-19_duplicates.xlsx` to review. | 7 questions numbered D-1 … D-6 and G-1. |
| 2 | Open a question's details. | Client number = the id of column A, not marked as generated; file context is empty or the sheet heading, not the id. |
| 3 | Export or filter by number. | Numbers match the file. |

## Expected Final State

Ids written by the client are kept in every layout.

## Pass/Fail Criteria

**Pass:**
- All ids kept, none generated

**Fail:**
- gen-N numbers although the id is in the file
- Id shown as file context
