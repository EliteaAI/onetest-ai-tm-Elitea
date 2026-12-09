---
id: ELITEA-5443
title: "SCIM Provisioning — Platform admins and system accounts are never suspended by SCIM"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5443: SCIM Provisioning — Platform admins and system accounts are never suspended by SCIM

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify that SCIM cannot lock out administrators.

**Coverage:**
- Platform admin disabled in IdP
- `@centry.user` system account
- Existing manual admin role kept

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- A platform admin **PAD** whose email exists in Entra and who is a manual **admin** of project P.
- P's group in Entra; add PAD to it.

## Test Data

N/A: uses the users, groups and projects from the preconditions.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add PAD to P's Entra group and provision on demand. | PAD stays a manual admin of P (not marked synced, role unchanged). |
| 2 | Disable PAD in Entra and provision on demand. | PAD's ELITEA account is **not** suspended. |
| 3 | Sign in as PAD. | Login works; Admin Portal is available. |
| 4 | Enable PAD in Entra again. | No change in ELITEA. |

## Expected Final State

PAD is active and still admin of P.

## Teardown

- Remove PAD from the Entra group.

## Pass/Fail Criteria

**Pass:**
- Admins are never suspended by SCIM.

**Fail:**
- PAD is suspended or loses the admin role.
