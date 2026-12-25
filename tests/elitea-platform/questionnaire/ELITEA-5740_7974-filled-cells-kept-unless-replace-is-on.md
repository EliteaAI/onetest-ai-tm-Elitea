---
id: ELITEA-5740
title: "Cells that already have text are kept and counted unless Replace cells that already have text is on, and formulas are never replaced"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:fill-original, issue:7974]
requirements: [7974]
---
# ELITEA-5740: Cells that already have text are kept and counted unless Replace cells that already have text is on, and formulas are never replaced

**Module:** Questionnaire (Fill original file) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7974 · **AC:** AC2

**Objective:** Verify that the fill does not overwrite what the client wrote without the user's consent.

**Coverage:**
- Switch Replace cells that already have text
- Report line for cells skipped as already filled
- A formula cell is never replaced
- API refusal of a wrong overwrite value

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- A config with at least one synced source of synthetic policy documents that cover the questions
- A copy of the workbook below with the two edits of Test Data, saved in Excel

## Test Data

| Field | Value |
|-------|-------|
| File | `test-data/questionnaire-extraction/TD-20_isa_style_multi_tab.xlsx`, an ISA-style self-assessment workbook (question tabs Security and Privacy; columns D Maturity level, E Implementation description, F Reference documentation and G Findings/Assessment result are empty) |
| Edit 1 | Security, column E of control 1.1.1: `Client text, keep` |
| Edit 2 | Security, column F of control 1.2.1: the formula `=1+1` |
| Mapping | Security: Answer → E, References → F |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run of the edited file with question review. Choose Change column roles, set columns D to G to Not used on both tabs, click Extract again, confirm and wait until the run finishes. | The run finishes. Controls 1.1.1 and 1.2.1 are answered or suggested and have references. |
| 2 | Click Fill original file, set Answer to E and References to F on Security, leave Replace cells that already have text off and click Fill file. | The report includes `1 cell skipped: already filled.` and `1 cell skipped: formula.` |
| 3 | Download the filled file and read the two edited cells and the cells next to them. | E of 1.1.1 still reads `Client text, keep`; F of 1.1.1 holds its documents. F of 1.2.1 is still the formula; E of 1.2.1 holds its answer. |
| 4 | Turn Replace cells that already have text on, click Fill file and download the new copy. | E of 1.1.1 now holds the answer. F of 1.2.1 is still the formula. The report has no already filled line and still counts 1 formula cell. |
| 5 | API: POST runs/<id>/filled-export with {"file": "<file name>", "overwrite": "yes"}. | 400 overwrite is true or false. No new file is added. |

**Note:** Removing the column roles in step 1 is needed because of bug EliteaAI/elitea_issues#8117. Locked cells of a protected sheet and merged cells other than the top left one are never written either; the report counts them as locked or merged.

## Expected Final State

Client text is replaced only after the user turned the switch on, and formulas stay.

## Pass/Fail Criteria

**Pass:**
- A filled cell is kept and counted with the switch off
- It is replaced with the switch on
- The formula is never replaced

**Fail:**
- Client text is overwritten with the switch off
- A formula is replaced
- The report does not count the skipped cell
