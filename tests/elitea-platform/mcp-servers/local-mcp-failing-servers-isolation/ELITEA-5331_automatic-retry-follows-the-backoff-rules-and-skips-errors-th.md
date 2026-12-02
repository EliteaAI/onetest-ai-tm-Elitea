---
id: ELITEA-5331
title: "Verify automatic retry follows the backoff rules and skips errors that retrying cannot fix"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#9 (#7076) is installed on Windows with Python 3.11 or newer; debug logging is enabled so retries show in the log
- Shipped behavior: automatic retry with backoff was added by the developer and was not in the issue; waits are about 30 s, 1, 2 and 5 min, then every 5 min, with jitter and `Retry-After` honored
- Servers: `slow-down` (stdio, hangs at start until a flag file exists), `bad-url` (`http://127.0.0.1:9/mcp`, started later), `bad-cmd` (`no-such-cmd-xyz`), `bad-cfg` (header value with a trailing space), `bad-auth` (answers 401), `flap` (works, then fails again after each recovery), `limited` (http server that answers 429 with `Retry-After: 120`), and a healthy `ok-pw`
- A stopwatch and read access to the log file
- Related cases: ELITEA-5136 (timeout values only)

## Test Data

| Server | Retried automatically | Expected waits |
|---|---|---|
| `slow-down` (timeout) | yes | about 30 s, 1, 2, 5 min, then 5 min |
| `bad-url` (unreachable) | yes | same |
| a server that worked and then broke | yes | same |
| `bad-cmd` | no | none |
| `bad-cfg` | no | none |
| `bad-auth` | no | none |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the client with `ok-pw` and `slow-down`; note the time the failure is reported | `slow-down` is reported as `timeout` |
| 2 | Watch the log for retry attempts and record each time | First retry after about 30 s, then about 1, 2 and 5 min, each with a small random difference |
| 3 | Create the flag file so `slow-down` can start; wait for the next retry | The server registers without a manual restart and its tools show in the tray |
| 4 | Repeat steps 1 to 3 with `bad-url`, starting its http server before the next retry | Same retry times; the server registers once it is reachable |
| 5 | Kill a working server after it registered | It is retried on the same schedule |
| 6 | Add `bad-cmd`, `bad-cfg` and `bad-auth`; restart and wait 10 minutes | The log shows no retry attempt for these three servers |
| 7 | Fix the token for `bad-auth` and click **Retry Failed Servers** | The server registers (manual retry still works) |
| 8 | Use `limited` and read the log | The next retry is not earlier than 120 s |
| 9 | Run `flap` through 3 recover-and-fail cycles | After a recovery that fails again the wait stays long, not back to 30 s; record the times |
| 10 | Keep `slow-down` failing for 15 minutes after the 5-minute step | Retries continue about every 5 minutes with jitter, never faster |
| 11 | Check the notifications during the whole test | No new notification at each retry for the same unchanged failure |

## Expected Final State

Recoverable failures heal on a slow schedule; unrecoverable ones wait for the user.

## Pass/Fail Criteria

**Pass:**
- Retry times match the schedule with jitter
- Errors that retrying cannot fix are never retried
- `Retry-After` is honored
- A flapping server keeps the long wait

**Fail:**
- A retry storm
- A retry of `command_not_found`, `invalid_config` or `auth`
- A retry earlier than `Retry-After`
