---
id: ELITEA-5356
title: "Verify one-click Update and Restart works for pip, pipx and uv installs and the tray returns once on the new version"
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
- Older installed version and newer published version: install the older release for each method, one after another (do not run two installs at once): `pipx install elitea-mcp==<older version>`, a pip virtual environment with `pip install elitea-mcp==<older version>`, and `uv tool install elitea-mcp==<older version>`. A newer release must be available on the package index (or in a local wheel folder). Confirm with `elitea-mcp --version`
- `config.json` with two stdio servers and a fake platform token `FAKE-TOKEN-ABCDEF123456`
- Task Manager (Details tab) to count tray processes, the tray log and `elitea-mcp-update.log`
- Windows was not tested by the developer (open question: helper process replacing `elitea-mcp.exe`); record every difference
- macOS and Linux: run the same steps only if a machine is available (the PR tested macOS only). Record the results and do not block on them
- Related cases: ELITEA-5298 step 8 (optional, pipx only), ELITEA-5139, ELITEA-5129 step 5 and ELITEA-5111 step 4 (Update used as a side step). This case covers pip and uv, the log and the single tray after the restart

## Test Data

| Install | Command to check the version |
|---|---|
| pipx | `elitea-mcp --version` |
| pip venv | `<venv>\Scripts\elitea-mcp --version` |
| uv tool | `elitea-mcp --version` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Pipx install: start the tray on the older version. Click **Check for Updates**, then **Update to x and Restart** | The old tray exits |
| 2 | Wait until the tray returns | Exactly one new tray process and one icon. The new tray shows `Updated to x.` (record the exact wording) |
| 3 | Open **About** in the tray and run `elitea-mcp --version` | Both show the new version |
| 4 | Check for open terminal windows and look in Task Manager for a second tray process | No terminal window stays open and no second tray process remains |
| 5 | Open `elitea-mcp-update.log` | The upgrade output is in the log; the fake token does not appear |
| 6 | Pip venv install: repeat steps 1 to 5 starting from the older version | Same result as steps 1 to 5; the log shows the pip command for the venv |
| 7 | Uv tool install: repeat steps 1 to 5 starting from the older version | Same result; the log shows `uv tool install elitea-mcp@latest` (the PR uses this, not `uv tool upgrade`) |
| 8 | After each install check the tray connection | The tray shows Connected on the new version |
| 9 | Optional: on macOS or Linux repeat steps 1 to 5 for the installs available | Record the results; do not block on them |

## Expected Final State

All three installs are on the new version with one tray running and the upgrade output in the log.

## Pass/Fail Criteria

**Pass:**
- Each install updates and restarts into the new version
- Exactly one tray process after the restart and no terminal window left open
- About and `elitea-mcp --version` show the new version
- The upgrade output is in `elitea-mcp-update.log`

**Fail:**
- The tray does not return, or two trays run
- The version does not change but the update is reported as successful
- A terminal window stays open
- `elitea-mcp.exe` cannot be replaced on Windows (record the error)
