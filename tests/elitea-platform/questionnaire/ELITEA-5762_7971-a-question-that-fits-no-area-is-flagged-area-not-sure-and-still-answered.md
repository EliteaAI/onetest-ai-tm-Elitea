---
id: ELITEA-5762
title: "A question that fits no control area is flagged Area not sure and is still searched the normal way"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:control-areas, issue:7971]
requirements: [7971]
---
# ELITEA-5762: A question that fits no control area is flagged Area not sure and is still searched the normal way

**Module:** Questionnaire (Control areas) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7971 · **AC:** AC5

**Objective:** Verify that the app does not force a question into an area and still processes it.

**Coverage:**
- No area and the flag `Area not sure`
- The area step is skipped
- The flag is counted and can be filtered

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
| 1 | Open run R and read Q-6 (coffee machines). | The Area column shows a dash and the row has the flag `Area not sure`. |
| 2 | Read the Step column of Q-6. | Not `area_focused`: the question was searched the normal way. |
| 3 | Read the status of Q-6. | The question has a status like any other; here Not found, because no document states it. |
| 4 | Read `Flags in this run` and choose `Area not sure`. | The count is 1 and the list shows Q-6. |
| 5 | API: GET runs/<run_id>/answers?flag=area_uncertain. | 200. Q-6 with `area: null` and `area_uncertain` in `flags`. |

## Expected Final State

The question has no control area, is flagged, and has been searched and answered or reported as not found.

## Pass/Fail Criteria

**Pass:**
- No area is given to Q-6
- Q-6 has the flag and a final status

**Fail:**
- Q-6 is put into an area of the mapping
- Q-6 stays unanswered in error
