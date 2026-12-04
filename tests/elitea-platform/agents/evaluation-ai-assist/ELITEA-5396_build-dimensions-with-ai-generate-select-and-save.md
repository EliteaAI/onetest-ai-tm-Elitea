---
id: ELITEA-5396
title: "Evaluation — Build dimensions with AI: generate drafts, select, review and save to the suite"
priority: high
type: functional
module: evaluation-ai-assist
status: draft
execution_type: manual
size: M
tags: [r-2.0.9, feat:agent_eval, eng:ai, feat:ai-providers]
requirements: ["EliteaAI/elitea_issues#7889"]
---

# ELITEA-5396: Evaluation — Build dimensions with AI: generate drafts, select, review and save to the suite

**Module:** evaluation-ai-assist · **Priority:** high · **Type:** functional

**Objective:** Verify that "+ Dimension" → "Build with AI" on an agent's Evaluate page generates dimension drafts that fit the agent, and that the selected drafts are saved to the suite. Nothing is saved before the user clicks Save.

---

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role
- An agent with instructions exists (for example, a PR risk reviewer agent)
- The project has a default LLM model

## Test Data

| Field | Value |
|-------|-------|
| Prompt | `Focus on accuracy of risk detection and clarity of the summary.` |
| Models to repeat with (smoke) | One shared Anthropic, one shared GPT, one DIAL Anthropic (incl. Claude Haiku 4.5, see #7889), one DIAL GPT model as the project default |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the agent → Evaluate page → click "+ Dimension" | The menu shows "Select from library", "Create manually" and "Build with AI" |
| 2 | Click "Build with AI", enter the prompt (counter shows a 2000-character limit), click "Generate Draft" | "Generating dimension drafts..." is shown, then a list of drafts (usually 5) |
| 3 | Review the list | Each draft has a name related to the agent's task and the prompt; none duplicates an existing dimension name in the project |
| 4 | Open one draft | The review shows the name (max 128), the rubric/instructions, the scale, the target and the AI engine; the fields can be edited |
| 5 | Click "Back to list", select 2 drafts ("2 selected"), click Save | "Saving..." is shown, the modal closes, and the 2 dimensions appear in the suite's dimension section |
| 6 | Reopen Build with AI, generate, then click Cancel | No new dimension is added |
| 7 | Run the evaluation with the saved dimensions | The run finishes and both dimensions have scores |
| 8 | Repeat steps 1–3 with each smoke model as the project default | Drafts are generated for every model; no "LLM returned unparseable output" error |

## Expected Final State

Exactly the selected dimensions are saved to the suite and used in an evaluation run.

## Pass/Fail Criteria

**Pass:**
- Drafts are generated on every model
- Only the selected drafts are saved
- Cancel saves nothing

**Fail:**
- A 422/500 error, duplicate dimensions after a save or retry, or dimensions saved without clicking Save
