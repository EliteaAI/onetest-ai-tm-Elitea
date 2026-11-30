---
id: ELITEA-5065
title: "Run History — MCP tools/call of an Agent or Pipeline Writes One \"MCP run\" Row; Platform Tools Write None (API)"
priority: high
type: regression
module: analytics
status: draft
execution_type: manual
tags: [automated:API:regression, feat:analytics, feat:mcp, issue:7610, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7610"]
---

# ELITEA-5065: Run History — MCP tools/call of an Agent or Pipeline Writes One "MCP run" Row; Platform Tools Write None (API)

**Module:** analytics · **Priority:** high · **Type:** regression

**Objective:** Regression of #7610 for MCP, verified on DEV (project 777, 2026-11-30): 11 / 11 checks. Manual source: ELITEA-5061.

MCP endpoint: JSON-RPC over HTTP, `POST https://<env>/app/{project}/mcp`, headers `Authorization: Bearer <token>`, `Accept: application/json, text/event-stream`.

---

## Preconditions

- `record_api_runs: true`. Agent basic (**B**) and the failing pipeline (**PF**), versions tagged `mcp`.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | `tools/list`. | `QA-SCH_Agent_basic` and the pipeline tool listed, required `task`. |
| 2 | Admin `tools/call` `QA-SCH_Agent_basic` `{"task": "<marker>: say hi"}`. | `result.content[0].text` = answer, `isError: false`. |
| 3 | List `execution_type=mcp` for the agent; open the marker row. | `name` "MCP run: QA-SCH Agent basic", `meta.execution_type: "mcp"`, private, author = admin; the answer = the tool text, not streaming. |
| 4 | `tools/call` the PF tool. | A row "MCP run: …" with `source: "pipeline"`; last group `meta.is_error: true`. **Record** `isError` of the MCP result (false on DEV). |
| 5 | `execution_type=mcp` vs `api`. | mcp lists only "MCP run" rows; api lists none of them. |
| 6 | Editor `tools/call` B. | Editor and admin both list the row. |
| 7 | `tools/call` `get_auth_user`. | The number of mcp rows is unchanged. |

---

## Expected Final State

One mcp row per agent / pipeline call.

## Teardown

None.
