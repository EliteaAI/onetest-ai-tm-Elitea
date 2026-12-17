---
id: ELITEA-5546
title: "Delete a context: admin only; a used one shows a warning with the configs"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:context-management, issue:7358]
requirements: [7358]
---
# ELITEA-5546: Delete a context: admin only; a used one shows a warning with the configs

**Module:** Questionnaire (Contexts) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7358 · **AC:** AC5

**Objective:** Verify the delete rules and what happens to configs and past runs.

**Coverage:**
- Only admins see and use Delete
- Unused context deleted at once
- Used context: warning names the configs; confirm deletes
- Past runs and saved config versions keep the text
- A run on the latest config version cannot start until it is fixed

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-contexts/README.md`
- Logged in as a project admin
- A config whose latest version uses the context, and a finished run of it

## Test Data

| Field | Value |
|-------|-------|
| Context | QA-Ctx-<code> |

See `test-data/questionnaire-contexts/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As an editor, look for Delete. | No Delete button; API DELETE → 403. |
| 2 | As an admin, delete a context no config uses. | Gone from the list. |
| 3 | Delete the context the config uses. | Warning "a config uses this context" with the config names; nothing deleted yet. |
| 4 | Confirm the delete. | Deleted. The finished run still shows the text it used. |
| 5 | Start a run from the config. | Refused until the config is fixed (context deleted). |

## Expected Final State

No config loses a context without a warning.

## Pass/Fail Criteria

**Pass:**
- Warning, confirm, past runs kept

**Fail:**
- Deleted with no warning
- Past run loses the text
