---
id: ELITEA-5060
title: "Run History — agent and pipeline runs started over the REST predict API show as \"API run\" rows with Event API, for every version and run mode"
priority: critical
type: functional
module: analytics
status: ready
execution_type: manual
tags: [feat:analytics, feat:agents, feat:pipelines, eng:api, issue:7610, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7610"]
---

# ELITEA-5060: Run History — agent and pipeline runs started over the REST predict API show as "API run" rows with Event API, for every version and run mode

**Module:** analytics · **Priority:** Critical · **Type:** Functional

**Objective:** Verify #7610 (elitea_core #747): an agent or pipeline run started through `POST /api/v2/elitea_core/predict/prompt_lib/{project}/{version_id}` (sync, async, with callback) writes one Run History row. The row is named **"API run: <agent>"**, has Event **API**, and holds the input, the final answer and the version used.

**Switch:** recording is **off by default**. The elitea_core plugin config needs `record_api_runs: true` and a restart of `pylon_main`. If the config was saved through admin, the live value is in `plugin_config` (pylon.db).

---

## Preconditions

- `record_api_runs: true` on the env.
- A team project **P**; the tester's personal token.
- **Test data** ([test-data/schedules](../../../test-data/schedules/README.md)): Agent basic, versions **base** ("Start with ONE") and **vars** ("Start with TWO … {{topic}} … {{team}}"); Pipeline basic; a pipeline whose last node is a failing toolkit node (GitHub with a wrong token, see ELITEA-5034).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | `POST …/predict/…/{base}` `{"user_input": "QA-1: say hi"}` (sync). | 200; `output_text` starts with "ONE". |
| 2 | Open Agents → Agent basic → **Run History**. | A new row: name **"API run: <agent>"**, Event **API**, Status Success, the date of the call. |
| 3 | Open the row. | Two messages: the input "QA-1: say hi" (author = the caller) and the answer, identical to `output_text`. Not streaming. |
| 4 | Check the row's **Version** column / filter. | **base**. |
| 5 | `POST …/predict/…/{vars}` with `variables` `topic` and `team`. | Answer starts with "TWO"; the new row shows version **vars**. |
| 6 | Same with `"async_mode": true`. | 200 "Task started" + `task_id`; the row appears and ends **Success** (not stuck in Running). |
| 7 | Same with a `callback_url` (e.g. a webhook.site URL). | The callback arrives; the row ends Success. |
| 8 | Same with `"return_chat_history": true`. | The response still contains `chat_history`; one row only. |
| 9 | Run **Pipeline basic** over the API. | The row is under **Pipelines → Pipeline basic → Run History**, "API run: Pipeline basic". |
| 10 | Run the **failing pipeline** over the API. | Row status **Failed**; the answer shows the tool error. |
| 11 | Open the agent's normal **chat** list. | The API rows are **not** listed among the user's chats (they are Run History rows). **Record** if they are. |

---

## Expected Final State

Every API call left exactly one row, with the right version and status.

---

## Pass/Fail Criteria

**Pass:**
- Every REST run (sync, async, callback; agent and pipeline; every version) has one row with Event API, the input, the final answer and the right status.

**Fail:**
- A run has no row, two rows, a wrong version or status, or the answer differs from the API response.

## Teardown

None (rows stay; they have no retention).
