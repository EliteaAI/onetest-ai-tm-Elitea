---
id: ELITEA-5330
title: "Verify a server that breaks mid-session gets an immediate named error and healthy servers keep their tools"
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
- Steps 7 and 8 need a DEV platform build with protocol 2 (EliteaAI/pylon#8, elitea_core#705); until then the client uses add-only registration (step 9)
- A Local MCP and an agent tagged `mcp` in `{{base_url}}/app/`
- Config with a healthy stdio server `ok-pw` and a second server `will-break` that works at start and can be stopped by hand (for example a local http MCP server that you can kill)
- Related cases: ELITEA-5291 (calls from chat show details in chat), ELITEA-5279 (one INFO line per tool call)

## Test Data

| Item | Value |
|---|---|
| Tool to call on the broken server | any tool of `will-break` |
| Platform timeout | record the value used by the platform for a tool call |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the client and wait until both servers are registered | Tray shows both servers with ✓ |
| 2 | In chat, call a tool of `will-break` | The tool runs and returns a result |
| 3 | Stop the `will-break` process by hand | The process is gone |
| 4 | Call the same tool from chat and start a timer | The answer comes at once (record the seconds), not after the platform timeout |
| 5 | Read the error text | It names `will-break` and says the server is broken or not available; record the exact wording |
| 6 | Call a tool of `ok-pw` from chat | The tool runs normally and its tools are still listed |
| 7 | Protocol-2 platform: open the Local MCP in `{{base_url}}/app/` | `will-break` is shown offline; `ok-pw` stays online |
| 8 | Start `will-break` again and wait for recovery (or click **Retry Failed Servers**) | `will-break` is back online and its tool works from chat |
| 9 | Legacy platform (no protocol 2): repeat steps 3 to 5 | The client still answers at once with the named error; record whether `will-break` is shown online on the platform |

## Expected Final State

A broken server never makes calls wait for the platform timeout and never removes the tools of the healthy servers.

## Pass/Fail Criteria

**Pass:**
- Error is immediate and names the server
- `ok-pw` tools keep working
- On protocol 2 the server is shown offline and then recovers

**Fail:**
- The call hangs until the platform timeout
- Healthy tools disappear
- The broken server stays online on a protocol-2 platform
