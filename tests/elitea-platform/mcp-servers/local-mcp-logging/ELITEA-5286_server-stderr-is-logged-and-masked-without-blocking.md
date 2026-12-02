---
id: ELITEA-5286
title: "Verify server stderr is logged and masked without blocking tool calls"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed; log level is INFO
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`; the servers have `env` `GITHUB=ghp_FAKE123456789`
- A stateless server and a stateful server (`stateful: true`) whose scripts write to stderr as listed in Test Data and include the `env` value
- An agent tagged `mcp` that can call a tool on each server

## Test Data

| Stderr pattern | Size |
|----------------|------|
| Normal line with the `env` value | short |
| Long line | 64 KB |
| Very long line | about 1 MB |
| Burst | more than 10,000 lines at once |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start `serve` with both servers and make each write one normal line with the `env` value | The line reaches the servers log with the value masked |
| 2 | Make each server write a 64 KB line, then a line of about 1 MB | Both are handled (stored or truncated); the client does not crash or freeze |
| 3 | Make each server write a burst of more than 10,000 lines and call a tool during the burst | The tool call finishes in a normal time; it is not blocked |
| 4 | Check the servers log after the burst | Dropped lines are counted (the queue holds 10,000 lines); record where the count is reported |
| 5 | Search the servers log for `ghp_FAKE123456789` | Not found in clear text |

## Expected Final State

Server stderr is logged masked, bursts never block tool calls, and dropped lines are counted.

## Pass/Fail Criteria

**Pass:**
- Stderr lines are in the servers log with secrets masked
- Tool calls are not slowed or blocked by long lines or bursts
- Dropped lines are counted

**Fail:**
- A tool call hangs or the client freezes during a burst
- A secret from stderr appears in clear text
- Dropped lines are lost without a count
