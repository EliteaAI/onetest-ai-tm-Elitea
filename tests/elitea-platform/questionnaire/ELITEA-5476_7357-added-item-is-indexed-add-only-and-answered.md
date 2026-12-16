---
id: ELITEA-5476
title: "New page or issue in a source: '1 added', add-only index, answer uses it"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7357, issue:7693]
requirements: [7357, 7693]
---
# ELITEA-5476: New page or issue in a source: "1 added", add-only index, answer uses it

**Module:** Questionnaire (Sync) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7357 · **Task:** #7693 AC2

**Objective:** Verify that a new item in a source is found at run start, added without a clean rebuild, and used in answers.

**Coverage:**
- Jira (Server or Cloud) new issue
- Confluence (Server or Cloud) new page
- add_only decision
- Answer cites the new item

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`); the app runs inside ELITEA, so sign-in dialogs can open
- The questionnaire worker is the version with the sync stage (a new run shows the line "stage syncing started" in its events)
- Sources synced once
- Edit rights in the test Jira project and the test Confluence space

## Test Data

| Field | Value |
|-------|-------|
| New Jira issue | description: "QA contractors receive the <UNIQUE-CODE> badge on day one." |
| New Confluence page | body: "QA laptops lock after hours with the code <UNIQUE-CODE>." |
| Questions | `1q_jira.xlsx`, `1q_confluence.xlsx` |

See `test-data/questionnaire-sync/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create the Jira issue with a new unique code (e.g. ORCHID-BADGE-64). | Issue saved. |
| 2 | Start a run with the Jira config and `1q_jira.xlsx`. | Summary line **"<source>: 1 added"**; sync history decision **add_only**, added = 1. |
| 3 | Confirm the questions; wait for the end. | Answer quotes the new code and cites the new issue (link opens it). |
| 4 | Repeat steps 1–3 with a new Confluence page and the Confluence config. | Line "1 added"; the answer quotes the page code and cites the page. |

## Expected Final State

New items are in the index and are cited.

## Pass/Fail Criteria

**Pass:**
- "1 added" line
- add_only decision
- Answer cites the new item

**Fail:**
- New item not found
- Old index used with no warning
- Answer misses the new code
