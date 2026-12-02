---
id: ELITEA-5307
title: "Verify error acks are readable and do not leak sensitive data"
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
- Logged in as user B
- Access to the elitea_core logs

## Test Data

| Field | Value |
|---|---|
| Secret-like value | `sk-TEST-SECRET-123` placed in a payload field |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Trigger `not_in_project` and `validation_error` with the secret-like value in a payload field | The message names the project and the failing field |
| 2 | Inspect the ack and the elitea_core logs | No token, stack trace or internal path |
| 3 | Check the client tray | The message appears once |

## Expected Final State

Error acks are safe to show to users.

## Pass/Fail Criteria

**Pass:**
- Readable messages and no leaked data

**Fail:**
- The secret, a stack trace or a path appears in the ack or the logs

## Notes

Re-validate ELITEA-4877.
