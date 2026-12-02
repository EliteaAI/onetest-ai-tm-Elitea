---
id: ELITEA-5355
title: "Verify Check for Updates shows distinct messages for up to date, update available and check failed"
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
- Older installed version and newer published version: install the older release, for example `pipx install elitea-mcp==<older version>`, while a newer release is available on the package index (or in a local wheel folder); to get the "latest" state install the newest release (`pipx install --force elitea-mcp`). Confirm with `elitea-mcp --version`
- `update_check` is not `false` in `config.json`
- A way to block the package index and a way to cause a TLS failure (setup details to confirm: firewall rule, hosts-file entry or proxy; a proxy with an untrusted certificate for TLS). A way to return an HTTP error status such as 503 (optional, proxy)
- Related cases: ELITEA-5342 (only the "needs Python 3.11" message) and ELITEA-5298 steps 1 and 7 (the check is used as a setup step). This case covers the three main messages and the failure reasons

## Test Data

| Case | Installed | Expected message (record the exact wording) |
|---|---|---|
| Latest | newest published version | `You are on the latest version (x).` |
| Older | older published version | `Version x is available. You have y.` |
| Failed | any, index blocked | `Could not check for updates: <reason>` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Install the newest published version and start the tray. Click **Check for Updates** | A message says the client is on the latest version and names it. Record the exact wording, including the final period |
| 2 | Open the tray menu | No **Update to x and Restart** item |
| 3 | Install the older version and start the tray. Click **Check for Updates** | A message says a new version is available and names both versions. Record the exact wording |
| 4 | Open the tray menu | The **Update to x and Restart** item is shown with the new version |
| 5 | Click **Check for Updates** and open the tray menu at once | The click returns at once and the tray stays responsive during the check |
| 6 | Block the package index with a hanging block. Click **Check for Updates** | A message starts with `Could not check for updates:` and gives a reason that matches a timeout. The tray stays responsive |
| 7 | Turn the network off and click **Check for Updates** | The message gives a reason that matches no network |
| 8 | Cause a TLS failure and click **Check for Updates** | The message gives a reason that matches a TLS error |
| 9 | If possible make the index return an HTTP error status and click **Check for Updates** | The message gives the HTTP status as the reason |
| 10 | Compare the messages from steps 1, 3 and 6 | The three are clearly different; a failed check is never shown as "up to date" |

## Expected Final State

The three outcomes have separate messages, a failed check gives a reason that fits the cause, and the tray stays responsive.

## Pass/Fail Criteria

**Pass:**
- Latest, available and failed each show their own message
- The failure reason matches the cause (timeout, no network, TLS, HTTP status)
- The tray stays responsive during the check

**Fail:**
- A failed check says the client is up to date
- The reason does not match the cause or is empty
- The tray freezes during the check
