---
id: ELITEA-5358
title: "Verify servers that were running before the update run again after it and stopped servers stay stopped"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7069]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#6 (#7069) is installed on Windows 11 with Python 3.11 or newer; the tray is connected to a DEV platform
- Older installed version and newer published version: install the older release, for example `pipx install elitea-mcp==<older version>`, while a newer release is available on the package index (or in a local wheel folder); confirm with `elitea-mcp --version`
- `config.json` with two stdio servers, server-a and server-b, that start without a token
- A chat or agent on the DEV platform that can call the tools of the local servers
- A way to make the update fail (setup detail to confirm): block the package index after the update is offered (firewall rule, hosts-file entry or proxy)
- Open question to the developer: the issue says servers start again after the update; record what happens after a failed update
- Related cases: ELITEA-5139 (warnings-only config, servers restart) and ELITEA-5129 step 5. They do not cover servers stopped before the update or a failed update

## Test Data

| Server | State before update |
|---|---|
| server-a | running |
| server-b | stopped by the user |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the tray. Make sure server-a and server-b are connected (green dot, tools on the platform) | Both servers are running and their tools are on the platform |
| 2 | Stop server-b only from the tray servers menu | server-b is stopped; server-a is still running |
| 3 | Click **Update to x and Restart** | The tray exits and returns on the new version |
| 4 | Wait until the tray is connected. Open the servers menu | server-a is running without any click |
| 5 | In the platform chat call a server-a tool | server-a tools are registered again and the call works |
| 6 | Check server-b in the servers menu and on the platform | server-b stays stopped and its tools are not on the platform |
| 7 | Start both servers, reinstall the older version and block the package index. Click **Update to x and Restart** | The update fails and the tray returns on the old version |
| 8 | Open the servers menu and call a server tool from chat | Record the actual result: whether the servers that were running are running again after the failed update |
| 9 | Check the tray log | The log shows which servers were started after the restart; no secret |

## Expected Final State

Servers running before a successful update run again after it, and stopped servers stay stopped. The state after a failed update is recorded.

## Pass/Fail Criteria

**Pass:**
- server-a runs again after the update and its tools are on the platform
- server-b stays stopped
- The result after the failed update is recorded

**Fail:**
- A server that was running does not start again after a successful update
- A stopped server is started by the update
- Tools are missing on the platform after the restart
