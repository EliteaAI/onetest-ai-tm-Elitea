---
id: ELITEA-5544
title: "Create, edit and copy a context; each text change is a new version"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:context-management, issue:7358]
requirements: [7358]
---
# ELITEA-5544: Create, edit and copy a context; each text change is a new version

**Module:** Questionnaire (Contexts) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7358 · **AC:** AC1

**Objective:** Verify the context list and editor: create, edit (version +1), copy ("Copy of …", version 1).

**Coverage:**
- Fields: name, description, text, tags
- Owner, version and last change in the list
- Edit makes version 2
- Copy keeps the text, starts at version 1

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-contexts/README.md`

## Test Data

| Field | Value |
|-------|-------|
| Name | QA-Ctx-<code> |
| Text | Our company name is ZEPHYR. |

See `test-data/questionnaire-contexts/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Contexts → **Add context**; enter name, tags and text; Save. | Listed with version 1, tags, owner and the time. |
| 2 | **Edit** → change the text → Save. | Version 2. |
| 3 | **Copy**. | "Copy of QA-Ctx-<code>", version 1, same text. |

## Expected Final State

Contexts can be reused and changed.

## Pass/Fail Criteria

**Pass:**
- Create, edit, copy as listed

**Fail:**
- Edit without a new version
- Copy changes the original
