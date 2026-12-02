---
id: ELITEA-5302
title: "Verify invalid mcp_connect payloads return validation_error with field details"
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
- Logged in as user A
- A socket is open

## Test Data

| Variant | Payload change |
|---|---|
| Non-integer project | `project_id: "abc"` |
| Missing project | `project_id` omitted |
| Missing servers | servers field omitted |
| Wrong type | servers = `"jira"` (string) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send each variant and capture the ack | `ok: false`, `error: "validation_error"`, the failing field is named |
| 2 | Check the elitea_core log after each | No unhandled exception or traceback |
| 3 | Send a valid `mcp_connect` on the same socket | `ok: true`; the handler still works |

## Expected Final State

The handler is intact and invalid payloads registered nothing.

## Pass/Fail Criteria

**Pass:**
- All four variants return `validation_error` with field details

**Fail:**
- An exception is raised
- No ack is returned
- The failing field is not identified
