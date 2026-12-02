---
id: ELITEA-5112
title: "Verify doctor matches the platform for a Local MCP created in ELITEA"
priority: medium
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7074]
---

## Preconditions

- ELITEA MCP Client build containing #7074 is installed via pipx; `elitea-mcp doctor` and the tray are available
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id` the token can access
- Access to the console, the tray log and the folder with `elitea-mcp-diagnostics.txt`
- A Local MCP is created in `{{base_url}}/app/` > MCPs and attached to an agent
- One connected and one disconnected server

## Test Data

| Field | Value |
|-------|-------|
| Related cases | ELITEA-1949, ELITEA-1958, ELITEA-1943 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run doctor and open MCPs in ELITEA | Server statuses match, for connected and disconnected servers |
| 2 | Run ELITEA-1949, 1958 and 1943 | All pass |
| 3 | Open the agent in chat and use a Local MCP tool with the new client build | The tool works |

## Expected Final State

Doctor and the platform agree, and Local MCP usage is not affected.

## Pass/Fail Criteria

**Pass:**
- Statuses match
- Related cases pass
- Agent tool works in chat

**Fail:**
- Statuses differ
- A related case fails
- Tool fails in chat
