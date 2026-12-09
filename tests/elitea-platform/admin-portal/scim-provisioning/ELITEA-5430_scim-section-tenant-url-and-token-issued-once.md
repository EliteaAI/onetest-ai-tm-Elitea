---
id: ELITEA-5430
title: "SCIM Provisioning — Tenant URL is shown and a token is issued once"
priority: high
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5430: SCIM Provisioning — Tenant URL is shown and a token is issued once

**Module:** admin-portal/scim-provisioning · **Priority:** High · **Type:** Functional

**Objective:** Verify that a platform admin can open the SCIM Provisioning section, read the Tenant URL and issue a SCIM token that is shown only once.

**Coverage:**
- Admin Portal SCIM section
- Tenant URL
- Token issue, one-time display, last 4 characters
- Token name validation

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).

## Test Data

| Field | Value |
|-------|-------|
| Token name | `qa-scim-token` |
| Tenant URL format | `{{base_url}}/api/v2/admin/scim/administration` |
| API | `GET/POST {{base_url}}/api/v2/admin/scim_tokens/administration` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Admin Portal → Security → **SCIM Provisioning**. | The section opens with an intro text, the **Tenant URL** field and the **Tokens**, **Groups**, **Nested groups** and **Users audit** sections. |
| 2 | Read the Tenant URL. | It equals `{{base_url}}/api/v2/admin/scim/administration` (absolute URL, not a relative path). |
| 3 | In Tokens, leave the name empty (or spaces only) and click **Issue token**. | The button is disabled, or an error says the name is required. No token is created. |
| 4 | Enter `qa-scim-token` and click **Issue token**. | The full token (starts with `scim1.`) is shown once with a copy action and a warning that it will not be shown again. |
| 5 | Copy the token and close or refresh the dialog/page. | The token row shows the name, `…` + last 4 characters, **Active**, Last used empty. The full token is not shown anywhere. |
| 6 | Use the token in Entra → Provisioning → **Test Connection** (or `GET <Tenant URL>/ServiceProviderConfig` with `Authorization: Bearer <token>`). | The connection succeeds (HTTP 200). |
| 7 | Refresh the Tokens list. | **Last used** of the token is set to the current time. |

## Expected Final State

One active SCIM token exists; only its last 4 characters are visible in ELITEA.

## Teardown

- Keep the token for other cases, or revoke it.

## Pass/Fail Criteria

**Pass:**
- The Tenant URL is correct, the token is shown only once and works, Last used is updated.

**Fail:**
- The full token can be seen again, an empty name is accepted, or the token is refused.
