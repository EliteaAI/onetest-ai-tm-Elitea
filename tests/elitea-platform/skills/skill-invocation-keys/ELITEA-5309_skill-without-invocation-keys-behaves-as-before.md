---
id: ELITEA-5309
title: "Verify skill without invocation keys is listed in ~ menu and used by the agent on its own"
priority: high
type: regression
module: skill-invocation-keys
status: draft
execution_type: manual
tags: [feat:skills, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7184]
---

## Preconditions

- User is logged in to `{{base_url}}`
- Skill `plain-demo` exists with no `disable-model-invocation` / `user-invocable` keys in its frontmatter
- A test agent exists with `plain-demo` attached

## Test Data

| Field | Value |
|-------|-------|
| Skill | `plain-demo` — description "Use for greeting questions", body "PLAIN RULE: say PLAIN-TOKEN" |
| Prompt | `Greet me` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new chat with the test agent | Agent chat opens |
| 2 | Type `~` in the chat input | `~` menu opens; `plain-demo` is listed |
| 3 | Close the menu, clear the input, send `Greet me` | Agent answers |
| 4 | Check the reply | Reply contains `PLAIN-TOKEN` (agent loaded the skill on its own) |

## Expected Final State

- Skills without either key keep the pre-change behaviour; no edit or re-save was needed

## Pass/Fail Criteria

**Pass:**
- `plain-demo` is in the `~` menu and the agent uses it autonomously

**Fail:**
- `plain-demo` missing from the `~` menu, or the agent never uses it

> Note: autonomous use depends on the LLM. If step 4 fails, rephrase the prompt once before marking Fail.
