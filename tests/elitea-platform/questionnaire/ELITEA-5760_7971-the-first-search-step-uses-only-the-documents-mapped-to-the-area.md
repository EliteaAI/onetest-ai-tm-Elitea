---
id: ELITEA-5760
title: "A question with a control area is searched first in the documents mapped to that area only"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:control-areas, issue:7971]
requirements: [7971]
---
# ELITEA-5760: A question with a control area is searched first in the documents mapped to that area only

**Module:** Questionnaire (Control areas) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7971 · **AC:** AC3

**Objective:** Verify that the documents of the chosen area answer the question before anything else is searched, and that the answer records this step.

**Coverage:**
- Step `area_focused` in the results and in the answer detail
- References come from the mapped document only
- Search step `Area` in Excel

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
| 1 | Open run R and read the Step column of Q-1, Q-3 and Q-4. | `area_focused` for all three. |
| 2 | Read the references of Q-1 and Q-3. | Only the access-control policy document, the document mapped to Identity and access management. |
| 3 | Read the references of Q-4. | Only the backup policy document, the document mapped to Backup and recovery. |
| 4 | Open Q-4. | The answer detail shows `Search step: area_focused`. |
| 5 | Click Download Excel and read the column Search step of sheet Answers. | `Area` for Q-1, Q-3 and Q-4. |

**Note:** This holds when the mapped document states the answer. Answer texts and statuses depend on the knowledge sources and can differ between runs.

## Expected Final State

Answers found in the mapped documents cite only those documents and record the area step.

## Pass/Fail Criteria

**Pass:**
- The three answers record the area step
- Their references are only documents of their area

**Fail:**
- An answer of the area step cites a document that is not mapped to its area
- A question the mapped document answers records a wider step
