---
id: ELITEA-5450
title: "SCIM Provisioning — Nested groups: select the Entra app and read nesting"
priority: medium
type: functional
module: admin-portal/scim-provisioning
status: draft
execution_type: manual
tags: [eng:backend, eng:frontend, feat:admin-platform, feat:project-setup, feat:roles-permissions, feature:5202, int:oauth, nfr:security, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#5202"]
---

# ELITEA-5450: SCIM Provisioning — Nested groups: select the Entra app and read nesting

**Module:** admin-portal/scim-provisioning · **Priority:** Medium · **Type:** Functional

**Objective:** Verify the Nested groups settings: app selection, Read nesting now, errors and the background refresh.

**Coverage:**
- App dropdown
- Read nesting now
- App without permission
- Disabled app
- Off
- Background refresh

## Preconditions

- SCIM provisioning is enabled on the environment (`scim.enabled: true`, `scim.public_url` set).
- Logged in to `{{base_url}}` as a **platform admin** (Admin Portal → Security → SCIM Provisioning is visible).
- OAuth apps in Admin Portal: **GOOD** (Entra app with the `GroupMember.Read.All` application permission, admin consent), **NOPERM** (enabled Entra app without that permission), **DISABLED** (an Entra app with enabled = false).
- **Note:** Known defect EliteaAI/elitea_issues#7954 (2026-12-09, stage2): steps 5 and 6 fail (traceback from the background pull; the old error stays after Off; disabled apps are listed).

## Test Data

| Field | Value |
|-------|-------|
| Settings API | `GET/PUT {{base_url}}/api/v2/admin/scim_settings/administration`, `POST .../check` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open SCIM Provisioning → **Nested groups** and open the **Entra app** dropdown. | "Off (no nesting)" and the Microsoft Entra OAuth apps are listed. |
| 2 | Select DISABLED and click **Read nesting now**. | A short error such as "OAuth app not found or disabled". |
| 3 | Select NOPERM and click Read nesting now. | A readable error about missing Graph permissions (403). |
| 4 | Select GOOD and click Read nesting now. | "Group nesting was read"; the status shows a last success time and no error. |
| 5 | Click **Sync now** on any group, wait about 30 s and reload the card. | Still no error; last success time is updated. |
| 6 | Select **Off (no nesting)**. | The error/status area is cleared. |

## Expected Final State

GOOD is selected and nesting reads without errors.

## Pass/Fail Criteria

**Pass:**
- Each choice gives the described result; errors are short messages.

**Fail:**
- A raw traceback is shown, or the background refresh fails while Read nesting now works.
