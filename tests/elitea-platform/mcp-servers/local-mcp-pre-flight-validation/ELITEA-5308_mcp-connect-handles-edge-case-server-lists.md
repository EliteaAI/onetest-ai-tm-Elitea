---
id: ELITEA-5308
title: "Verify mcp_connect handles edge-case server lists"
priority: medium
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

## Test Data

| Case | Input |
|---|---|
| Empty | `[]` |
| Large | 50 servers: valid, duplicate and invalid names mixed |
| Unusual | Unicode names and one very long name |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send the empty list | A correct ack; the client does not show a misleading Connected |
| 2 | Send the 50-server list | `registered` and `declined` together total 50 |
| 3 | Send the Unicode and long names | Each is registered or declined with a reason |

## Expected Final State

Every input gets an accurate ack and the handler stays stable.

## Pass/Fail Criteria

**Pass:**
- Counts add up
- No exception

**Fail:**
- A server is missing from both lists
- The handler errors
