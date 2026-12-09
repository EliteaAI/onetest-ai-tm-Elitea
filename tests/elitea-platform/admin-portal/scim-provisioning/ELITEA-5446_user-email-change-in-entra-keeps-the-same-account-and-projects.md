---
id: ELITEA-5446
title: "SCIM Provisioning — A user whose email/UPN changes in Entra keeps the same account and synced projects"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5446: SCIM Provisioning — A user whose email/UPN changes in Entra keeps the same account and synced projects

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify that an email or UPN change in the IdP does not cut the user off from synced projects.

**Coverage:**
- UPN and mail change
- Account email update
- Login after change
- Project access

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).
- Synced Entra user **E4** (member of project P through group G). Note E4's ELITEA user id.
- **Note:** Known defect EliteaAI/elitea_issues#7953 (2026-12-09, stage2): the user gets a new empty account. Expected to fail until it is fixed.

## Test Data

| Field | Value |
|-------|-------|
| Old UPN/mail | `qa.rename.old@<tenant domain>` |
| New UPN/mail | `qa.rename.new@<tenant domain>` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In Entra, change E4's UPN and mail to the new value and provision on demand for E4. | Entra reports the user updated. |
| 2 | Check Users audit in SCIM Provisioning. | E4's row shows the new email and the same linked ELITEA account. |
| 3 | Sign in to ELITEA as E4 with the new UPN. | Login succeeds into the **same** ELITEA user id. |
| 4 | Open the project switcher. | P is listed. |
| 5 | As platform admin, search Admin Portal → Users for the old and new emails. | One account, showing the new email. |

## Expected Final State

E4 keeps one account and access to P.

## Pass/Fail Criteria

**Pass:**
- Same account and projects after the change.

**Fail:**
- A new empty account is created, or P is missing.
