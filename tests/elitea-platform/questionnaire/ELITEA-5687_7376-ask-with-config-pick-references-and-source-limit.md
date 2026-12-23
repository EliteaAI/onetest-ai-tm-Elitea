---
id: ELITEA-5687
title: "In Chat, pick a config, ask a question and get an answer with references from that config's sources only"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:chat, issue:7376]
requirements: [7376, 7710]
---
# ELITEA-5687: In Chat, pick a config, ask a question and get an answer with references from that config's sources only

**Module:** Questionnaire (Chat) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7376 · **Task:** EliteaAI/elitea_issues#7710 · **AC:** AC1

**Objective:** Verify a single question in the chat: config pick, answer with status and references, and the source limit of the picked config.

**Coverage:**
- Chat tab, and Ask in chat on the Configs list and on a config
- Config picker; the chat pins the latest version of the picked config
- Progress text with Cancel while the answer is on its way
- Answer with a status (Answered, Suggested or Not found), flags and at most the config's max references, each with page or section, source and excerpt
- The chat list shows the title, config, version and date; no run is created
- API: POST chat/sessions {config_id}, POST chat/sessions/<id>/messages (202), GET chat/sessions/<id>

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (viewers have no chat)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- Config A and config B, each with its own synced source (index OK)
- The source of B holds a document that answers the same question as the source of A, with a different fact

## Test Data

| Field | Value |
|-------|-------|
| Source of config A | a security logging policy document |
| Source of config B | a log retention policy document with a different retention period |
| Question | one both sources can answer, e.g. How long are security logs kept? |

Use small synthetic policy documents with made-up facts, so every expected result is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Chat and look at the start page without picking a config. | The Config list reads Choose a config, the hint Choose a config first. is shown and Send is disabled. |
| 2 | Pick config A, type the question and press Send. | The progress text Searching the sources with Cancel is shown, then the answer with a status. The chat appears in the chat list with config A and its version. |
| 3 | Check the References of the answer. | Not more than the config's max references; each has a document name, page or section where the document has one, Source and an excerpt that states the fact. All are documents of config A. |
| 4 | Click New chat, pick config B and ask the same question. | The answer and references come from the source of B only; no document of A is cited. |
| 5 | Open Configs and click Ask in chat on config A. | The chat start page opens with config A already picked. |
| 6 | Open Runs. | The chat questions created no run. |

## Expected Final State

Each chat answers from the sources of its own config only.

## Pass/Fail Criteria

**Pass:**
- An answer with references in both chats
- Each chat cites only its own config's sources

**Fail:**
- A reference from a source that is not in the picked config
- An Answered answer without a reference
- A run is created by asking in chat
