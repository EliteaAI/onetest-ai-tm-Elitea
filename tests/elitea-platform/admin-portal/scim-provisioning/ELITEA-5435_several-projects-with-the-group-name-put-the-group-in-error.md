---
id: ELITEA-5435
title: "SCIM Provisioning — Several team projects with the group's name put the group in error until one is renamed"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5435: SCIM Provisioning — Several team projects with the group's name put the group in error until one is renamed

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify the ambiguous match: two active projects with the same name are not linked automatically.

**Coverage:**
- Ambiguous name match
- Error status and message
- Recovery after rename
- Sync now

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Two active team projects named `QA Twin` (create the second one with the same name).

## Test Data

| Field | Value |
|-------|-------|
| Entra group | `QA Twin` with one member E1 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Assign the Entra group `QA Twin` to the app and provision on demand. | Provisioning succeeds in Entra. |
| 2 | In SCIM Provisioning → Groups, find the group. | Status **Error** with a message like "2 projects named QA Twin: rename all but one in ELITEA". No project is linked; E1 is not added anywhere. |
| 3 | Rename one of the two projects to `QA Twin old`. | Rename succeeds. |
| 4 | Click **Sync now** on the group. | Status becomes **Active**, linked to the project still named `QA Twin`; E1 is added as viewer. |

## Expected Final State

The group is linked to the only project left with its name.

## Pass/Fail Criteria

**Pass:**
- The error is shown and cleared after the rename.

**Fail:**
- The group links to one of the twins at random, or stays in error after the rename.
