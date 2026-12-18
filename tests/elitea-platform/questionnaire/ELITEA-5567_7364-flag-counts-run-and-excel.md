---
id: ELITEA-5567
title: "Flag counts are in the run summary and in the Excel Summary; flagged rows are on Issues"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-flags, issue:7364]
requirements: [7364]
---
# ELITEA-5567: Flag counts are in the run summary and in the Excel Summary; flagged rows are on Issues

**Module:** Questionnaire (Answer checks and flags) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7364 · **AC:** AC4

**Objective:** Verify the flag totals match across the run page, the API and the exported workbook.

**Coverage:**
- Run answers list returns flag_counts (one per answer per flag)
- Excel Answers sheet: Flags column
- Excel Issues sheet: each flagged answer with its flags and the reason in plain words (e.g. "Answered / Page mismatch")
- Excel Summary: a row "Flag: <name>" with the count for each flag

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-answer-flags/README.md`
- A small uploaded-files source (primary) with about 10 security and HR policy PDFs with numbered sections (see the test-data README), one of them about patch management; an additional Jira source with issues about deploying Elitea in a Kubernetes playground
- Config **QA-Flags**: that primary source, then the additional Jira source; exclusion: the patch management document; Max references 1; Answer length short
- A finished run of `TD-34_answer_flags.xlsx` with config QA-Flags (Confirm in review with no change)

## Test Data

| Field | Value |
|-------|-------|
| Run | TD-34 with QA-Flags |

See `test-data/questionnaire-answer-flags/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the run summary and note the count of each flag. | Counts shown. |
| 2 | Download Excel and open Summary. | One "Flag: <name>" row per flag with the same count. |
| 3 | Open Issues. | Every row with a flag on Answers is on Issues with the same flags and a reason line per flag. |

## Expected Final State

The export tells the reviewer how many answers need a look and why.

## Pass/Fail Criteria

**Pass:**
- Counts equal; all flagged rows on Issues

**Fail:**
- Count differs
- A flagged answer missing on Issues
