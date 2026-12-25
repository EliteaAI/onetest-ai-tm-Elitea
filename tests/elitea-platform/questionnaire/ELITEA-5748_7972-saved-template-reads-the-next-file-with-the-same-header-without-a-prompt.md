---
id: ELITEA-5748
title: "Roles saved as a template read the next file with the same header without the Column roles step"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:column-roles, issue:7972, issue:8120]
requirements: [7972]
---
# ELITEA-5748: Roles saved as a template read the next file with the same header without the Column roles step

**Module:** Questionnaire (Column roles, Configs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7972 · **AC:** AC3

**Objective:** Verify that the confirmed roles are saved in the config and reused for a file with the same layout.

**Coverage:**
- Save as template creates a new config version with the column template
- The next file with the same header has no Column roles step
- That file is extracted by the template roles
- A file with another header is asked again

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A throwaway config with at least one synced knowledge source and no column template

## Test Data

| Field | Value |
|-------|-------|
| File 1 | an invented ISA-style self-assessment workbook. Sheet `Information Security`, a title line in row 1, header in row 2: A `Row_Format`, B `Is_Title?`, C `Control number`, D `Maturity level`, E `Implementation description`, F `Reference documentation`, G `Findings`, H `Control question`, I `Objective`, J `Requirements (must)`, K `Requirements (should)`, L `Additional requirements for high protection needs`, M `Additional requirements for very high protection needs`, V `Further information`, Z `Possible questions`, AA `Possible evidence`; D to G are empty. Section rows have `header` in A, a title level in B and the section name in H (sections 1 Information Security Policies with its sub-row 1.1 of the same name, 1.2 Organization of Information Security, 1.3 Asset Management). Control rows: 1.1.1, 1.2.1, 1.2.2, 1.3.1, 1.3.2, 1.3.3. A second sheet `Welcome` holds one text cell. The file can be built with the script in the comments of EliteaAI/elitea_issues#8120 |
| File 2 | the same layout under another name, with two control question texts changed (rows of 1.1.1 and 1.2.2) |
| File 3 | a copy of File 2 with one header text of `Information Security` changed |
| Template name | `Column roles: ISA test` |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New run with File 1 and the config, click Start sync and extraction, then Use these roles. | The roles are saved and the field Template name with Save as template appears under the table. |
| 2 | Enter the template name and click Save as template. | `Template "Column roles: ISA test" is saved in the config.` |
| 3 | API: GET configs/<config_id>. | current_version is one higher. latest.column_templates holds one template with the name, the header signature and the confirmed roles. |
| 4 | New run with File 2 and the same config, click Start sync and extraction. | No Column roles step. The run starts at once and stops in Review questions. |
| 5 | Read the event log and the questions. | The sheet is `read by column roles`. The two changed question texts are present, with the same requirement levels and context as File 1 gives. |
| 6 | New run with File 3 and the same config, click Start sync and extraction. | The Column roles step is shown again: the header does not match the template. |

**Note:** The template keeps the title rows rule of the first run. Until bug EliteaAI/elitea_issues#8120 is fixed, File 2 also gives the section rows 1.2 and 1.3 as questions and the group `header`; that part is checked by ELITEA-5747.

## Expected Final State

The config holds the column template and later files of this layout need no prompt.

## Pass/Fail Criteria

**Pass:**
- The template is saved in a new config version
- File 2 has no Column roles step and is read by the roles
- File 3 is asked again

**Fail:**
- File 2 shows the Column roles step
- File 2 is read without the roles
- File 3 is read by the template
