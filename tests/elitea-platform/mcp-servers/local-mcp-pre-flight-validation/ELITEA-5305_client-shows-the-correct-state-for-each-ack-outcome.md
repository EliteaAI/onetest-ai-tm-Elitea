---
id: ELITEA-5305
title: "Verify client shows the correct state for each ack outcome"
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
- New `elitea-mcp` client build containing #7070
- Access to the tray, console and log

## Test Data

| Setup | Expected source |
|---|---|
| User not in project | not_in_project |
| Non-existent project | not_in_project |
| Server name already registered | declined entry |
| Mixed registered and declined | partial success |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the client with each setup | Tray, console and log show the cause |
| 2 | Check the tray for the first two setups | Connected is never shown |
| 3 | Fix the configuration and restart | The client recovers |

## Expected Final State

The client state reflects the platform ack.

## Pass/Fail Criteria

**Pass:**
- The correct state is shown for every setup

**Fail:**
- Connected is shown for an error
- The cause is missing

## Notes

Re-validate ELITEA-4876.
