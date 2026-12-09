---
id: ELITEA-5448
title: "SCIM Provisioning — Unlink removes synced members and the group is mapped again by name"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5448: SCIM Provisioning — Unlink removes synced members and the group is mapped again by name

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify the admin Unlink action.

**Coverage:**
- Unlink action
- Synced members removed
- Project stays active
- Remap by current group name

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- Group G linked to project P (same name) with synced member S and manual member M.

## Test Data

N/A: uses the users, groups and projects from the preconditions.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In SCIM Provisioning → Groups, click **Unlink** on G and confirm. | A confirmation explains what happens; the request is accepted. |
| 2 | Check P right after the unlink. | S is removed, M stays, P is **not** suspended. |
| 3 | Wait for the next sync (or click Sync now). | G is linked again to P (P still has G's name) and S is added back. |
| 4 | Rename P in ELITEA, then Unlink G again and wait for the sync. | G gets a **new** project with its name; P keeps only M. |

## Expected Final State

G is linked to a project named like the group; P is a normal project.

## Teardown

- Delete the extra project if not needed.

## Pass/Fail Criteria

**Pass:**
- Unlink works as described; the UI text explains the remap.

**Fail:**
- Unlink suspends P, removes M, or the group is not mapped again.
