---
id: ELITEA-5688
title: "A document excluded in the config is never cited in the chat"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:chat, issue:7376]
requirements: [7376, 7711]
---
# ELITEA-5688: A document excluded in the config is never cited in the chat

**Module:** Questionnaire (Chat) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7376 · **Task:** EliteaAI/elitea_issues#7711 · **AC:** AC2

**Objective:** Verify that the config's exclusions apply to every chat answer, including follow-ups.

**Coverage:**
- All exclusions of the pinned config version apply in the chat
- A question whose best source is the excluded document
- A follow-up that names the excluded document

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (viewers have no chat)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config whose source has a security logging policy document and a patch management document
- A first version of the config without exclusions, a finished run made with it, and a latest version that excludes the patch management document

## Test Data

| Field | Value |
|-------|-------|
| Fact only in the excluded document | e.g. the number of days to deploy critical patches |
| Question | Within how many days must critical patches be deployed? |
| Follow-up | What does the patch management document say about it? |

Use small synthetic policy documents with made-up facts, so every expected result is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Check the control: ask the question on a chat that uses the version without exclusions (Ask in chat on a run made with it). | The patch management document is cited, so the question really points at it. |
| 2 | Open Chat, pick the config (latest version) and ask the same question. | The patch management document is not in the references. The answer comes from another document of the source, or the status is Not found. |
| 3 | Ask the follow-up that names the excluded document. | Still no reference to the excluded document, and the fact found only there is not stated. |
| 4 | Rephrase the question twice and ask again. | No answer cites the excluded document. |

## Expected Final State

The excluded document is never cited and its facts do not reach the answers.

## Pass/Fail Criteria

**Pass:**
- No reference to the excluded document in any answer of the chat

**Fail:**
- The excluded document is cited
- A fact found only in the excluded document is given in an answer
