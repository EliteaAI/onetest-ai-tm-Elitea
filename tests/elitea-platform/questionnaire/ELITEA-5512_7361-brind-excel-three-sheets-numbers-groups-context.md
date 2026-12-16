---
id: ELITEA-5512
title: "Brind NIS2 Excel (3 sheets): client numbers, texts, sheet/section as group and context"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5512: Brind NIS2 Excel (3 sheets): client numbers, texts, sheet/section as group and context

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 AC1

**Objective:** Verify a real structured Excel with several sheets and section rows: numbers from the requirement ID column, texts, groups and context.

**Coverage:**
- Help sheet gives no questions
- Client number = requirement ID (e.g. K01.001_O.1.1.1.1.(a)), not the section number
- Text in English (EPAM, AACS) and Hungarian (CCTV)
- Group = sheet or section; section title as file context
- No answer columns read as questions

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-01s_brind_short_3sheets.xlsx` (EPAM 76, AACS 85, CCTV 65 = 226 requirement rows; expected list in `EXPECTED.json`) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the file to review. | Questions only from EPAM, AACS and CCTV; none from the help sheet. |
| 2 | Compare numbers and texts with the expected list. | ≥ 95% equal; numbers are the requirement IDs. |
| 3 | Check groups and context. | Each question's group is its sheet or section; the section title is the file context. |
| 4 | Check the language. | The detected language is shown (mixed file: a model vote) and can be changed. |

## Expected Final State

A real multi-sheet questionnaire is standardised without manual mapping.

## Pass/Fail Criteria

**Pass:**
- ≥ 95% numbers and texts
- Groups and context set

**Fail:**
- Section numbers used as client numbers
- Help sheet rows counted
- Answer/evaluation columns taken as questions
