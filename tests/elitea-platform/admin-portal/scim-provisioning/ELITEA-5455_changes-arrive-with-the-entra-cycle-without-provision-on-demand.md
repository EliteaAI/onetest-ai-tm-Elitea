---
id: ELITEA-5455
title: "SCIM Provisioning — Changes arrive with the regular Entra cycle without Provision on demand"
priority: low
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5455: SCIM Provisioning — Changes arrive with the regular Entra cycle without Provision on demand

**Module:** admin-portal/scim-provisioning · **Priority:** Low · **Type:** Functional

**Objective:** Verify end-to-end sync with only the scheduled Entra cycle and the ELITEA schedule.

**Coverage:**
- Entra 40-minute cycle
- ELITEA 15-minute scim_sync schedule
- New group
- Member removal

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Note the time of Entra's last provisioning cycle (Provisioning → Overview).

## Test Data

N/A: uses the users, groups and projects from the preconditions.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In Entra, assign a new group with one member, and remove a user from another provisioned group. Do **not** use Provision on demand. | Changes are saved in Entra. |
| 2 | Check SCIM Provisioning before the next Entra cycle. | No change yet. |
| 3 | After the next Entra cycle (about 40 min), check again. | The new group has a project with its member; the removed user is no longer in the other project. |
| 4 | Check the schedule `scim_sync` in the platform schedules. | It exists, is active, runs every 15 minutes. |

## Expected Final State

Both changes are applied without manual triggers.

## Pass/Fail Criteria

**Pass:**
- Changes arrive with the cycle.

**Fail:**
- Changes need a manual trigger.
