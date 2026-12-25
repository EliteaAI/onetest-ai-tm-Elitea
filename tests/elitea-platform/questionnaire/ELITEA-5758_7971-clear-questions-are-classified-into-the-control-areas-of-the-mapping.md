---
id: ELITEA-5758
title: "A run with a mapping puts each clear question into the matching control area with a confidence"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:control-areas, issue:7971]
requirements: [7971]
---
# ELITEA-5758: A run with a mapping puts each clear question into the matching control area with a confidence

**Module:** Questionnaire (Control areas) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7971 · **AC:** AC1

**Objective:** Verify that the questions of a run whose config has a mapping are classified into the control areas of that mapping.

**Coverage:**
- Clear questions get the matching area
- Area and Area confidence in the results and in the answer detail
- The run page names the mapping and its version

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
| 1 | Open run R. | The run page shows `Mapping: <mapping name> · v<n>` with the version config A uses. |
| 2 | Read the Area column of Q-1 and Q-2. | Q-1: Identity and access management. Q-2: Security incident management and response. |
| 3 | Read the Area column of Q-4 and Q-5. | Q-4: Backup and recovery. Q-5: Cryptography. |
| 4 | Read the Area confidence column of Q-1, Q-2, Q-4 and Q-5. | Each shows a percentage of 50% or higher. |
| 5 | Open Q-1. | The answer detail shows the area confidence of the answer. |
| 6 | API: GET runs/<run_id>/answers?limit=50. | 200. The answers of Q-1, Q-2, Q-4 and Q-5 hold `area` with the area name of the mapping and `area_confidence` from 0.5 to 1. |

**Note:** A question that clearly covers two areas may also search the documents of a second area; the Area column shows the first one. Answer texts and statuses depend on the knowledge sources and can differ between runs.

## Expected Final State

Every clear question is stored with its control area and a confidence.

## Pass/Fail Criteria

**Pass:**
- Each clear question is in the matching area
- Area names are those of the mapping

**Fail:**
- A clear question is in another area or has none
- An area that is not in the mapping is shown
