---
id: ELITEA-5277
title: "Verify library loggers cannot leak URLs or payloads"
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
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`, and an `http` server whose `url` carries a fake query secret: `https://mcp.example.com/mcp?api_key=FAKE-QKEY-5555`
- A Local MCP and an agent tagged `mcp` that can call a local tool
- A search tool for the logs folder

## Test Data

| Library logger | Search term |
|----------------|-------------|
| httpx | `httpx` |
| httpcore | `httpcore` |
| mcp | `mcp` |
| urllib3 | `urllib3` |
| socketio | `socketio` |
| engineio | `engineio` |
| asyncio | `asyncio` |
| anyio | `anyio` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Set `"log_level": "debug"` and run `elitea-mcp serve` with the `http` server whose `url` includes `?api_key=FAKE-QKEY-5555` | The client starts; the remote server may fail to connect, which is acceptable |
| 2 | Call a local tool from platform chat with the value `SENTINEL-PAYLOAD-777` | The tool call completes |
| 3 | Search the client log and servers log for each logger name in Test Data | Library lines, if any, contain no raw URL key and no tool payload |
| 4 | Search all logs for `FAKE-QKEY-5555` and `SENTINEL-PAYLOAD-777` | Neither is found in clear text; the query value is masked |
| 5 | Check the level of the lines written by each library logger in Test Data | No INFO or DEBUG lines from `httpx`, `httpcore`, `mcp`, `urllib3`, `asyncio` or `anyio` (they stay at WARNING); `socketio` and `engineio` write only ERROR lines. DEBUG raises only the client's own `elitea_mcp` logger |

## Expected Final State

Library loggers never write raw URLs, tool payloads or unmasked stderr handler output, even with DEBUG on.

## Pass/Fail Criteria

**Pass:**
- No raw URL key, tool payload or unmasked output from any listed library logger
- DEBUG affects only the `elitea_mcp` logger; library loggers stay at WARNING (`socketio` and `engineio` at ERROR)

**Fail:**
- A library logger line shows the URL with the key or a tool payload
