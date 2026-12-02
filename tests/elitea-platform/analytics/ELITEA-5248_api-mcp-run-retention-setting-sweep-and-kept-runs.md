---
id: ELITEA-5248
title: "Run History retention — \"Keep API and MCP Runs (days)\": 0 keeps forever, N deletes API / MCP runs older than N days, and chats, schedule runs, shared and live runs are kept"
priority: high
type: functional
module: analytics
status: ready
execution_type: manual
tags: [feat:analytics, feat:admin-platform, eng:api, issue:7812, issue:7610, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7812"]
---

# ELITEA-5248: Run History retention — "Keep API and MCP Runs (days)": 0 keeps forever, N deletes API / MCP runs older than N days, and chats, schedule runs, shared and live runs are kept

**Module:** analytics · **Priority:** High · **Type:** Functional

**Objective:** Verify #7812 (elitea_core #805, admin_ui #170, EliteaUI #1696). The environment-wide setting **Keep API and MCP Runs (days)** (Admin → Features → Run History → API & MCP Runs) controls automatic deletion of recorded API and MCP runs (#7610):
- **0** (default) keeps runs forever, and the nightly job does nothing.
- **N > 0** makes the nightly job `api_run_retention` (03:23) delete agent / pipeline runs whose `execution_type` is `api` or `mcp` and that are **older than N days**, counted as N × 24 hours, not calendar days.
- The admin task **`sweep_api_runs`** runs the same sweep on demand. It is a dry run by default.
- Kept: human chats; skill, scheduled and webhook runs; runs **still in progress**; runs with a **working share link**; runs an **unfinished history evaluation** reads.

---

## Preconditions

- A platform admin (Admin Portal access) and a project admin of a team project **P**.
- **Record API and MCP Runs** is on.
- Agents in **P**:
  - Agent **A** with a sensitive tool, e.g. Artifact `create_file` on Sensitive Action Tools;
  - Agent **B** with no tools, tagged `mcp`.
- **Test data older than 1 day** (create it the day before, or ask a developer to age the rows):
  - **R1, R2:** plain API runs of A (Success);
  - **R3:** an API run of A, then **Share → create link** (external sharing on);
  - **R4:** an API run of A that **waits for approval** of `create_file` (do not decide it);
  - **R5:** an MCP run of B.
- **Younger test data (today):**
  - **R6:** an API run of A;
  - **R7:** an API run of A waiting for approval;
  - **C1:** a human chat with B;
  - **S1:** a schedule Run Now / Test Run of A.
- Note the conversation ids, e.g. through `GET /api/v2/elitea_core/conversations/prompt_lib/{P}?source=agent&participant_id=<A>&entity_name=application&execution_type=api`.

---

## Steps

### Part A: retention 0 (off)

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Admin Portal → Features → Run History → **API & MCP Runs**. | The card shows **2 settings**: "Record API and MCP Runs" and "Keep API and MCP Runs (days)", with the value **0**. The description says 0 keeps runs forever, deletion runs at 03:23, and what is kept. |
| 2 | Agent A → Run History. | **No** retention line under the filters. |
| 3 | Admin task `sweep_api_runs` with `project_id=<P>`. | Log: "sweep_api_runs: retention is off; pass older_than_days to sweep anyway". Nothing is deleted. |
| 4 | Same task with `project_id=<P>;older_than_days=1` (dry run by default). | Log `{'dry_run': True, 'deleted': 0, 'would_delete': <n>, …}`. `<n>` counts R1, R2 and R5 (and R4, see step 12). It does **not** count R3, R6, R7, C1 or S1. All rows are still there. |
| 5 | Same task with `older_than_days=abc`, `0` and `-1`. | "older_than_days must be a positive integer". Nothing deleted. |
| 6 | In the setting, try **-1** and **3651**, then Save. | Refused (allowed range 0–3650). The value stays 0. |

### Part B: retention N

| # | Action | Expected Result |
|---|--------|-----------------|
| 7 | Set **Keep API and MCP Runs (days)** to **1** and Save; reload. | The value is 1 after the reload. No restart is needed. |
| 8 | Agent A → Run History (reload). | A line under the filters: "API and MCP runs older than 1 day are deleted every night." |
| 9 | Admin task `sweep_api_runs` with `project_id=<P>` (dry run, configured age). | `retention_days: 1`, `would_delete` as in step 4, `deleted: 0`. |
| 10 | Same task with `project_id=<P>;dry_run=false`. | The task starts and returns. Log `deleted: <n>`, `failed: 0`. |
| 11 | Agent A, Agent B, Run History; open each noted conversation. | **Deleted:** R1, R2, R5 (Event filter API / MCP no longer lists them; opening them gives "No such conversation"). **Kept:** R3 (its share link still opens), R6, R7, C1, S1. |
| 12 | Check **R4** (older than 1 day, waiting for approval). | **Kept** ("runs still in progress" are kept). **DEV/stage2 2026-12-02: deleted** (rows 10 and 18). Record and raise it if it is deleted. |
| 13 | Set the value back to **0** and Save. | The Run History line disappears after a reload. |
| 14 | Next morning (after 03:23), with the value **0**. | R6, R7 (now older than 1 day) still exist: the nightly job did nothing. |

### Part C: optional

| # | Action | Expected Result |
|---|--------|-----------------|
| 15 | An API run read by an **unfinished** history evaluation (#7483), older than N. Sweep. | Kept until the evaluation has finished. |
| 16 | Revoke R3's share link (or let it expire). Sweep again. | R3 is deleted. |
| 17 | `sweep_api_runs` with `project_id=all;older_than_days=1` (**dry run only**). | Counts per project. Do **not** run it for real on a shared env: it deletes other teams' runs. |

---

## Expected Final State

The setting is back at 0. Only the old plain API / MCP runs were deleted.

---

## Pass/Fail Criteria

**Pass:**
- 0 keeps everything.
- N deletes only API / MCP runs older than N days.
- Shared, live (streaming or waiting), chat and schedule runs are kept.
- Dry runs change nothing, and the Run History line follows the setting.

**Fail:**
- Anything else is deleted, a dry run deletes, or 0 still deletes in the nightly job.

## Teardown

Set "Keep API and MCP Runs (days)" back to the env's agreed value (0 by default).
