---
id: ELITEA-5662
title: "A gold set in the shipped layout loads with one or more acceptable references per question"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:evaluation, issue:7371]
requirements: [7371]
---
# ELITEA-5662: A gold set in the shipped layout loads with one or more acceptable references per question

**Module:** Questionnaire (Evaluation) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7371 · **AC:** AC1

**Objective:** Verify that an approved questionnaire loads as a gold set.

**Coverage:**
- The shipped layout: first sheet skipped as instructions, columns D number, E question, G approved answer, H documents, I pages or sections
- Several documents in one cell, split by ;; with their pages or sections in the same order
- "not found" and no_info_found mean an intended not found and a gap
- Show the first rows before loading
- The gold set detail lists the questions with their references

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a 30-question English questionnaire with question numbers (e.g. TD-38)
- A gold workbook G of the same 30 numbers (e.g. TD-43): approved answers, a row with two documents, a row with a section, two intended not found rows, two gaps, one extra number

## Test Data

| Field | Value |
|-------|-------|
| File | G (.xlsx) |

The gold files are built from the answers of one finished run, so every row has a known outcome.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Evaluation, choose G and click Show the first rows. | The first rows of each sheet by column letter. |
| 2 | Keep the shipped columns, name the set and click Load the gold set. | The set is listed with the number of questions (31). |
| 3 | Open the gold set detail. | Each question shows its approved answer and references; the row with two documents shows both with their pages; the section row shows the section. |

## Expected Final State

The approved answers are stored as a gold set.

## Pass/Fail Criteria

**Pass:**
- All rows and references loaded

**Fail:**
- A reference or a row missing
- Gap or not found read as an answer
