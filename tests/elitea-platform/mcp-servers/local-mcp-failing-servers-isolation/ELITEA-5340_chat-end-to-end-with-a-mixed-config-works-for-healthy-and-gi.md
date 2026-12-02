---
id: ELITEA-5340
title: "Verify chat end to end with a mixed config works for healthy and stateful servers and gives a named error for a failed server"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#9 (#7076) is installed on Windows with Python 3.11 or newer
- A Local MCP and an agent tagged `mcp` in `{{base_url}}/app/`; the agent can use the Local MCP tools
- Config with a healthy `ok-pw`, a healthy stateful server `keeper` (`"stateful": true`) with a counter tool, and a runtime-failed server `bad-exit` (exits at start). Optionally one server that breaks after it worked (`will-break`)
- Related cases: ELITEA-5140 covers only servers skipped by config validation. ELITEA-5291 covers chat details for healthy calls

## Test Data

| Server | Prompt to the agent |
|---|---|
| `ok-pw` | "Open https://example.com and tell me the page title" |
| `keeper` | "Call the counter tool twice and tell me both results" |
| `bad-exit` | "Use a tool of `bad-exit`" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the client with the mixed config | `ok-pw` and `keeper` ✓; `bad-exit` ✗ |
| 2 | In `{{base_url}}/app/` open the Local MCP | Tools of `ok-pw` and `keeper` are listed; no tool of `bad-exit` |
| 3 | In chat, send the `ok-pw` prompt to the agent | The tool runs and the agent answers with the page title |
| 4 | Send the `keeper` prompt | Counter returns 1 then 2 (state kept) |
| 5 | Send the `bad-exit` prompt | The agent reports a named error for `bad-exit` (record the wording); the answer does not wait for the platform timeout |
| 6 | Send the `ok-pw` prompt again | It still works after the failed call |
| 7 | Optional: stop `will-break` by hand and send a prompt for it | Named error at once; `ok-pw` and `keeper` still work |
| 8 | Fix `bad-exit`, click **Retry Failed Servers** and send the `bad-exit` prompt | The tool runs |

## Expected Final State

Healthy and stateful servers work from chat at all times; a failed server answers with a named error and recovers after a retry.

## Pass/Fail Criteria

**Pass:**
- Healthy and stateful calls work
- Failed-server call gives a named error
- Recovery works after retry

**Fail:**
- A healthy call fails after a failed call
- Silent timeout or a generic error without the server name
