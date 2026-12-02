---
id: ELITEA-5299
title: "Verify mcp_connect returns not_in_project for a project the user cannot access"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local, eng:backend, nfr:usability]
requirements: [EliteaAI/elitea_issues#7071]
---

## Preconditions

- Platform build containing #7071 is deployed and reachable at `{{base_url}}`
- User A is a member of project P1; user B is not a member of P1
- A socket.io test client that can send `mcp_connect` with an ack callback, and access to the elitea_core logs
- Logged in as user B (not in P1)
- Project 999999 does not exist

## Test Data

| Case | project_id | User |
|---|---|---|
| No access | P1 | B |
| Non-existent | 999999 | B |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As user B, send `mcp_connect` with `project_id` = P1 and server `jira`, and capture the ack | Ack is `ok: false`, `error: "not_in_project"`, with a `message` and `project_id` = P1 |
| 2 | Repeat with `project_id` = 999999 | Same `not_in_project` ack with `project_id` = 999999 |
| 3 | As user A, open MCPs in P1 | No server from user B is listed |
| 4 | Check the elitea_core log | A warning is logged and there is no exception |

## Expected Final State

Nothing is registered and the caller received an explicit error ack.

## Pass/Fail Criteria

**Pass:**
- Ack matches the contract for both cases
- Registry is unchanged

**Fail:**
- No ack is returned
- `ok: true` or a server is registered
- An exception is raised

## Notes

Open developer question: is the `message` identical for an existing project without access and a non-existent project (no project enumeration)? Record the observed wording.
