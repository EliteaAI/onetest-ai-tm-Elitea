---
id: ELITEA-5061
title: "Run History — agent and pipeline runs started over MCP tools/call show as \"MCP run\" rows with Event MCP"
priority: high
type: functional
module: analytics
status: ready
execution_type: manual
tags: [feat:analytics, feat:mcp, eng:api, issue:7610, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7610"]
---

# ELITEA-5061: Run History — agent and pipeline runs started over MCP tools/call show as "MCP run" rows with Event MCP

**Module:** analytics · **Priority:** High · **Type:** Functional

**Objective:** Verify #7610 for MCP: an agent or pipeline called as an MCP tool (`tools/call` on the project MCP server) writes a Run History row **"MCP run: <agent>"** with Event **MCP**. Other MCP tools (platform API tools) write no run row.

---

## Preconditions

- `record_api_runs: true` (ELITEA-5060).
- Agent basic and the failing pipeline (ELITEA-5060), both with the tag **mcp** (an agent is exposed over MCP only when its version has the `mcp` tag).
- An MCP client connected to `https://<env>/app/{project}/mcp` with the tester's token (e.g. Claude Code / VS Code MCP config, or plain JSON-RPC over HTTP).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | `tools/list`. | Tools `QA-SCH_Agent_basic` and the pipeline are listed (input `task`). |
| 2 | `tools/call` `QA-SCH_Agent_basic` `{"task": "QA-M1: say hi"}`. | The tool result text is the agent answer, `isError: false`. |
| 3 | Agent basic → Run History. | Row **"MCP run: QA-SCH Agent basic"**, Event **MCP**, Success; the answer equals the tool result text. |
| 4 | `tools/call` the failing pipeline. | Row under the pipeline's Run History, Status **Failed**. **Record**: the MCP tool result has `isError: false` although the run failed (DEV 2026-11-30). |
| 5 | Event filter **MCP**, then **API**. | MCP lists only MCP rows; API lists no MCP rows. |
| 6 | `tools/call` a platform tool (e.g. `get_auth_user`). | No new Run History row. |
| 7 | Remove the `mcp` tag from Agent basic; `tools/list`. | The agent is no longer listed. |

---

## Expected Final State

Each agent / pipeline MCP call left one MCP row.

---

## Pass/Fail Criteria

**Pass:**
- MCP agent and pipeline runs have one row with Event MCP and the right status; other MCP tools leave none.

**Fail:**
- No row, a row marked API, or a row for a non-agent tool.

## Teardown

Restore the `mcp` tag if needed.
