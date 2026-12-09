---
id: ELITEA-5456
title: "SCIM Provisioning — A SCIM project with no members shows an empty users list and Add project admin adds the user"
priority: low
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5456: SCIM Provisioning — A SCIM project with no members shows an empty users list and Add project admin adds the user

**Module:** admin-portal/scim-provisioning · **Priority:** Low · **Type:** Functional

**Objective:** Verify projects whose members have all left the group.

**Coverage:**
- Empty project users list
- Add project admin dialog on an empty project
- Notification

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A SCIM project P whose only synced member left the Entra group (P has no members).
- **Note:** Known defects EliteaAI/elitea_issues#7955 (all platform users listed) and #7956 (dialog updates a role, no notification), stage2 2026-12-09.

## Test Data

| Field | Value |
|-------|-------|
| Users API | `GET {{base_url}}/api/v2/admin/users/administration/<P id>` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Call the Users API for P (or open P's users in Admin Portal). | `total: 0`, empty list. |
| 2 | Admin Portal → Projects → P → **Add project admin**, enter an existing platform user who is not in P, submit. | Message "User added with "admin" role successfully". |
| 3 | Check P's members and the added user's notifications. | The user is admin of P and received an "added to project" notification. |

## Expected Final State

P has one admin.

## Teardown

- Remove the added admin.

## Pass/Fail Criteria

**Pass:**
- Empty list, user added through the add flow with a notification.

**Fail:**
- All platform users are listed, or the dialog says "Role updated" and no notification is sent.
