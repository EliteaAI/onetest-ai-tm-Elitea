---
id: ELITEA-5383
title: "API run waiting for sensitive-tool approval shows Awaiting approval in Run History"
priority: high
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:api, feat:analytics]
requirements: [EliteaAI/elitea_issues#7814]
---

# ELITEA-5383: API run waiting for sensitive-tool approval shows Awaiting approval in Run History

**Module:** artifacts · **Priority:** high · **Type:** regression

---

## Preconditions

- Agent `QA-SCH Agent Artifact` with `create_file` set as sensitive
- User has a personal access token

---

## Test Data

| Field | Value |
|-------|-------|
| Endpoint | `POST {{base_url}}/api/v2/elitea_core/predict/prompt_lib/{project_id}/{agent_id}` |
| Body | `{"user_input": "call create_file to create 'qa-7814.txt' with text 'x' in bucket qa-sch, then answer DONE."}` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send the predict request | 200; `output_text` says approval is required for the sensitive action `qa-sch-artifact.create_file` |
| 2 | Open **Agents → QA-SCH Agent Artifact → Run History** | A row with Event **API** is listed |
| 3 | Check the row's status | Status is **Awaiting approval**, not Success |

---

## Expected Final State

The paused API run is shown with an accurate status.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- Status is Awaiting approval

**Fail:**
- Any step produces an error or unexpected result
- Status is Success or another final state

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC17
