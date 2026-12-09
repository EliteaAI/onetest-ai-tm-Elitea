---
id: ELITEA-5434
title: "SCIM Provisioning — A group links to an existing team project with the same name and keeps its manual members"
priority: high
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5434: SCIM Provisioning — A group links to an existing team project with the same name and keeps its manual members

**Module:** admin-portal/scim-provisioning · **Priority:** High · **Type:** Functional

**Objective:** Verify that a group is linked by name (case-insensitive) to an existing team project instead of creating a new one.

**Coverage:**
- Link by name
- Case-insensitive match
- Manual members untouched
- Existing role kept for a user who is also in the group

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Team project **P** named `QA Link Project` with a manual admin **A** and a manual editor **M**.
- Entra user **E1** (not in P) and the user **M** also exists in Entra.

## Test Data

| Field | Value |
|-------|-------|
| Entra group name | `qa link project` (different case) |
| Group members | E1 and M |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create the Entra group `qa link project` with E1 and M, assign it to the app and provision on demand. | Provisioning succeeds. |
| 2 | In SCIM Provisioning → Groups, find the group. | Status **Active**, linked to the existing project **P** (same id). No second project is created. |
| 3 | Open P → Users. | A is still admin, M is still **editor** and not marked synced (M was a member before the link). E1 is added as a synced **viewer**. |
| 4 | Remove M from the Entra group and provision on demand. | M stays in P with the editor role (SCIM never removes members it did not add). |
| 5 | Remove E1 from the Entra group and provision on demand. | E1 is removed from P. |

## Expected Final State

P is linked to the group; only E1's membership was managed by SCIM.

## Pass/Fail Criteria

**Pass:**
- Existing project linked, manual members and their roles untouched.

**Fail:**
- A new project is created, or a manual member is changed or removed.
