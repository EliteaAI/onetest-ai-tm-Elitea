---
id: ELITEA-5437
title: "SCIM Provisioning — Renaming the group in Entra or the project in ELITEA keeps the link"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5437: SCIM Provisioning — Renaming the group in Entra or the project in ELITEA keeps the link

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify that the link is kept by id, and that the project name belongs to ELITEA.

**Coverage:**
- Group rename
- Project rename
- Membership still synced after renames

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- A provisioned group **G** linked to project **P**, with member E1.

## Test Data

| Field | Value |
|-------|-------|
| New group name | `<G> renamed` |
| New project name | `<P> local name` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Rename G in Entra and provision on demand. | In SCIM Provisioning → Groups, G shows the new name and is still linked to **P**. |
| 2 | Open P. | P keeps its old name (IdP renames do not rename the project). |
| 3 | Rename P in ELITEA. | The group row shows the new project name; the link stays. |
| 4 | Add user E2 to G in Entra and provision on demand. | E2 is added to P as a synced viewer. |

## Expected Final State

G is still linked to P under both new names.

## Pass/Fail Criteria

**Pass:**
- The link and sync survive both renames.

**Fail:**
- A new project is created, P is renamed by the IdP, or sync stops.
