---
id: ELITEA-5328
title: "Verify each failed server gets a named message with name, reason and hint for every failure class"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#9 (#7076) is installed on Windows with Python 3.11 or newer; the tray and `elitea-mcp serve` are available
- Shipped behavior (source of truth, differs from the issue text): failures are classified as `command_not_found`, `exited`, `timeout`, `unreachable`, `auth` and `invalid_config`; a server that dies is reported as "exited during start" and its last output goes to `<server>-error.txt`
- Valid `deployment_url`, token and numeric `project_id` in `config.json`
- One healthy stdio server `ok-pw` (for example Playwright) next to the broken servers listed in Test Data
- Fake secrets only: `GITHUB=ghp_FAKE123456789`, header `X-Key` value `FAKEVALUE` with a trailing space
- Related cases: ELITEA-5125 (config-level skipping only), ELITEA-5288 (connect, declined and notification events reach the log); the folder `local-mcp-pre-flight-validation` covers platform pre-flight messages only

## Test Data

| Server name | Definition | Expected class |
|---|---|---|
| `bad-cmd` | stdio, `command` = `no-such-cmd-xyz` | `command_not_found` |
| `bad-exit` | stdio, `python -c "import sys; sys.stderr.write('boom'); sys.exit(3)"` | `exited` ("exited during start") |
| `bad-hang` | stdio, `python -c "import time; time.sleep(3600)"`, `startup_timeout` 5 | `timeout` |
| `bad-url` | `http`, `url` = `http://127.0.0.1:9/mcp` | `unreachable` |
| `bad-auth` | `http` or `sse` server that answers 401 to the fake token | `auth` |
| `bad-hdr` | `http`, header `X-Key` = `FAKEVALUE ` (trailing space) | `invalid_config` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Put `ok-pw` and `bad-cmd` in `config.json`; click **Start** in the tray | The tray notification names `bad-cmd`, says the command was not found and gives a hint; `ok-pw` connects |
| 2 | Open the log file from the tray **Logs** menu and find the line for `bad-cmd` | One line with the server name, the reason and the hint |
| 3 | Replace `bad-cmd` with `bad-exit`; click **Restart** | Message names `bad-exit` and says it exited during start; no exit code is shown |
| 4 | Open `bad-exit-error.txt` | The file holds the last output (`boom`) |
| 5 | Replace with `bad-hang`; click **Restart** and wait | Tray leaves "Starting MCP servers..." and the message names `bad-hang` with `did not respond within 5 s` |
| 6 | Replace with `bad-url`; click **Restart** | Message names `bad-url` and says the server is unreachable |
| 7 | Replace with `bad-auth`; click **Restart** | Message names `bad-auth` and points to the credentials (auth) |
| 8 | Replace with `bad-hdr`; click **Restart** | Message names `bad-hdr` as an invalid config (header value); the message does not quote `FAKEVALUE` |
| 9 | Repeat step 8 with a line break inside the header value | Same invalid_config message; the value is not quoted |
| 10 | Put all six broken servers plus `ok-pw` in the config; click **Restart** | One notification per failed server (6 in total) |
| 11 | Wait 2 minutes and check the notifications and the log | No endless duplicates of the same failure |
| 12 | Run `elitea-mcp serve` with the same config | Console shows the name, reason and hint for each failed server; record the exact wording |

## Expected Final State

Every failed server is named with its reason and a hint in the tray, the `serve` console and the log; the healthy server stays connected.

## Pass/Fail Criteria

**Pass:**
- Each failure class gives its own reason
- Name and hint are present in tray, console and log
- Header values are not quoted
- One notification per failed server

**Fail:**
- A generic message without the server name
- An exit code or raw response text is shown
- Duplicate notifications repeat
