---
id: ELITEA-5727
title: "Uploading a mapping file creates a mapping whose areas show their synonyms, policies and links, and a name that is taken is refused"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:mapping, issue:7970]
requirements: [7970]
---
# ELITEA-5727: Uploading a mapping file creates a mapping whose areas show their synonyms, policies and links, and a name that is taken is refused

**Module:** Questionnaire (Control-area mapping) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7970 · **AC:** AC1

**Objective:** Verify that an uploaded .xlsx or .csv file becomes a mapping with every area of the file, and that names are unique.

**Coverage:**
- Upload of .xlsx and .csv, preview before saving, Create mapping
- Mappings list: name, version, number of areas, configs that use it, owner, date
- Each area shows its ID, scope note, synonyms and policies with their status
- A second mapping with the same name, also in other letter case, is refused
- The downloadable template can be uploaded

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- At least one source whose documents are synced

## Test Data

| Field | Value |
|-------|-------|
| A source with a synced catalog | a source that holds synthetic policy documents, e.g. Backup policy.pdf, Incident management procedure.pdf and Acceptable use policy.pdf |
| Mapping file | a .xlsx with the columns Area, Area ID, Synonyms, Scope note, Policy, Link; 3 areas and 5 policies (one policy in each of the first two areas, three in the third) |
| CSV file | the same content saved as UTF-8 CSV |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the editor, open Mappings and choose Upload a mapping. Pick the .xlsx file. | The dialog shows the file, the header row, the column roles, the number of areas and policies (3 areas, 5 policies), the areas and how many entries need a decision. Create mapping is disabled until a name is typed. |
| 2 | Type a name and choose Create mapping. | The mapping page opens with the version chip v1. |
| 3 | Read the areas on the mapping page. | All 3 areas are there. Each shows its name, synonyms, ID and scope note, and a table of its policies with Entry, Status and Catalog document. |
| 4 | Open the Mappings list. | The row shows the name, v1, 3 areas, Not used, the owner and the date of the save. |
| 5 | Choose Download current version and compare the Link column of the file with the links of your upload file. | Every policy of the upload file is there with its link. |
| 6 | Upload the file again with the same name written in another letter case. | The mapping is not created: a mapping with this name exists; upload a new version on it (API: 409). |
| 7 | Upload the CSV file under a new name. | A mapping with the same 3 areas and 5 policies is created. |
| 8 | On the Mappings list choose Download template, then upload the downloaded file under a new name. | The template is an .xlsx with two example areas. It uploads with its columns detected; its made-up policies are listed as not found. |

**Note:** The mapping page shows each policy with its status and catalog document, but not the link of the file, so the links are checked in the downloaded file.

## Expected Final State

Each uploaded file is a mapping in the project library with all its areas, synonyms, policies and links.

## Pass/Fail Criteria

**Pass:**
- The number of areas and policies equals the file
- Synonyms, scope notes and links are kept
- The taken name is refused

**Fail:**
- An area, synonym, policy or link of the file is missing
- Two live mappings with the same name can be made
