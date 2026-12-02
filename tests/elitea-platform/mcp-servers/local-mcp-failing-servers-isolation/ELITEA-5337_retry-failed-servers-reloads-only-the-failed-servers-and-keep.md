---
id: ELITEA-5337
title: "Verify Retry Failed Servers reloads only the failed servers and keeps healthy ones connected"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#9 (#7076) is installed on Windows with Python 3.11 or newer
- Shipped behavior: the tray item is **Retry Failed Servers**
- Config with a healthy `ok-pw`, a server `recover` that fails first and can be fixed (for example a wrong `command` that you correct later) and a server `still-bad` (`no-such-cmd-xyz`)
- `Get-Process` to check the process id of `ok-pw`; log file open from the tray **Logs** menu
- Related cases: ELITEA-5119 (only checks that the tray does not crash with a broken config; it does not click the retry)

## Test Data

| Server | State before retry | Expected after retry |
|---|---|---|
| `ok-pw` | ✓ registered | unchanged, same process id |
| `recover` | ✗ failed, fixed now | ✓ registered |
| `still-bad` | ✗ failed, not fixed | ✗ failed, named again |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the client with the three servers | `ok-pw` ✓; `recover` and `still-bad` ✗ |
| 2 | Note the process id of `ok-pw` and the tools on the platform | Values recorded |
| 3 | Fix the `command` of `recover` in `config.json` (save the file) | Config is valid; nothing else changes yet |
| 4 | Open the tray menu and click **Retry Failed Servers** | The item is available; the click is accepted |
| 5 | Open the **Servers** submenu | `recover` is ✓; `still-bad` is ✗; `ok-pw` is ✓ |
| 6 | Check the process id of `ok-pw` and the log | Same process id; no disconnect and no reconnect line for `ok-pw` |
| 7 | Check the tools on the platform and call a tool of `recover` from chat | `recover` tools are listed and work; `ok-pw` tools were not removed at any time (record any gap) |
| 8 | Check the notifications | One new notification for `still-bad` at most; none for `ok-pw` |
| 9 | Click **Retry Failed Servers** again with only `still-bad` failing | `still-bad` stays ✗ with the same reason; no crash |
| 10 | Stop the client and look at the menu | **Retry Failed Servers** is unavailable or does nothing; record the actual result |
| 11 | Start the client and click **Retry Failed Servers** while the first registration is still pending (use a slow `recover`) | No crash and no duplicate registration; record the actual result |
| 12 | With no failed server click **Retry Failed Servers** | No crash; record the actual result |

## Expected Final State

Only the failed servers are reloaded; healthy servers are not touched.

## Pass/Fail Criteria

**Pass:**
- Fixed server registers
- Still-failing server is reported again
- Healthy servers keep their process and tools
- No crash in the edge cases

**Fail:**
- A healthy server reconnects
- Duplicate registration
- A crash
