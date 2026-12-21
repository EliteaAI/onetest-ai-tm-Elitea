---
id: ELITEA-5652
title: "The run Excel has the four sheets, opens in Excel and can be edited, sorted and filtered"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:excel-export, issue:7369]
requirements: [7369]
---
# ELITEA-5652: The run Excel has the four sheets, opens in Excel and can be edited, sorted and filtered

**Module:** Questionnaire (Excel export) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7369 · **AC:** AC1, AC2

**Objective:** Verify the layout of the exported workbook and that it works in Excel.

**Coverage:**
- Sheets Answers, Issues, Summary, Links
- Bold frozen header row, filters on Answers, Issues and Links, wrapped long text, set column widths, no colour coding
- Answers columns in the story order: Question No., Group, Source, Question, Answer (English), References, Page / Section, Status, Flags, Search step, Owner, Approval date, Reviewer comment, then Context, Location, Note
- One row per question, in the questionnaire order, with the client numbers
- File name from the run name, run id and date
- The file opens in Excel without repair; sorting, filtering, editing and saving work

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a questionnaire (e.g. TD-38, 30 questions) with Answered, Suggested and Not found answers, several flags and references from a document source and a Jira or Confluence source

## Test Data

| Field | Value |
|-------|-------|
| Run | R |
| Excel | desktop Excel or another spreadsheet app |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | On R click Download Excel. | A file <run-name>-<id>-<date>.xlsx downloads. |
| 2 | Open it in Excel. | No repair message; sheets Answers, Issues, Summary, Links. |
| 3 | Look at the Answers sheet. | Bold frozen header, filter buttons, the columns in the story order, long texts wrapped, no colours. |
| 4 | Compare the rows with the run results. | One row per question, same order and numbers. |
| 5 | Sort by Status, filter Status = Answered, type a reviewer comment and save. | All work; the file saves. |

## Expected Final State

Reviewers work in a normal Excel file.

## Pass/Fail Criteria

**Pass:**
- Layout as described; Excel works with it

**Fail:**
- Excel repairs or refuses the file
- Rows missing, out of order or with other numbers
