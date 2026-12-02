---
id: ELITEA-5300
title: "Verify successful mcp_connect returns an ok ack matching the registry"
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
- Logged in as user A (member of P1)
- Servers `jira` and `github` are not registered in P1

## Test Data

| Field | Value |
|---|---|
| project_id | P1 |
| Servers | jira, github |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send `mcp_connect` for P1 with `jira` and `github` | Ack is `ok: true`, `registered` contains both names, `declined` is empty |
| 2 | Open P1 > MCPs | The same two local servers are listed |
| 3 | Start the real `elitea-mcp` client with the same config | Tray shows Connected and an agent can use the tools |

## Expected Final State

Both servers are registered and the ack matches the registry.

## Pass/Fail Criteria

**Pass:**
- `registered` equals the servers on the MCPs page

**Fail:**
- A name in the ack is missing from the page, or the reverse

## Notes

Re-validate ELITEA-4867.
