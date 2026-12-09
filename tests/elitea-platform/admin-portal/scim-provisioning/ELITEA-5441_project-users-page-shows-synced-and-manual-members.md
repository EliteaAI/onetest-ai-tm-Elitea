---
id: ELITEA-5441
title: "SCIM Provisioning — Project Users page and admin lists show which members are synced"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5441: SCIM Provisioning — Project Users page and admin lists show which members are synced

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify the UI markers for SCIM projects and synced members.

**Coverage:**
- Synced marker
- Hidden remove action
- Invite still available
- Admin Portal Projects and Users markers

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A SCIM project **P** with synced member S and manual member M; project admin PA.

## Test Data

N/A: uses the users, groups and projects from the preconditions.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As PA, open P → Settings → Users. | S has a synced-from-IdP marker (with a tooltip); M has none. |
| 2 | Hover/open the actions of S and of M. | S: no remove action (or disabled with an explanation), role change available. M: remove and role change available. |
| 3 | Check that the invite/add member control is present. | Inviting members is available. |
| 4 | As platform admin, open Admin Portal → Projects. | P is marked as SCIM-managed. |
| 5 | Open Admin Portal → Users and find S. | S is marked as SCIM-provisioned; M is not (unless M is also provisioned). |

## Expected Final State

Synced and manual members are clearly different in the UI.

## Pass/Fail Criteria

**Pass:**
- All markers and actions are as described.

**Fail:**
- A marker is missing, or the UI offers removing a synced member.
