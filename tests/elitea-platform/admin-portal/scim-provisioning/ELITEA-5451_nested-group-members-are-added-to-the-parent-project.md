---
id: ELITEA-5451
title: "SCIM Provisioning — Members of nested groups are added to the parent group's project"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5451: SCIM Provisioning — Members of nested groups are added to the parent group's project

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify transitive membership through Microsoft Graph.

**Coverage:**
- Child group members in parent project
- Un-nesting
- Unassigned child group ignored
- Multi-level chain and cycle
- Groups overview

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Nested groups configured with the GOOD app (previous case).
- Entra groups: **PARENT** (member UP) contains **CHILD** (member UC, assigned to the app) and **CHILDX** (member UX, **not** assigned).
- **Note:** Nested groups must be assigned to the enterprise app themselves; members of unassigned child groups are ignored by design.

## Test Data

| Field | Value |
|-------|-------|
| Chain variant | A contains B, B contains C, C contains A (cycle); each with one user, all assigned |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Assign PARENT and CHILD to the app, provision on demand, then click **Read nesting now**. | Groups list: PARENT shows "has CHILD", CHILD shows "in PARENT"; PARENT Members shows direct/effective counts. |
| 2 | Open PARENT's project members. | UP and UC are synced viewers; UX is **not** added (CHILDX is not assigned). |
| 3 | Remove CHILD from PARENT in Entra, then click Read nesting now. | UC is removed from PARENT's project and stays in CHILD's project. |
| 4 | Create the chain variant, assign all three, provision and read nesting. | No hang or error; each of the three projects has all three users. |

## Expected Final State

Nested membership is reflected in the parent projects.

## Teardown

- Unassign and delete the test groups.

## Pass/Fail Criteria

**Pass:**
- Transitive members added and removed correctly; cycle handled.

**Fail:**
- Nested members missing or not removed, or the cycle breaks the sync.
