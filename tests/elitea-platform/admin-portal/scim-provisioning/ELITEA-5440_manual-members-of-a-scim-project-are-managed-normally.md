---
id: ELITEA-5440
title: "SCIM Provisioning — Manual members of a SCIM project can be added and removed as usual"
priority: high
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5440: SCIM Provisioning — Manual members of a SCIM project can be added and removed as usual

**Module:** admin-portal/scim-provisioning · **Priority:** High · **Type:** Functional

**Objective:** Verify that only synced members are protected, and that a mixed removal is refused as a whole.

**Coverage:**
- Invite manual member
- Remove manual member
- Mixed removal
- Sync never removes manual members

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A SCIM project **P** with a synced member **S** and project admin **PA**.

## Test Data

| Field | Value |
|-------|-------|
| Manual member | `qa.manual.<date>@<domain>` (new or existing ELITEA user) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As PA, invite the manual member to P with the viewer role. | The user is added and not marked synced. |
| 2 | Click **Sync now** on P's group in SCIM Provisioning (as platform admin). | The manual member stays in P. |
| 3 | As PA, remove the manual member and S together (select both, or `DELETE ...?id[]=<manual>,<S>`). | HTTP 403 for the whole request; **nobody** is removed. |
| 4 | As PA, remove only the manual member. | The manual member is removed. |

## Expected Final State

P has S and PA; the manual member is gone.

## Pass/Fail Criteria

**Pass:**
- Manual members are managed normally; a mixed removal changes nothing.

**Fail:**
- A manual member cannot be added/removed, is removed by sync, or a mixed removal partly succeeds.
