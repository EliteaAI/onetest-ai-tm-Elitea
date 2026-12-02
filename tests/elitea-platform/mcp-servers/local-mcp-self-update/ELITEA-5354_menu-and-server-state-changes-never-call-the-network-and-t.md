---
id: ELITEA-5354
title: "Verify the tray menu and server state changes never call the package index and the tray stays responsive offline"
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
- `config.json` with two stdio servers that start without a token and a fake platform token `FAKE-TOKEN-ABCDEF123456`
- A way to block the package index so requests hang, not only fail fast (setup detail to confirm: firewall rule that drops packets to pypi.org, a hosts-file entry pointing pypi.org to an unroutable address, or a proxy that drops packets). A way to turn the whole network off (adapter disabled)
- Resource Monitor (Network tab) or Wireshark to see outgoing requests, a stopwatch, and the tray log
- Related cases: ELITEA-5298 (update badge) and ELITEA-5348 (tray stays responsive with the Settings window open). Neither checks network calls from the menu

## Test Data

| Item | Value |
|---|---|
| Index host | pypi.org (or the index used in the setup) |
| Servers | the two stdio servers from `config.json` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Block the package index so requests hang. Start the tray and wait until it is connected | The tray icon appears and shows the connected state without a long wait |
| 2 | Open the tray menu 5 times and time how long it takes to open | The menu opens at once each time; no pause of about 15 seconds |
| 3 | Click **Stop**, then **Start**, then **Restart** in the tray menu and time each | Each action finishes in normal time and the tray state follows |
| 4 | Watch outgoing requests in Resource Monitor or Wireshark while doing steps 2 and 3 | No request to the package index comes from opening the menu or from the server state changes |
| 5 | Note the requests seen at tray start and, after waiting for the interval (`update_check_interval_hours`), at the next background check | The only requests to the package index come from the background check (startup and the interval) |
| 6 | Turn the whole network off. Quit the tray and start it again | The tray icon appears and the menu opens at once |
| 7 | With the network off, open the menu and click **Stop** and **Start** | The menu works and the servers stop and start locally |
| 8 | Check the tray log | No repeated network error for each menu open; record any message from the background check |

## Expected Final State

The tray menu and server state changes never wait for the network. Only the background check talks to the package index.

## Pass/Fail Criteria

**Pass:**
- The menu opens and actions finish in normal time with a hanging index and with no network
- No package index request from the menu or from state changes
- The tray icon appears with the network off

**Fail:**
- The menu or an action freezes while the index is blocked
- A request to the package index is seen on menu open or on Start, Stop or Restart
- The tray does not start with the network off
