---
id: ELITEA-5454
title: "SCIM Provisioning — SCIM activity is visible in the lifecycle audit and the Groups and Users audit lists"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5454: SCIM Provisioning — SCIM activity is visible in the lifecycle audit and the Groups and Users audit lists

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify the audit trail and status views for SCIM sync.

**Coverage:**
- Lifecycle audit events
- Actor and source
- Groups overview columns
- Users audit columns

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A SCIM project P where members were added and removed by SCIM and by an admin.

## Test Data

| Field | Value |
|-------|-------|
| Audit API | `GET {{base_url}}/api/v2/admin/lifecycle_audit/administration?project_id=<P id>&all_time=true` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the lifecycle audit for P (Admin Portal audit page or the Audit API). | Events `project.created` or linked, `project.member_added`, `project.member_removed` for SCIM changes have actor **SCIM provisioning**, source `provisioning`, with timestamps and the user. |
| 2 | Find an event made by the admin in the same project. | Shown with the admin as actor and source `api`. |
| 3 | Open SCIM Provisioning → Groups. | Columns: group, project (name and id), status, members (direct / effective), nesting, last activity; actions Sync and Unlink. |
| 4 | Open SCIM Provisioning → Users audit. | Columns: user, email, ELITEA account (or Not linked), status (Active / Inactive / Deleted), groups, last change. |

## Expected Final State

Admins can trace who changed project access and why.

## Pass/Fail Criteria

**Pass:**
- SCIM and manual changes are audited with the correct actor and source.

**Fail:**
- SCIM changes are missing in the audit, or the actor is wrong.
