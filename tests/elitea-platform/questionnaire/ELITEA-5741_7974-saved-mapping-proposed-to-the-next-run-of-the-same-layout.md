---
id: ELITEA-5741
title: "A saved output mapping is proposed to the next run of the config for a file with the same layout, not to the run that saved it"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:fill-original, issue:7974]
requirements: [7974]
---
# ELITEA-5741: A saved output mapping is proposed to the next run of the config for a file with the same layout, not to the run that saved it

**Module:** Questionnaire (Fill original file) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7974 · **AC:** AC3

**Objective:** Verify that the output columns are chosen once per layout and reused.

**Coverage:**
- Save mapping of a sheet makes a new config version with a column template
- The next run proposes the columns from the template (outputs_source template)
- The saving run keeps its pinned config version
- A different header layout gets no template

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- A throwaway config with at least one synced source of synthetic policy documents
- Run R1 of this config, finished, made from a copy of the workbook below with columns D to G set to Not used (see ELITEA-5740 step 1)

## Test Data

| Field | Value |
|-------|-------|
| File 1 | `test-data/questionnaire-extraction/TD-20_isa_style_multi_tab.xlsx`, an ISA-style self-assessment workbook (question tabs Security and Privacy; columns D Maturity level, E Implementation description, F Reference documentation and G Findings/Assessment result are empty) |
| File 2 | The same workbook saved under another name (same header rows) |
| File 3 | A copy with one header text of the question tabs changed |
| Mapping | Answer → E, References → F, Status or notes → G |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | On R1 click Fill original file, set the three outputs on Security, enter a Template name and click Save mapping. | `Mapping of Security is saved in the config.` The config has a new version that holds the column template. |
| 2 | Close the dialog and open Fill original file on R1 again. | The saved columns are not preselected: R1 keeps the config version it started with. |
| 3 | Start run R2 of the config (latest version) with File 2, wait until it finishes and click Fill original file. | Security and Privacy (same header row) show Answer E, References F and Status or notes G with the text `The mapping comes from a saved template.` |
| 4 | API: GET runs/<R2>/filled-export/layout?file=<File 2 name>. | 200. The sheets Security and Privacy have outputs_source `template` and the three letters. |
| 5 | Click Fill file without changing anything and download the copy. | The answers, documents and status are in E, F and G of both tabs. |
| 6 | Start run R3 of the config with File 3 and click Fill original file. | The changed tab does not say that the mapping comes from a saved template and does not preselect the saved columns. |

**Note:** Until bug EliteaAI/elitea_issues#8117 is fixed, E, F and G can be chosen on R1 only after their column roles are removed in question review. The number of questions R2 finds depends on the column roles of the template and is not part of this case.

## Expected Final State

The mapping is stored in the config and used by later runs for files with the same header.

## Pass/Fail Criteria

**Pass:**
- The mapping is saved
- R2 proposes it from the template
- R1 and a different layout do not

**Fail:**
- R2 does not propose the saved columns
- A file with another header gets the saved columns
- Saving fails on an editable config
