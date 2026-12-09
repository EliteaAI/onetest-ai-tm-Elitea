---
id: ELITEA-5431
title: "SCIM Provisioning — Token rotate and revoke take effect at once"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5431: SCIM Provisioning — Token rotate and revoke take effect at once

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify that rotating a token replaces it and revoking a token stops the IdP from calling ELITEA.

**Coverage:**
- Rotate
- Revoke
- Old/new token behaviour
- Several tokens

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- An active SCIM token **T1** (copy of the full value).

## Test Data

| Field | Value |
|-------|-------|
| Check call | `GET {{base_url}}/api/v2/admin/scim/administration/Users?count=1` with `Authorization: Bearer <token>` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Make the check call with T1. | HTTP 200, a SCIM ListResponse. |
| 2 | In Tokens, click **Rotate** on T1 and confirm. | A new token **T2** is shown once (same name). T1 row becomes **Revoked**, T2 row is **Active**. |
| 3 | Make the check call with T1. | HTTP 401 (`SCIM_TOKEN_INVALID`). |
| 4 | Make the check call with T2. | HTTP 200. |
| 5 | Click **Revoke** on T2 and confirm. | T2 becomes **Revoked**; no Rotate/Revoke actions on revoked rows. |
| 6 | Make the check call with T2. In Entra, run Test Connection with T2. | HTTP 401; Entra Test Connection fails. |
| 7 | Issue a new token so provisioning can continue, and put it in Entra. | Test Connection succeeds again. |

## Expected Final State

Only the newest token is active; revoked tokens are refused.

## Pass/Fail Criteria

**Pass:**
- Rotate and revoke apply immediately.

**Fail:**
- A rotated or revoked token still works, or the new token does not.
