---
id: ELITEA-5357
title: "Verify a failed update keeps the previous version running and shows the reason and the log path"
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
- `config.json` with a fake platform token `FAKE-TOKEN-ABCDEF123456`
- Ways to make the update fail (setup details to confirm): block the package index after the tray has offered the update (firewall rule, hosts-file entry or proxy); a source/git install (`pip install -e .` or `pip install git+<repo url>`); an installer that exits 0 without upgrading (for example the version pinned with a pip constraint); a read-only site-packages folder
- The tray log and `elitea-mcp-update.log`
- Open questions to the developer: the exact text (`Update Failed` or `Update failed`) and whether the servers start again after a failed update (see ELITEA-5358)
- Related cases: none cover a failed update. ELITEA-5298 step 8 covers only a successful update

## Test Data

| Item | Value |
|---|---|
| Secret in config | token `FAKE-TOKEN-ABCDEF123456` |
| Expected message | `Update failed: <reason>. See log: <path>` (record the exact wording) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Install the older version with pipx. Click **Check for Updates** so the update is offered | **Update to x and Restart** is shown |
| 2 | Block the package index. Click **Update to x and Restart** | The tray exits and comes back |
| 3 | Open **About** and run `elitea-mcp --version` | The tray runs on the old version |
| 4 | Read the message shown | It says the update failed, gives a reason and the log path. Record the exact wording and the capital letter in "failed" |
| 5 | Open the path from the message | `elitea-mcp-update.log` exists and has the installer output |
| 6 | Search the message and the log for `FAKE-TOKEN-ABCDEF123456` | The token is in neither |
| 7 | Unblock the index. Make the installer exit 0 without upgrading (pinned version). Click **Update to x and Restart** | The update is reported as failed because the version did not change |
| 8 | Install the client from source or git. Open the tray menu or click **Check for Updates** | No automatic update. The exact command to run is shown and copied to the clipboard |
| 9 | Paste the clipboard into a text editor | The command is the one shown in the message |
| 10 | If possible, make the installer unavailable or site-packages read-only and click the update item | No automatic update; the command is shown and copied. Record if the setup is not possible |
| 11 | Reinstall the older version with pipx, keep the index reachable and click **Update to x and Restart** | The update works and the tray returns on the new version |

## Expected Final State

After a failed update the old version runs, the user knows why and where the log is, and no secret is exposed.

## Pass/Fail Criteria

**Pass:**
- The old version runs after each failure
- The message gives the reason and a log path that opens
- An installer that exits 0 without upgrading is reported as failed
- No secret in the message or the log
- Source/git installs get the command in the message and on the clipboard

**Fail:**
- The tray does not come back after a failed update
- A failed update is reported as success
- The log path is missing or does not open
- A secret appears in the message or the log
