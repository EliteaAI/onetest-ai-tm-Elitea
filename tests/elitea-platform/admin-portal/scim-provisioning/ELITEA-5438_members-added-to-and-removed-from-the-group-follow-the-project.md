---
id: ELITEA-5438
title: "SCIM Provisioning — Users added to or removed from the Entra group are added to or removed from the project"
priority: high
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5438: SCIM Provisioning — Users added to or removed from the Entra group are added to or removed from the project

**Module:** admin-portal/scim-provisioning · **Priority:** High · **Type:** Functional

**Objective:** Verify ongoing membership sync, including users in several groups and leaving and rejoining.

**Coverage:**
- Add member
- Remove member
- User in two groups
- Leave and rejoin
- Project list refresh for the user

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Provisioned groups **G1** (project P1) and **G2** (project P2). Entra user **E3** not in either.

## Test Data

N/A: uses the users, groups and projects from the preconditions.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add E3 to G1 and G2 in Entra and provision on demand. | E3 is a synced viewer in P1 and P2. |
| 2 | As E3, open the project switcher. | P1 and P2 are listed. |
| 3 | Remove E3 from G2 and provision on demand. | E3 is removed from P2 and stays in P1. |
| 4 | As E3, refresh the app. | P2 is no longer listed; P1 is. |
| 5 | Remove E3 from G1, provision, then add E3 back to G1 and provision again. | E3 is removed from P1 and then added back as a synced viewer. |

## Expected Final State

E3 is a synced viewer of P1 only.

## Pass/Fail Criteria

**Pass:**
- Membership follows the Entra groups each time.

**Fail:**
- A user stays in a project after leaving the group, or is not added.
