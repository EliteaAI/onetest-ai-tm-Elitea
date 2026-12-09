---
id: ELITEA-5433
title: "SCIM Provisioning — An Entra group assigned to the app becomes a team project with its members as viewers"
priority: high
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5433: SCIM Provisioning — An Entra group assigned to the app becomes a team project with its members as viewers

**Module:** admin-portal/scim-provisioning · **Priority:** High · **Type:** Functional

**Objective:** Verify the main flow: an assigned Entra group creates a team project and its members are added as viewers.

**Coverage:**
- Group provisioning
- Project creation
- New ELITEA account for a new user
- Viewer role
- scim_managed flag

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Entra users **E1** and **E2** with a mail address; E2 has never used ELITEA.
- No ELITEA project is named like the new group.

## Test Data

| Field | Value |
|-------|-------|
| Entra group | Security group `QA-SCIM-<date>` with members E1 and E2 |
| Group overview API | `GET {{base_url}}/api/v2/admin/scim_groups/administration` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In Entra, create the group with E1 and E2 and assign it to the ELITEA enterprise app. Run Provision on demand for the group (with its members). | Entra reports the group and both users created/updated in the app with no errors. |
| 2 | In ELITEA → SCIM Provisioning → **Groups**, refresh. | The group is listed with status **Active**, a linked project with the same name, Members = 2. |
| 3 | Open Admin Portal → Projects and find the project. | A team project with the group's name exists and is marked as SCIM-managed (`scim_managed`). |
| 4 | Open the project's Users (Admin Portal or project Settings → Users). | E1 and E2 are members with the **viewer** role and are marked as synced from the identity provider. |
| 5 | Check Users audit and Admin Portal → Users for E2. | E2 has an ELITEA account with E2's email, linked to the SCIM user, status Active. |
| 6 | Sign in to ELITEA as E1. | The new project is in E1's project switcher; E1 has viewer access. |

## Expected Final State

The group is linked to a new team project; both users are synced viewers.

## Teardown

- Unassign the group from the app (see the group removal case) or keep it for later cases.

## Pass/Fail Criteria

**Pass:**
- Project created with the group name; members are viewers and marked synced.

**Fail:**
- No project, wrong name, members missing or with another role, or E2 has no account.
