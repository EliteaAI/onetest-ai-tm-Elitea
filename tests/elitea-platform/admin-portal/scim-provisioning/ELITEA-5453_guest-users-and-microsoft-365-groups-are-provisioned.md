---
id: ELITEA-5453
title: "SCIM Provisioning — Guest (B2B) users and Microsoft 365 groups are provisioned"
priority: low
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5453: SCIM Provisioning — Guest (B2B) users and Microsoft 365 groups are provisioned

**Module:** admin-portal/scim-provisioning · **Priority:** Low · **Type:** Functional

**Objective:** Verify group and member types other than member users in security groups.

**Coverage:**
- Guest user (#EXT#) with mail
- Microsoft 365 (Unified) group
- Mail used as the ELITEA email

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- A guest user **GU** (UPN `name_domain#EXT#@<tenant>`, mail `name@domain`).
- A Microsoft 365 group **M365** assigned to the app.

## Test Data

N/A: uses the users, groups and projects from the preconditions.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add GU to a security group assigned to the app and provision on demand. | GU is provisioned without errors. |
| 2 | Check Users audit and the project members. | GU's ELITEA account uses the **mail** address (not the `#EXT#` UPN) and is a synced viewer. |
| 3 | Add a member user to M365 and provision on demand. | M365 is linked to a project and the user is a synced viewer. |
| 4 | If the guest also has a member account in the tenant with the same alias, provision both. | Both are provisioned (if Entra reports `externalId` 409 uniqueness, record it: the Entra mapping should use objectId for externalId). |

## Expected Final State

Guests and M365 groups are synced like other users and groups.

## Pass/Fail Criteria

**Pass:**
- Guest and M365 group provisioned.

**Fail:**
- Guest gets the #EXT# email or fails, or M365 groups are not linked.
