---
id: ELITEA-5306
title: "Verify access check follows project membership changes"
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
- User A is a member of P1
- An admin can change project membership
- User C is a member of another project only

## Test Data

| Step | Membership | Expected |
|---|---|---|
| 1 | A removed from P1 | not_in_project |
| 2 | A added back | ok: true |
| 3 | C (other project only) | not_in_project |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Remove user A from P1 and send `mcp_connect` | `not_in_project` |
| 2 | Add user A back and send again | `ok: true` |
| 3 | As user C, send for P1 | `not_in_project` |
| 4 | Check `project_id` in each error ack | It equals the requested value |

## Expected Final State

The platform decides from current membership.

## Pass/Fail Criteria

**Pass:**
- The result follows each membership change

**Fail:**
- A stale result after a membership change
