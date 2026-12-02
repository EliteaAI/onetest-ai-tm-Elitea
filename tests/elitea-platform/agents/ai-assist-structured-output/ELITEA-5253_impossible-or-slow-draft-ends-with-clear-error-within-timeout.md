---
id: ELITEA-5253
title: "AI-assist structured output — a draft that can't be completed ends with a clear 422 or timeout within the time budget"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
size: M
tags: [r-2.0.9, enhancement:7679, eng:ai, eng:backend, feat:agents, enhancement, feat:ai-providers]
requirements: ["EliteaAI/elitea_issues#7679"]
---

# ELITEA-5253: AI-assist structured output — a draft that can't be completed ends with a clear 422 or timeout within the time budget

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify that the retry loop is bounded: a cut-off answer returns today's 422 body after the attempts run out, and a very large request ends within the endpoint timeout. Neither case hangs or returns a broken 200 (AC-7).

**Coverage:**
- Cut-off answer (`max_tokens` too small): 422 with `error` and `parse_error` / `details`
- Large output on slow models: 200 or a clean timeout at about 60 s
- UI message on 422 (AC-10, informational)

## Preconditions
- Logged in to `{{base_url}}` as a user with the **Editor** role
- Found on STAGE2 (2026-12-02): the large request times out (504 at about 60.6 s) for Sonnet high, DIAL Opus and GPT-6.1. This is the 60 s endpoint timeout, not a parse failure. Record the results; a pre-fix baseline is not available
- No UI PR was linked to #7679, so step 6 may still show the generic message. If it does, report it against AC-10, not as a regression

## Test Data
| Field | Value |
|-------|-------|
| Endpoint | `POST {{base_url}}/api/v2/elitea_core/generate_application_draft/prompt_lib/{project_id}` |
| Cut-off body | `{"user_description": "A Business value calculator agent that estimates ROI of IT initiatives", "llm_settings": {"model_name": "<model>", "max_tokens": 64}}` |
| Large body | `{"user_description": "A very detailed enterprise procurement assistant covering vendor onboarding, RFP drafting, contract review, compliance (GDPR, SOX), spend analytics, approval workflows and escalation rules. Write long, exhaustive instructions with every section fully elaborated.", "llm_settings": {"model_name": "<model>"}}` |
| Models | Claude Sonnet 5.5; Sonnet 5.5 + `reasoning_effort: high`; GPT-6 luna |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Send the cut-off body with Claude Sonnet | HTTP 422 (not 500, not 200) within 60 s |
| 2 | Inspect the 422 body | It has `error` (truncation or unparseable message) and `parse_error` or `details` |
| 3 | Send the cut-off body with GPT-6 luna, and also to `generate_skill_draft` | The same 422 shape |
| 4 | Send the same body without `max_tokens` | HTTP 200 with a valid draft |
| 5 | Send the large body 3 times per model and record status and latency | Each is a 200 with a complete draft, or a timeout response; none takes longer than about 65 s |
| 6 | In the UI, run **Build with AI** with max tokens = 64 in the model settings | An error shows, and the prompt stays in the input. Note whether the backend text or the generic message is shown |

## Expected Final State
Failures are bounded and informative; normal requests still succeed.

## Teardown
- Restore the model settings in the UI

## Pass/Fail Criteria

**Pass:**
- A 422 with diagnostic fields for the cut-off; no request past about 65 s; no broken 200

**Fail:**
- A 500, a hang, or a 200 with an empty or truncated draft
