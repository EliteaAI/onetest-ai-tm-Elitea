---
id: ELITEA-5329
title: "Verify the summary line and the serve table show registered and failed servers with masked output"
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
- Shipped behavior (source of truth, differs from the issue text): `serve` prints `N tools, registered` and never an exit code; a failed server shows the last 5 output lines, masked
- Config with 4 servers: `ok-a`, `ok-b` (healthy stdio), `bad-exit` (writes 7 lines to stderr, the last ones containing `GITHUB=ghp_FAKE123456789` and `?api_key=QSECRET`, then exits) and `bad-cmd` (`no-such-cmd-xyz`)
- `env` of `bad-exit` has `GITHUB=ghp_FAKE123456789`
- Related cases: ELITEA-5282 (console lines also appear in the log), ELITEA-5286 (server stderr is logged and masked)

## Test Data

| Item | Expected |
|---|---|
| Summary line | `2 of 4 MCP servers connected. Failed: bad-exit, bad-cmd` (record the exact wording) |
| Healthy row | `✓ ok-a ... N tools, registered` |
| Failed row | `✗ bad-exit ... failed: ...` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `elitea-mcp serve` in PowerShell with the 4-server config | Console prints one summary line `2 of 4 MCP servers connected.` followed by the names of the failed servers |
| 2 | Look at the rows for `ok-a` and `ok-b` | Each row starts with ✓ and ends with `N tools, registered`; N matches the tools of that server |
| 3 | Look at the rows for `bad-exit` and `bad-cmd` | Each row starts with ✗ and contains `failed:` with the reason |
| 4 | Look at the output shown under `bad-exit` | At most the last 5 lines are shown, not all 7 |
| 5 | Search the console text for `ghp_FAKE123456789` and `QSECRET` | No match; masked values show `****` |
| 6 | Search the console text for `exit code` | No match; the text says "exited during start" |
| 7 | Fix `bad-exit` and `bad-cmd` so all 4 servers are healthy; run `serve` again | Summary shows 4 of 4 connected (record the wording); no ✗ row |
| 8 | Break all 4 servers; run `serve` | Summary shows 0 of 4 and every row is ✗; record whether the client still connects to the platform (open point with the developer) |
| 9 | Start the tray with the 2-healthy config and compare its notification with the `serve` summary | Same counts and the same failed names |

## Expected Final State

The summary and the table give an exact picture of which servers work, with at most 5 masked output lines per failed server.

## Pass/Fail Criteria

**Pass:**
- Counts and names in the summary are correct
- ✓ and ✗ rows are correct
- Output is limited to 5 lines and masked
- No exit code is shown

**Fail:**
- A wrong count
- A secret in the output
- An exit code is printed
