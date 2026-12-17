---
id: ELITEA-5547
title: "Attach contexts to a config: overall and a group (sheet)"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:context-management, issue:7358]
requirements: [7358]
---
# ELITEA-5547: Attach contexts to a config: overall and a group (sheet)

**Module:** Questionnaire (Contexts) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7358 · **AC:** AC2

**Objective:** Verify a config can hold overall contexts and contexts for one group, saved as a new config version.

**Coverage:**
- Overall: every question
- Group: only the questions of that sheet (the group extraction returns)
- New config version pins the context version
- At most 20 contexts per level

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-contexts/README.md`

## Test Data

| Field | Value |
|-------|-------|
| Contexts | QA-Ctx-Overall, QA-Ctx-Group |
| Group | Security (sheet name of `TD-30_context_levels.xlsx`) |

See `test-data/questionnaire-contexts/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Config → Contexts: add QA-Ctx-Overall as overall; add group **Security** with QA-Ctx-Group; Save. | New config version; both listed. |
| 2 | Open the version. | Overall and group contexts shown with their version. |

## Expected Final State

The config sends the contexts with its runs.

## Pass/Fail Criteria

**Pass:**
- Both saved in a new version

**Fail:**
- Group context applied to every sheet
