---
id: ELITEA-5439
title: "SCIM Provisioning — Synced members cannot be removed in ELITEA, but their roles can be changed"
priority: high
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5439: SCIM Provisioning — Synced members cannot be removed in ELITEA, but their roles can be changed

**Module:** admin-portal/scim-provisioning · **Priority:** High · **Type:** Functional

**Objective:** Verify the protection of members that SCIM added.

**Coverage:**
- Remove synced member (UI and API)
- Clear roles
- Change role
- Platform admin also refused
- Error message

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A SCIM project **P** with a synced member **S** and a manual project admin **PA**.

## Test Data

| Field | Value |
|-------|-------|
| Remove API | `DELETE {{base_url}}/api/v2/admin/users/default/<P id>?id[]=<S id>` |
| Role API | `PUT {{base_url}}/api/v2/admin/users/default/<P id>` with `{"id": <S id>, "roles": [...]}` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As PA, open P → Settings → Users and look at S. | S is marked as synced from the identity provider; the remove action is hidden or disabled with an explanation. |
| 2 | As PA, call the Remove API for S. | HTTP 403 "These members are synced from the identity provider: remove them from the group there." with `scim_synced: [<S id>]`. S stays. |
| 3 | As PA, call the Role API for S with `roles: []`. | HTTP 403 with the same message. S keeps the viewer role. |
| 4 | As PA, change S's role to **editor** (UI or Role API). | The change is saved; S is editor and still marked synced. |
| 5 | As a platform admin, try to remove S from P in Admin Portal (or with `/administration/` API). | Refused with the same 403. |

## Expected Final State

S is still a member of P, now as editor.

## Teardown

- Set S back to viewer if needed.

## Pass/Fail Criteria

**Pass:**
- Removal is refused everywhere; role changes work.

**Fail:**
- S can be removed or left without roles in ELITEA.
