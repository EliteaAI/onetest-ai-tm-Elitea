---
id: ELITEA-5444
title: "SCIM Provisioning — SCIM does not lift a suspension made by an admin"
priority: low
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5444: SCIM Provisioning — SCIM does not lift a suspension made by an admin

**Module:** admin-portal/scim-provisioning · **Priority:** Low · **Type:** Functional

**Objective:** Verify that SCIM only undoes its own suspensions.

**Coverage:**
- Admin suspension
- IdP disable and enable
- suspended_by_scim flag

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Synced Entra user E1.

## Test Data

N/A: uses the users, groups and projects from the preconditions.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As platform admin, suspend E1 in Admin Portal → Users. | E1 is suspended. |
| 2 | Disable E1 in Entra and provision, then enable E1 and provision again. | Provisioning succeeds. |
| 3 | Check E1 in Admin Portal → Users. | E1 is **still suspended** (SCIM did not suspend it, so it does not unsuspend it). |

## Expected Final State

E1 remains suspended by the admin.

## Teardown

- Unsuspend E1 manually.

## Pass/Fail Criteria

**Pass:**
- The admin's suspension stays.

**Fail:**
- SCIM unsuspends E1.
