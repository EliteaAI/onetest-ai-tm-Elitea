---
id: ELITEA-5442
title: "SCIM Provisioning — A user disabled in Entra is suspended in ELITEA and restored when enabled again"
priority: high
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5442: SCIM Provisioning — A user disabled in Entra is suspended in ELITEA and restored when enabled again

**Module:** admin-portal/scim-provisioning · **Priority:** High · **Type:** Functional

**Objective:** Verify user deactivation and reactivation from the IdP.

**Coverage:**
- Disable in Entra
- Account suspension
- Removal from synced projects
- Re-enable
- Role after re-enable

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Entra user **E1** is a synced member of project P (promoted to editor in ELITEA) and has a manual membership in another project Q.
- **Note:** By design the whole ELITEA account is suspended, not only the synced projects.

## Test Data

N/A: uses the users, groups and projects from the preconditions.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In Entra, set E1 **Account enabled = No** and provision on demand for E1. | Entra reports the user updated (soft delete / "skipped" is shown for disabled users). |
| 2 | In Admin Portal → Users, find E1. | E1's account is **suspended**. Users audit shows E1 as inactive. |
| 3 | Check P's members. | E1 is removed from P. |
| 4 | Try to sign in to ELITEA as E1. | Access is denied (suspended account). |
| 5 | In Entra, enable E1 again and provision on demand. | E1's account is no longer suspended. |
| 6 | Check P and Q. | E1 is back in P as a synced **viewer** (the editor role is not restored); Q membership is unchanged. |

## Expected Final State

E1 is active again, viewer in P, still in Q.

## Pass/Fail Criteria

**Pass:**
- Suspension and restore follow Entra.

**Fail:**
- E1 keeps access while disabled, or is not restored.
