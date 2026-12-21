---
id: ELITEA-5660
title: "No secret or token appears in settings, configs, runs or answers"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:settings, issue:7370]
requirements: [7370]
---
# ELITEA-5660: No secret or token appears in settings, configs, runs or answers

**Module:** Questionnaire (Settings) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7370 · **AC:** AC4

**Objective:** Verify that credentials stay out of the app data.

**Coverage:**
- Settings, configs, runs, sources, answers and the credential list hold no token, password or key value
- The credential list shows only title, label, id and sharing
- The run Excel holds no secret

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Sources that use credentials (document library, Jira or Confluence)

## Test Data

| Field | Value |
|-------|-------|
| Search | patterns of tokens and keys, field names like token, password, secret, key |

Use a throwaway config; restore every changed setting with Reset to default.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Settings, a config, a finished run, its sources and answers in the browser tools and look at the responses. | No token-like value; no secret-named field with a value. |
| 2 | Open the credential list used by the sources. | Only title, label, id and sharing. |
| 3 | Search the run Excel for the same patterns. | Nothing found. |

## Expected Final State

Secrets stay in the platform credentials.

## Pass/Fail Criteria

**Pass:**
- No secret value anywhere

**Fail:**
- Any token, password or key value shown
