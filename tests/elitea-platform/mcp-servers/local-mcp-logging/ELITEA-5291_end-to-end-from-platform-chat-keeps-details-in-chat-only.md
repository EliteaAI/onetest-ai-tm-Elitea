---
id: ELITEA-5291
title: "Verify end-to-end Local MCP calls from platform chat show details in chat and only summaries in the client log"
priority: high
type: integration
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed and connected
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token, a numeric `project_id` and a server with `env` `GITHUB=ghp_FAKE123456789`
- A Local MCP is created in `{{base_url}}/app/` > MCPs and attached to an agent tagged `mcp`
- Debug Logging is on

## Test Data

| Field | Value |
|-------|-------|
| Prompt | Ask the agent to call a local tool with the argument `SENTINEL-E2E-ARG` |
| Env secret | `GITHUB=ghp_FAKE123456789` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the client and wait for "Connected" | The Local MCP shows as connected in the platform |
| 2 | In chat, send the prompt from Test Data | The agent calls the local tool and answers |
| 3 | Open the tool call details in the chat | Chat shows the tool input and output |
| 4 | Search the client log and servers log for `SENTINEL-E2E-ARG` and for the tool result | Not found; only a `Tool call: ... status=ok duration_ms=...` line and DEBUG key and size lines exist |
| 5 | Search all logs for `ghp_FAKE123456789` | Not found in clear text |

## Expected Final State

The platform flow works and chat shows full details, while the client log contains only one-line summaries and no secrets.

## Pass/Fail Criteria

**Pass:**
- The agent calls local tools successfully from chat
- Chat shows inputs and outputs
- The log has only summaries and masked secrets

**Fail:**
- The tool call fails because of the logging change
- Arguments, results or the env secret appear in the log

Related cases (re-validation): config-json-validation ELITEA-5140, local-mcp-doctor-diagnostics ELITEA-5112
