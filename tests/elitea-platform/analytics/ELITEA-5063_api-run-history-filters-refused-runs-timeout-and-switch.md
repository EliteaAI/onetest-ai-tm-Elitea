---
id: ELITEA-5063
title: "Run History — Event filter API / MCP, refused runs leave no row, a sync timeout closes the row, other triggers are not recorded as API, and the switch off writes nothing"
priority: high
type: functional
module: analytics
status: ready
execution_type: manual
tags: [feat:analytics, eng:api, issue:7610, issue:7604, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7610", "EliteaAI/elitea_issues#7604"]
---

# ELITEA-5063: Run History — Event filter API / MCP, refused runs leave no row, a sync timeout closes the row, other triggers are not recorded as API, and the switch off writes nothing

**Module:** analytics · **Priority:** High · **Type:** Functional

**Objective:** Verify the edges of #7610: the Event filter options API / MCP (#7604) list the new rows; a run refused before it starts leaves no row; a sync run that times out closes its row with "Agent run timed out"; chat, schedule and webhook runs are not recorded as API; with `record_api_runs: false` nothing is written.

---

## Preconditions

- As ELITEA-5060; Agent basic has API, MCP, chat and schedule runs.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run History → Event = **API**. | Only "API run" rows. |
| 2 | Event = **MCP**. | Only "MCP run" rows. |
| 3 | Event = **Chat**, **Manual**, **Scheduled**, **Test**. | No API / MCP rows. |
| 4 | Combine Event = API with **Status** and **Version**. | Rows match all filters. |
| 5 | API: `GET …/conversations/…?execution_type=bogus`. | 400 "execution_type is not a valid value". |
| 6 | Predict with an unknown `version_id`, and with a broken body (`user_input: 123`). | 4xx; no new row. |
| 7 | Predict while the input guardrail blocks the input (if configured). | 422; no new row. |
| 8 | Sync predict on an agent that runs longer than the predict timeout. | `{"error": "Timeout"}`; the row ends with "Agent run timed out" (or "Pipeline run timed out"), not streaming. |
| 9 | Run Now / Test Run of a schedule; a chat message; a webhook call. | Rows named "Manual run" / "Scheduled run" / chat / webhook — never "API run". |
| 10 | Set `record_api_runs: false`, restart, predict again. | Response unchanged; **no** new row. |

---

## Expected Final State

Only real API / MCP runs have API / MCP rows.

---

## Pass/Fail Criteria

**Pass:**
- Filters, refusals, timeout and the switch behave as above.

**Fail:**
- A refused run leaves a row, a timeout leaves a streaming row, other triggers are marked API, or the switch off still writes rows.

## Teardown

Restore `record_api_runs` to the env's agreed value.
