---
id: ELITEA-5759
title: "A question that uses a synonym and not the area name goes to the right control area"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:control-areas, issue:7971]
requirements: [7971]
---
# ELITEA-5759: A question that uses a synonym and not the area name goes to the right control area

**Module:** Questionnaire (Control areas) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7971 · **AC:** AC2

**Objective:** Verify that the synonyms of the mapping are used to find the area of a question.

**Coverage:**
- A question with a synonym of an area and without its name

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
| 1 | Check Q-3 in the question file. | It uses the synonym `logical access control` and not the words Identity and access management. |
| 2 | Open run R and read the Area column of Q-3. | Identity and access management. |
| 3 | Read the Area confidence of Q-3. | 50% or higher. |
| 4 | Check the flags of Q-3. | No `Area not sure` flag. |
| 5 | Read the Step column and the references of Q-3. | Step `area_focused`; the references are the access-control policy document. |

## Expected Final State

The synonym question is classified and searched like a question that names the area.

## Pass/Fail Criteria

**Pass:**
- Q-3 is in Identity and access management
- Q-3 is not flagged `Area not sure`

**Fail:**
- Q-3 has no area or another area
