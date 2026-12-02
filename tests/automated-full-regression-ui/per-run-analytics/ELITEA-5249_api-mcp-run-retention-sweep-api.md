---
id: ELITEA-5249
title: "Run History Retention — sweep_api_runs Deletes Only API / MCP Runs Older Than N Days; Shared, Live, Chat and Schedule Runs Are Kept (API)"
priority: high
type: regression
module: analytics
status: draft
execution_type: manual
tags: [automated:API:regression, feat:analytics, eng:api, issue:7812, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7812"]
---

# ELITEA-5249: Run History Retention — sweep_api_runs Deletes Only API / MCP Runs Older Than N Days; Shared, Live, Chat and Schedule Runs Are Kept (API)

**Module:** analytics · **Priority:** high · **Type:** regression

**Objective:** Regression of #7812, verified on stage2 (project 126, 2026-12-02) with ELITEA MCP + REST checks before and after the sweep. Manual source: ELITEA-5248.

Row checks through the ELITEA MCP tool `get_elitea_core_conversations` (project MCP `https://<env>/app/{project}/mcp`) or REST `GET /api/v2/elitea_core/conversations/prompt_lib/{project}?source=agent&participant_id=<app>&entity_name=application&execution_type=api|mcp`. The admin task runs in the Admin Portal (Admin tasks); a project token can't call it.

---

## Preconditions

- As ELITEA-5248: rows R1–R5 older than 24 h, R6, R7, C1 and S1 younger. R3 has a share link; R4 and R7 wait for approval.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | List all API / MCP rows of the agents (MCP or REST). | R1–R7 are listed; R4 and R7 have `run_status: waiting_for_approval`. |
| 2 | Retention 0: `sweep_api_runs` `project_id=<P>`. | "retention is off; pass older_than_days to sweep anyway". |
| 3 | `sweep_api_runs` `project_id=<P>;older_than_days=1`. | `dry_run: True`, `deleted: 0`, `would_delete` = old plain API / MCP runs (stage2: 4 = 3 plain + 1 waiting). Step 1 list unchanged. |
| 4 | `sweep_api_runs` `project_id=<P>;older_than_days=1;dry_run=false`. | `deleted` = the same number, `failed: 0`. |
| 5 | List again; GET each id. | R1, R2, R5 gone ("No such conversation"). R3, R6, R7, C1 and the schedule run conversations of S1 still there. |
| 6 | `GET /api/v2/elitea_core/shared_chat_links/prompt_lib/{project}/<R3>`. | 200, the token is still active. |
| 7 | R4 (waiting, older than 24 h). | Kept. **stage2 2026-12-02: deleted**, together with the plain rows. |

---

## Expected Final State

Only the old plain API / MCP rows are gone.

## Teardown

Retention back to 0.
