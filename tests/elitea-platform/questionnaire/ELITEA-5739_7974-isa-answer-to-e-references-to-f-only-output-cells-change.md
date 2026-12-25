---
id: ELITEA-5739
title: "Fill original file writes the answers of an ISA-style workbook into columns E and F and changes no other cell"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:fill-original, issue:7974, issue:8117]
requirements: [7974]
---
# ELITEA-5739: Fill original file writes the answers of an ISA-style workbook into columns E and F and changes no other cell

**Module:** Questionnaire (Fill original file) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7974 · **AC:** AC1

**Objective:** Verify that the user can choose the client's own answer and reference columns and that only those cells change.

**Coverage:**
- Fill original file dialog: Answer and References per sheet
- Every answered or suggested control gets its answer and documents
- Other cells, other sheets, formulas, merged cells and formatting stay as they are
- The report of the fill

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- A config with at least one synced source of synthetic policy documents that cover the questions
- Show suggestions is on for the config

## Test Data

| Field | Value |
|-------|-------|
| File | `test-data/questionnaire-extraction/TD-20_isa_style_multi_tab.xlsx`, an ISA-style self-assessment workbook (question tabs Security and Privacy; columns D Maturity level, E Implementation description, F Reference documentation and G Findings/Assessment result are empty) |
| Mapping | Security and Privacy: Answer → E, References → F |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run of the file with the config. Do not change any column role; confirm the review if the app asks for it, and wait until the run finishes. | The run finishes with the control questions of both tabs (1.1.1 … 9.2.2). |
| 2 | On the run page click Fill original file and open the Answer and References lists of the Security sheet. | The dialog shows each sheet of the file. Columns E · Implementation description and F · Reference documentation are offered. |
| 3 | On Security and on Privacy set Answer to E and References to F, then click Fill file. | The report names the rows and cells written, one row for each answered or suggested control (two cells per row). Rows with no answer are counted as skipped. The link Download filled file is shown. |
| 4 | Download the filled file and open Security and Privacy. | Each answered or suggested control has its answer in E and its documents in F, one document per line with the page or section when known. A control with no answer has empty E and F. |
| 5 | Compare the filled file with the uploaded file: every sheet, cell values, formulas, merged cells, fills, fonts, borders and column widths. | Only the E and F cells of the rows written differ. Those cells are set to wrap text and top alignment. Columns D and G, the formula column A, the merged title and the other tabs are unchanged. |

**Note:** Bug EliteaAI/elitea_issues#8117 blocks steps 2 to 5 today: columns with a header get the role Context, so E and F are not offered and the API answers 400 `an output cannot use a role or the title column`. To check the rest of the case in the meantime, start the run with question review, choose Change column roles, set columns D to G to Not used on both tabs, click Extract again, then confirm. The case stays failed until E and F can be chosen without this.

## Expected Final State

The filled copy holds the answers and documents in the client's own columns and is otherwise the uploaded workbook.

## Pass/Fail Criteria

**Pass:**
- E and F can be chosen
- Every answered control is filled
- No other cell, sheet or formatting changes

**Fail:**
- E or F cannot be chosen
- An answered control is left empty
- A cell outside the chosen columns changes
