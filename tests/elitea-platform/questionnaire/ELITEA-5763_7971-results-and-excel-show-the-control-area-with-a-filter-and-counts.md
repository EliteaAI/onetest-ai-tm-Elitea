---
id: ELITEA-5763
title: "The results view filters and counts by control area and the Excel file has Control area and Area confidence columns"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:control-areas, issue:7971]
requirements: [7971]
---
# ELITEA-5763: The results view filters and counts by control area and the Excel file has Control area and Area confidence columns

**Module:** Questionnaire (Control areas) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7971 · **AC:** AC6

**Objective:** Verify that the control area of each answer is visible, can be filtered and is exported.

**Coverage:**
- Area and Area confidence columns
- Control area filter with a count per area
- Excel columns Control area and Area confidence
- API `areas` counts and `area` filter

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A synced primary knowledge source with generic security policy documents: access control, incident management, incident handling, backup, business continuity, data encryption and acceptable use
- Config A uses this source and the mapping of the test data; every policy entry of the mapping is matched to a document (a name that matches several documents is chosen by hand)
- A finished run R of the question file with config A (upload, start sync and extraction, confirm the review)

## Test Data

| Field | Value |
|-------|-------|
| Mapping file | a .xlsx with the columns Area, Area ID, Synonyms, Scope note, Policies; 5 areas, one policy document each: see the table below |
| Question file | a .xlsx with the columns No. and Question, 6 rows: see the table below |

| Area | Synonyms | Policy document of the area |
|------|----------|-----------------------------|
| Identity and access management | logical access control; user access review; privileged access; account provisioning | the access-control policy document |
| Security incident management and response | security incident; breach notification; incident reporting | the incident-management policy document |
| Backup and recovery | restore test; data copies; disaster recovery | the backup policy document |
| Business continuity | continuity plan; crisis management | the business-continuity policy document |
| Cryptography | encryption keys; digital signing; key management | the acceptable-use policy document (wrong on purpose, so the search has to widen) |

| No. | Question |
|-----|----------|
| Q-1 | How often are user access rights reviewed, and who approves the review? |
| Q-2 | How must an employee report a suspected security incident, and in what time? |
| Q-3 | Describe how logical access control is enforced for company systems. |
| Q-4 | How often are restores from backup tested? |
| Q-5 | How are encryption keys generated, stored and rotated? |
| Q-6 | Which brand of coffee machines is used in the company offices? |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open run R and read the column headers of the results. | They include Area and Area confidence. |
| 2 | Open the filter `Control area`. | `All areas`, then each area that has answers with its count: Backup and recovery (1), Cryptography (1), Identity and access management (2), Security incident management and response (1). Business continuity has no question and is not listed. |
| 3 | Choose Identity and access management. | Only Q-1 and Q-3 are listed. |
| 4 | Choose All areas. | All 6 questions are listed. |
| 5 | Click Download Excel and read the headers of sheet Answers. | `Control area` and `Area confidence` follow `Focus area`. |
| 6 | Read these two columns for Q-1 to Q-5. | Control area is the area of the results view; Area confidence is the same value as a number from 0 to 1. |
| 7 | Read the row of Q-6 and the sheet Summary. | Q-6 has an empty Control area and the flag `area_uncertain`; Summary has `Flag: Area not sure` 1. |
| 8 | API: GET runs/<run_id>/answers?area=Identity%20and%20access%20management. | 200. `total` 2 (Q-1, Q-3). `areas` still lists all four areas with their counts. |

**Note:** The counts assume the classification of ELITEA-5758, ELITEA-5759 and ELITEA-5762.

## Expected Final State

The control areas can be reviewed on screen and in the file.

## Pass/Fail Criteria

**Pass:**
- The counts match the answers
- The filter lists exactly the questions of the area
- The Excel columns match the results view

**Fail:**
- A count differs from the filtered rows
- The Excel columns are missing or hold another area
