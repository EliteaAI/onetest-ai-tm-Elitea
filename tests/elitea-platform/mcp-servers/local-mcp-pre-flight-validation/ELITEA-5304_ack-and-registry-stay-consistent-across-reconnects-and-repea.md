---
id: ELITEA-5304
title: "Verify ack and registry stay consistent across reconnects and repeated connects"
priority: high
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
- Users A1 and A2 are members of P1

## Test Data

| Field | Value |
|---|---|
| Servers | jira, github |
| Users | A1, A2 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Connect with `jira` and `github`, disconnect, reconnect and send `mcp_connect` again | No duplicates and no wrongly declined servers |
| 2 | Send the same `mcp_connect` twice quickly on one socket | The second ack reports `name_already_registered`; no duplicate is created |
| 3 | A1 and A2 both send the same server name | The second is declined |
| 4 | Compare the MCPs page status with the client status | They match |

## Expected Final State

Exactly one registration exists per server name.

## Pass/Fail Criteria

**Pass:**
- Acks are accurate
- The registry has no duplicates

**Fail:**
- A duplicate entry
- A stale or wrong ack

## Notes

Re-validate ELITEA-0728.
