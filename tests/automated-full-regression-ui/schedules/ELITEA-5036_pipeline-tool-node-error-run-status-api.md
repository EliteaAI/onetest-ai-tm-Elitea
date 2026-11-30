---
id: ELITEA-5036
title: "Pipeline Runs — a Failing Toolkit Node as the Last Step Fails the Run; Run Status Follows the Last Reply (API)"
priority: high
type: regression
module: schedules
status: draft
execution_type: manual
tags: [automated:API:regression, feat:schedules, feat:pipelines, issue:7434, issue:7303, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7434", "EliteaAI/elitea_issues#7303"]
---

# ELITEA-5036: Pipeline Runs — a Failing Toolkit Node as the Last Step Fails the Run; Run Status Follows the Last Reply (API)

**Module:** schedules · **Priority:** high · **Type:** regression

**Objective:** Regression of the #7434 status rule for pipelines, verified on DEV (project 777) on 2026-11-30: run 1069 (failing node last, Failed) and run 1068 (failing node then an LLM node, Success). Manual source: ELITEA-5034.

---

## Preconditions

- Toolkit **TK-BAD** (GitHub, wrong token).
- Pipelines **P1** (toolkit `read_file` → LLM "Say OK" → END) and **P2** (toolkit `read_file` → END), both linked to TK-BAD.
- The owner's paused schedules **S1** (P1) and **S2** (P2): `entity_type: pipeline`, `run_mode: prompt`, `prompt: "Run"`.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create a pipeline schedule without `run_mode`. | 400, field `run_mode`, "Choose entry_point or prompt as the run mode of a pipeline". |
| 2 | Same with `run_mode: entry_point` and a `prompt`. | 400, field `prompt`, "Entry point runs take no prompt or variables". |
| 3 | `POST …/S2/run`; poll until it ends. | `status: failed`, `reason` "The run failed: The step 'read_file' of github could not be completed…". |
| 4 | Events of step 3. | `agent_started` "Pipeline started: …", `tool_call` with `level: "error"`, `finished` with `level: "error"`. |
| 5 | The last message of S2's conversation. | The tool error text (401 Bad credentials); `meta.is_error: true`. |
| 6 | `POST …/S1/run`; poll until it ends. | Per the PO decision in ELITEA-5034. DEV 2026-11-30: `status: success`, last message "OK" (`is_error: false`), `tool_call` event with `level: "error"`. |

---

## Expected Final State

S2's last run is Failed; S1 follows the agreed rule.

## Teardown

Delete S1 and S2.
