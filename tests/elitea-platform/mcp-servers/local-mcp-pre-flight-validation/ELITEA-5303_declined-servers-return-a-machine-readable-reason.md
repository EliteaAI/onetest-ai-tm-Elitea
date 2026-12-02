---
id: ELITEA-5303
title: "Verify declined servers return a machine-readable reason"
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
- A client for P1 is connected with `github` registered
- Logged in as user A

## Test Data

| Server | Expected result |
|---|---|
| github (already registered) | declined: name_already_registered |
| jira (new) | registered |
| empty or unsupported name | declined: invalid_name |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | From a second connection as user A, send `jira` and `github` | `ok: true`, `registered: ["jira"]`, `declined: [{name: "github", reason: "name_already_registered"}]` |
| 2 | Send a server with an invalid name | Declined with `invalid_name` |
| 3 | Send a call where every server is declined | Record `ok`; `registered` is empty |
| 4 | Compare with the client tray text | The cause in the tray matches the reason |

## Expected Final State

Valid servers are registered and every decline carries a reason code.

## Pass/Fail Criteria

**Pass:**
- Reasons match the cause
- Other servers still register

**Fail:**
- A decline has no reason
- A valid server is dropped because another was declined

## Notes

Open developer questions: which other decline reasons exist, and what is `ok` when every server is declined. Record the observed behavior. Re-validate ELITEA-4873.
