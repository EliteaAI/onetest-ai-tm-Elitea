---
id: ELITEA-5062
title: "Run History — API / MCP run rows are private to the caller and project admins; the stored input is redacted and capped"
priority: high
type: security
module: analytics
status: ready
execution_type: manual
tags: [feat:analytics, nfr:security, feat:roles-permissions, issue:7610, issue:7808, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7610"]
---

# ELITEA-5062: Run History — API / MCP run rows are private to the caller and project admins; the stored input is redacted and capped

**Module:** analytics · **Priority:** High · **Type:** Security

**Objective:** Verify the "who sees the row" and "what is stored" answers of #7610 (elitea_core #747): a row is **private** to the caller, and project admins also see it. The stored input goes through the input guardrail redaction and is capped at **4000** characters. Also verify that nobody but the caller can resume a paused API run (#7808).

---

## Preconditions

- `record_api_runs: true`. Team project **P** with a project admin **ADM**, an editor **ED** and a viewer **VW** (tokens).
- Agent basic; Agent Artifact (sensitive `create_file`).

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As **ED**, run Agent basic over the API. | ED sees the row in Run History (author ED). |
| 2 | As **ADM**, open the same Run History. | ADM sees ED's row (project admins see private run rows). |
| 3 | As **ADM**, run Agent basic over the API. As ED, open Run History. | ED does **not** see ADM's row. `GET …/conversation/{id}` of ADM's row as ED → 400 / 404. |
| 4 | As **VW**, run Agent basic over the API. | **Record**: allowed (viewers hold `predict.post` by default); VW sees only their own row. |
| 5 | Send `user_input` of 6000 characters. | The stored input in the row is cut to **4000** characters; the answer is complete. |
| 6 | Send a `user_input` with a token-like secret (e.g. `ghp_…`, 36 characters). | The stored input shows `[REDACTED:credentials]` instead of the secret. |
| 7 | As **ADM**, run Agent Artifact over the API with a prompt that calls `create_file`. | The API answers "Your organization requires approval before running the sensitive action …"; the row waits with an approval card. |
| 8 | As **ADM**, open the row in Run History. | Status **Awaiting approval** (DEV 2026-11-30: "Success" — #7814). **Authorize** / **Block** are **enabled** for ADM, the caller (DEV 2026-11-30: disabled — #7798). Authorize: the tool runs once, and the answer is written to the row. |
| 9 | Repeat step 7. As **ED**, send the resume (`continue_predict` with the row's conversation UUID and message id, `hitl_action: approve`). | **403**; the run keeps waiting; the tool does not run. (DEV 2026-11-30: 200 and the tool ran as ADM — **#7808**.) |

---

## Expected Final State

No user read or resumed another user's private API run.

---

## Pass/Fail Criteria

**Pass:**
- Rows are visible to the caller and admins only, the input is redacted and capped, and only the caller resumes a paused run.

**Fail:**
- Another member sees or resumes a private row, or the stored input holds a secret or is uncapped.

## Teardown

Delete `qa-7610*.txt` from bucket `qa-sch`.
