---
id: ELITEA-5278
title: "Verify tool arguments and results are never written to the log, even at DEBUG"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed
- Shipped behavior (source of truth, differs from the issue text): tool arguments and results are never logged, even at DEBUG; DEBUG adds only argument keys and the result size
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`
- A Local MCP created in `{{base_url}}/app/` > MCPs and an agent tagged `mcp` that can call a local tool that echoes its input
- Debug Logging is on (Tray > Logs > Enable Debug Logging)

## Test Data

| Field | Value |
|-------|-------|
| Argument value | `SENTINEL-ARG-123` |
| Result value | `SENTINEL-RESULT-456` (returned by the tool) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In platform chat ask the agent to call the local tool with `SENTINEL-ARG-123` so the result contains `SENTINEL-RESULT-456` | The call completes and chat shows the input and output |
| 2 | Search all files in the logs folder and the console for both sentinels | Neither sentinel is found |
| 3 | Open the DEBUG lines for the call | Only argument names (keys) and the result size are shown |
| 4 | Run `elitea-mcp run` with `"log_level": "debug"` and ask an agent a question | Debug output shows only types, counts and keys |
| 5 | Search the console and the IDE MCP log for agent answers, chat history and platform responses | No answer text, chat history or platform response content appears |

## Expected Final State

Tool arguments, tool results and platform response content are absent from every log in every mode, including DEBUG.

## Pass/Fail Criteria

**Pass:**
- Neither sentinel appears in any log or console
- DEBUG shows only argument keys and result size
- `run` debug output contains only types, counts and keys

**Fail:**
- Any argument or result value, answer text or chat history is logged
