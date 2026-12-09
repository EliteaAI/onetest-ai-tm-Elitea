---
id: ELITEA-5432
title: "SCIM Provisioning — SCIM token works only on the SCIM API, SCIM admin pages need a platform admin"
priority: high
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5432: SCIM Provisioning — SCIM token works only on the SCIM API, SCIM admin pages need a platform admin

**Module:** admin-portal/scim-provisioning · **Priority:** High · **Type:** Functional

**Objective:** Verify the security scope of SCIM tokens and of the SCIM admin APIs.

**Coverage:**
- Token scope
- Path tricks
- Fake token
- User JWT on the SCIM API
- Non-admin access

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- An active SCIM token.
- A second user **U2** who is **not** a platform admin (e.g. a project admin), with an API token.

## Test Data

| Field | Value |
|-------|-------|
| Other APIs | `{{base_url}}/api/v2/admin/scim_tokens/administration`, `{{base_url}}/api/v2/auth/user/` |
| Path tricks | `/api/v2/admin/scim/../scim_tokens/administration`, `/api/v2/admin/scim/administration/%2e%2e/%2e%2e/scim_tokens/administration` |
| SCIM admin APIs | `scim_tokens`, `scim_groups`, `scim_settings`, `scim_users` (all `/api/v2/admin/<name>/administration`) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Call each *Other API* with the SCIM token. | HTTP 403 `SCIM_TOKEN_SCOPE`. |
| 2 | Call each *Path trick* with the SCIM token (follow redirects). | Never a 2xx from a non-SCIM API: 403, 404 or a redirect that ends in 403. |
| 3 | Call `<Tenant URL>/Users` with a made-up token `scim1.notreal`. | HTTP 401 `SCIM_TOKEN_INVALID`. |
| 4 | Call `<Tenant URL>/Users` with the platform admin's own API token. | HTTP 401 with a SCIM error body ("A SCIM token is required"). |
| 5 | As U2, call each SCIM admin API, and open Admin Portal → SCIM Provisioning. | HTTP 403 for every API; the page is not available to U2. |

## Expected Final State

Nothing outside the SCIM API accepts the SCIM token; only platform admins manage SCIM.

## Pass/Fail Criteria

**Pass:**
- All calls are refused as described.

**Fail:**
- The SCIM token is accepted by another API, or a non-admin can read or change SCIM settings or tokens.
