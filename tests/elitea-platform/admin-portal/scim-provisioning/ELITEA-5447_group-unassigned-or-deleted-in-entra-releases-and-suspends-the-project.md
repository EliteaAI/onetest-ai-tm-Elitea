---
id: ELITEA-5447
title: "SCIM Provisioning — A group unassigned or deleted in Entra removes synced members and suspends the project"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5447: SCIM Provisioning — A group unassigned or deleted in Entra removes synced members and suspends the project

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify what happens to the project when its group leaves the app.

**Coverage:**
- Unassign group
- Delete group
- Synced members removed
- Manual members kept
- Project suspended and unlinked

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Group G linked to project P with synced members S1, S2 and a manual admin A.
- **Note:** Suspending a project that existed before the link (a manual project) is by design.

## Test Data

| Field | Value |
|-------|-------|
| Variants | A: unassign G from the enterprise app. B: delete G in Entra. |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Variant A: unassign G from the app and provision on demand for G. | Entra reports the group deleted in the app. |
| 2 | In SCIM Provisioning → Groups, find G. | G is shown as **Removed** (greyed) with no project. |
| 3 | Open Admin Portal → Projects and find P. | P is **suspended** and no longer SCIM-managed. |
| 4 | Check P's members. | S1 and S2 are removed; A is still a member. |
| 5 | Repeat with variant B on another group. | Same result. |

## Expected Final State

P is suspended, unlinked, with only manual members.

## Teardown

- Unsuspend P if it is still needed.

## Pass/Fail Criteria

**Pass:**
- Synced members removed, manual kept, project suspended and unlinked.

**Fail:**
- Synced members stay, manual members are removed, or the project stays linked.
