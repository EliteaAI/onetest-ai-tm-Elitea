---
id: ELITEA-5680
title: "Each change of the access of a config, context or run is logged with who and when"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:confidential-access, issue:7374]
requirements: [7374]
---
# ELITEA-5680: Each change of the access of a config, context or run is logged with who and when

**Module:** Questionnaire (Confidential access) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7374 · **AC:** AC3

**Objective:** Verify the access log.

**Coverage:**
- One log row per change: turned on, members changed, turned off; the members after the change; changed by (name) and time
- A save that changes nothing writes no row
- Newest first, paged
- Only the owner or an admin reads the log; a member is refused and a non-member gets not found
- The log is available through the API (no log view on the page in this version)

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Config C after the changes of ELITEA-5677..5678

## Test Data

| Field | Value |
|-------|-------|
| Call | GET configs/<id>/access/log (also contexts and runs) |

All items are throwaway test objects; the context text is a made-up fact, so a leak is easy to spot.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As A read the access log of C. | Rows for on, members, off, newest first, each with the user name and time. |
| 2 | Save the access again without a change, then read the log. | No new row. |
| 3 | As member B and as a non-member read the log. | B is refused; the non-member gets not found. |

## Expected Final State

Every access change can be traced.

## Pass/Fail Criteria

**Pass:**
- Log rows and refusals as described

**Fail:**
- A change without a row
- A member reads the log
