---
id: ELITEA-5511
title: "Exact and near-duplicate questions are marked (not removed); a translation is never marked"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5511: Exact and near-duplicate questions are marked (not removed); a translation is never marked

**Module:** Questionnaire (Extraction) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 Section 3

**Objective:** Verify the duplicate rules agreed on #7361: exact = same text ignoring case and punctuation; near = same language, ≥ 90% words equal; translations never.

**Coverage:**
- Exact duplicate in the same sheet
- Exact duplicate in another sheet (case/punctuation differ)
- Near-duplicate (one word added)
- Translation (HU of an EN row) not marked
- "Possible duplicate" chip and Duplicates filter in review
- All rows kept

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| Files | `TD-19_duplicates.xlsx`: D-1..D-6 + G-1 (D-2, G-1 exact; D-3 near; D-5 translation of D-4); `TD-28_evidence_id_col_a.xlsx`: E-07 exact of E-01, E-06 near of E-04 |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the file to review. | All 8 rows are questions (none removed). |
| 2 | Look at D-2 and G-1. | Marked **Possible duplicate** of D-1. |
| 3 | Look at D-3. | Marked Possible duplicate (near-duplicate). |
| 4 | Look at D-5. | Not marked (translation). |
| 5 | Use the **Duplicates** filter. | Shows only the marked rows. |

## Expected Final State

Duplicates are visible for merging in review (#7362).

## Pass/Fail Criteria

**Pass:**
- Exact and near marked
- Translation not marked
- Nothing removed

**Fail:**
- Duplicate removed
- Near-duplicate not marked (bug #8010)
- Translation marked
