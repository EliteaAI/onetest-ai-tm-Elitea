---
id: ELITEA-5452
title: "SCIM Provisioning — A dynamic Entra group adds and removes project members by its rule"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5452: SCIM Provisioning — A dynamic Entra group adds and removes project members by its rule

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify dynamic (rule-based) security groups.

**Coverage:**
- Dynamic membership rule
- Members added
- Member dropped by the rule
- Account suspension when no group is left

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Entra ID P1 (dynamic groups). Users D1 and D2 with department `QA-SCIM-DYN`.
- **Note:** Suspension in step 4 is by design (the user is out of scope of the app), but a department change can lock the user out of ELITEA.

## Test Data

| Field | Value |
|-------|-------|
| Rule | `(user.department -eq "QA-SCIM-DYN")` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create a dynamic security group with the rule, wait until Entra lists D1 and D2 as members (about 1 min), assign it to the app and provision on demand. | A project is created with D1 and D2 as synced viewers. |
| 2 | Change D1's department to another value and wait until Entra drops D1 from the group. | D1 is no longer a member in Entra. |
| 3 | Provision on demand for the group (or wait for the cycle). | D1 is removed from the project; D2 stays. |
| 4 | Check D1's ELITEA account. | If the dynamic group was D1's only assigned group, the account is **suspended** (Entra sends a soft delete). Otherwise it stays active. |

## Expected Final State

The project has D2 only.

## Teardown

- Delete the dynamic group and the test users.

## Pass/Fail Criteria

**Pass:**
- Membership follows the rule.

**Fail:**
- D1 stays in the project, or D2 is removed.
