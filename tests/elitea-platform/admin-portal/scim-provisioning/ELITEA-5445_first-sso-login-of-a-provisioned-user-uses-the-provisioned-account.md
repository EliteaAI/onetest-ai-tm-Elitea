---
id: ELITEA-5445
title: "SCIM Provisioning — First SSO login of a provisioned user lands in the account SCIM created"
priority: high
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5445: SCIM Provisioning — First SSO login of a provisioned user lands in the account SCIM created

**Module:** admin-portal/scim-provisioning · **Priority:** High · **Type:** Functional

**Objective:** Verify that a user created by SCIM does not get a duplicate account at first login.

**Coverage:**
- SCIM-created account
- First login
- Project access
- No duplicate

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Entra user **E2** provisioned through a group (project P) who has **never** signed in to ELITEA. Note E2's ELITEA user id.

## Test Data

N/A: uses the users, groups and projects from the preconditions.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `{{base_url}}` in a private window and sign in as E2 with Microsoft. | Login succeeds. |
| 2 | Open the project switcher. | P is listed along with the Private project. |
| 3 | As platform admin, search Admin Portal → Users for E2's email. | One account only, with the noted user id; First login is now set. |

## Expected Final State

E2 uses the SCIM-created account and sees P.

## Pass/Fail Criteria

**Pass:**
- Same account, projects visible.

**Fail:**
- A second account is created or P is missing.
