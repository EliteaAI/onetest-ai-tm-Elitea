---
id: ELITEA-5719
title: "Verify requests to change the Auto-discovery switch are validated and each change is logged"
priority: critical
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, r-2.1.0]
requirements: [EliteaAI/elitea_issues#8019]
---
# ELITEA-5719: Verify requests to change the Auto-discovery switch are validated and each change is logged

**Module:** Discoverability · **Priority:** Critical · **Type:** Functional

**Objective:** Verify that bad requests to the Auto-discovery switch routes are rejected without changing the stored value, and that every valid change is written to the audit log with the user and the old and new state.

**Coverage:**
- Reading the switch of an agent version and a toolkit
- Wrong value type and missing value are rejected
- Unknown toolkit and a version of a different agent are rejected
- Each valid change is logged with user, entity, and old and new state

## Preconditions

- User has the Editor role in `Project-A`, with API access to `{{base_url}}` and a token
- Someone who can read the platform logs or audit log
- `Project-A` contains the agent `haiku-writer` and the artifact toolkit `qa-notes`, both with Auto-discovery ON

## Test Data

| Item | Value |
|-------|-------|
| Version switch route | `/api/v2/elitea_core/version_discovery_switch/prompt_lib/{project_id}/{application_id}/{version_id}` |
| Toolkit switch route | `/api/v2/elitea_core/toolkit_discovery_switch/prompt_lib/{project_id}/{tool_id}` |
| Body to switch OFF | `{"off": true}` |
| Body to switch ON | `{"off": false}` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send `GET` to the version switch route for the default version of `haiku-writer` | 200 with `{"discovery_off": false, "frozen": false}` |
| 2 | Send `PUT` to the same route with body `{"off": "yes"}` | 400 `bool_type`. The switch is unchanged |
| 3 | Send `PUT` to the same route with body `{}` | 400 `missing` for `off`. The switch is unchanged |
| 4 | Send `PUT` with `{"off": true}`, using the version ID of a different agent | 404 "No version … of application …" |
| 5 | Send `PUT` to the toolkit switch route with `{"off": true}` and an unknown toolkit ID | 404 "No toolkit with id …" |
| 6 | Turn `haiku-writer` OFF and then ON, and `qa-notes` OFF and then ON, using the editor or the API | Each request returns 200 with the new state. The audit log has 4 entries, each with the user ID, entity type and ID, and the old and new state |
| 7 | Read both switches again | Both return `discovery_off: false`, the starting state |

## Expected Final State

Both entities have Auto-discovery ON. Bad requests changed nothing, and each valid change appears in the audit log.

## Pass/Fail Criteria

**Pass:**
- Steps 2 to 5 return the expected errors and leave the stored value unchanged
- Every valid change in step 6 is logged

**Fail:**
- A bad request changes the stored value
- A change is missing from the audit log, or the log entry lacks the user or the old or new state
