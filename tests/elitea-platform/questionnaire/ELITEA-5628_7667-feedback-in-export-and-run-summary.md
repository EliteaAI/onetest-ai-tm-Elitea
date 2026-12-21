---
id: ELITEA-5628
title: "Feedback shows in the run summary and in the Issues sheet of a new Excel"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-feedback, issue:7667]
requirements: [7667]
---
# ELITEA-5628: Feedback shows in the run summary and in the Issues sheet of a new Excel

**Module:** Questionnaire (Answer feedback) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7667 · **AC:** AC2, AC3

**Objective:** Verify the feedback counts of a run and the feedback in the exported Excel.

**Coverage:**
- Run summary line "Feedback in this run": answers correct / wrong, references right / wrong, answers with feedback
- The counts follow every new, changed or removed label
- Issues sheet: Feedback and Feedback comment columns with reference name and page
- A row marked wrong joins the Issues sheet with the reason Marked wrong by a reviewer
- Summary sheet: Feedback rows
- A label given after an export makes a new download necessary

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Feedback is on for the app (default). A finished run R of a questionnaire (e.g. TD-38, 30 questions) with config C, with Answered, Suggested and Not found answers and several flags
- Labels on several answers of R (ELITEA-5626), at least one answer and one reference marked wrong

## Test Data

| Field | Value |
|-------|-------|
| Run | R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the R summary. | Feedback in this run shows the right counts. |
| 2 | Add one more label. | The counts change at once. |
| 3 | Download the Excel of R. | - |
| 4 | Open the Issues sheet. | The labelled rows have Feedback and Feedback comment filled; a wrong row has Marked wrong by a reviewer. |
| 5 | Open the Summary sheet. | Feedback rows match the run summary. |

## Expected Final State

Review findings travel with the file.

## Pass/Fail Criteria

**Pass:**
- Summary counts and Excel feedback match the labels

**Fail:**
- A label missing from the Excel
- Counts differ from the labels
