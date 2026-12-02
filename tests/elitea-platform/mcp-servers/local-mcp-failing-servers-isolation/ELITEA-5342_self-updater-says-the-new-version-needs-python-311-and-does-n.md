---
id: ELITEA-5342
title: "Verify the self-updater says the new version needs Python 3.11 and does not offer it on Python 3.10"
priority: medium
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- Windows with an older client installed by pipx on Python 3.10, and a newer client release on the package index that needs Python 3.11 or newer (the version of PR EliteaAI/elitea-mcp-client#9)
- A second pipx environment on Python 3.11 or newer for the comparison step
- Update checks are enabled in the client settings and the package index is reachable
- Related case: ELITEA-5298 (the update badge; it only mentions the supported Python version in a precondition)

## Test Data

| Environment | Expected |
|---|---|
| Python 3.10 | update is not offered; a message says the new version needs Python 3.11 |
| Python 3.11 or newer | update is offered |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | On Python 3.10 click **Check for Updates** in the tray | A message says the new version needs Python 3.11 (record the exact wording) |
| 2 | Look at the tray icon and menu | No orange update badge and no one-click update item |
| 3 | Look at the tooltip | No `Update x.y.z available` line |
| 4 | Open the log from the tray **Logs** menu | The check and the reason are logged; no secret |
| 5 | On Python 3.11 or newer click **Check for Updates** | The update is offered with the orange badge |
| 6 | On Python 3.10 start the client with a valid config | The current version keeps working; the failed Python check does not stop it |

## Expected Final State

Users on Python 3.10 are told why they get no update and the current client keeps running.

## Pass/Fail Criteria

**Pass:**
- The 3.10 message names Python 3.11
- No update is offered on 3.10
- The update is offered on 3.11 or newer

**Fail:**
- The update is offered on 3.10
- No message is shown
- The client stops working
