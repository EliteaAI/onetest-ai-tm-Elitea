---
id: ELITEA-5436
title: "SCIM Provisioning — Group names are cleaned up into valid project names"
priority: low
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5436: SCIM Provisioning — Group names are cleaned up into valid project names

**Module:** admin-portal/scim-provisioning · **Priority:** Low · **Type:** Functional

**Objective:** Verify how unusual group names become project names.

**Coverage:**
- Special characters
- Unicode
- Long names
- Personal-project prefix
- Repeated spaces

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- A Microsoft Entra ID tenant where the tester can manage users and groups, with an **enterprise app** for ELITEA: provisioning mode **Automatic**, Tenant URL = the one shown in ELITEA, Secret Token = an active ELITEA SCIM token, scope **Sync only assigned users and groups**.
- Entra changes can be pushed at once with **Provisioning → Provision on demand**; otherwise they arrive with the next Entra cycle (about 40 min).

## Test Data

| Field | Value |
|-------|-------|
| Variant | Group name → expected project name |
| Special characters | `QA Team/A#1` → `QA Team-A-1` |
| Script | `QA <script>x` → `QA -script-x` |
| Spaces | `QA   many   spaces` → `QA many spaces` |
| Unicode | `QA Ünïcödé Тест 测试` → unchanged |
| Long | a 150-character name → cut to 120 characters |
| Personal prefix | `project_user_123` → `group-project_user_123` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | For each variant, create and assign a group with that name and provision on demand. | Each group is provisioned. |
| 2 | In SCIM Provisioning → Groups, compare each group with its project name. | Each project name matches the expected value; no project is named like a personal project (`project_user_…`). |
| 3 | Open one of the projects in ELITEA. | The name is displayed correctly (no broken characters). |

## Expected Final State

All projects have valid names.

## Teardown

- Unassign the test groups.

## Pass/Fail Criteria

**Pass:**
- Names are cleaned up as expected.

**Fail:**
- Provisioning fails, characters are broken, or a group takes a personal project name.
