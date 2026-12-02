---
id: ELITEA-5301
title: "Verify older emit-based client keeps working unchanged"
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
- Older `elitea-mcp` build that sends `mcp_connect` with `emit`
- Valid config for P1

## Test Data

| Field | Value |
|---|---|
| Client | older build (emit) |
| Users | A (in P1), B (not in P1) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the older client as user A | Servers appear in P1 > MCPs |
| 2 | Run an agent that calls a local tool | The tool runs and returns a result |
| 3 | Check the elitea_core log | No exception caused by a missing ack callback |
| 4 | Start the older client as user B | The platform does not crash and the client behaves as before |
| 5 | Run ELITEA-4865, 4867 and 4873 with the new client | All three still pass |

## Expected Final State

Old and new clients both work against the same platform build.

## Pass/Fail Criteria

**Pass:**
- No regression for the older client
- No ack-related server errors

**Fail:**
- The older client fails to register
- The log shows an ack-related error
