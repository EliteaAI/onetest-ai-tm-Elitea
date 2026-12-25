---
id: ELITEA-5761
title: "When the documents of the area do not answer, the search widens and the answer records the step that found it"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:control-areas, issue:7971]
requirements: [7971]
---
# ELITEA-5761: When the documents of the area do not answer, the search widens and the answer records the step that found it

**Module:** Questionnaire (Control areas) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7971 · **AC:** AC4

**Objective:** Verify that a wrong or incomplete mapping does not leave a question without an answer that another document holds.

**Coverage:**
- Widening past the area step
- The recorded step and the references of the answer
- The chosen area is kept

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
| 1 | Check the mapping: the Cryptography area. | Its only policy is the acceptable-use policy document, which does not describe encryption keys. |
| 2 | Open run R and read Q-5. | The question is answered from the data-encryption policy document. |
| 3 | Read the Step column of Q-5. | A wider step than `area_focused`, for example `primary_focused` or `primary_all`. |
| 4 | Read the Area column of Q-5. | Still Cryptography. |
| 5 | Click Download Excel and read the row of Q-5. | Search step is the same wider step (`Primary` or `All primary`, not `Area`), Control area is Cryptography. |

**Note:** The wider steps run in this order: related documents of the hits, portal areas and topics, all primary sources, additional sources; a step that is switched off in Settings is left out. Answer texts and statuses depend on the knowledge sources and can differ between runs.

## Expected Final State

The answer comes from a document outside the mapping and says which step found it.

## Pass/Fail Criteria

**Pass:**
- Q-5 is answered with a reference outside the mapped document
- The recorded step is not the area step
- The area stays

**Fail:**
- Q-5 is Not found although the source holds the answer
- The recorded step is `area_focused`
