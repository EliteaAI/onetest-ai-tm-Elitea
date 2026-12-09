---
id: ELITEA-5449
title: "SCIM Provisioning — When the linked project is deleted in ELITEA, the group is mapped again"
priority: low
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5449: SCIM Provisioning — When the linked project is deleted in ELITEA, the group is mapped again

**Module:** admin-portal/scim-provisioning · **Priority:** Low · **Type:** Functional

**Objective:** Verify recovery when the linked project disappears.

**Coverage:**
- Project delete
- Group remap
- Members synced to the new project

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- Group G linked to project P with synced member S.

## Test Data

N/A: uses the users, groups and projects from the preconditions.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As platform admin, delete P. | P is deleted. |
| 2 | Click **Sync now** on G. | G shows status Active with a **new** project named like the group. |
| 3 | Open the new project's members. | S is a synced viewer. |

## Expected Final State

G is linked to a new project.

## Pass/Fail Criteria

**Pass:**
- The group is remapped.

**Fail:**
- The group stays linked to the deleted project or in error.
