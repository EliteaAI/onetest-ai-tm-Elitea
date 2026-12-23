---
id: ELITEA-5689
title: "A Hungarian question is answered in Hungarian and English, an English question in English only"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:chat, issue:7376]
requirements: [7376, 7711]
---
# ELITEA-5689: A Hungarian question is answered in Hungarian and English, an English question in English only

**Module:** Questionnaire (Chat) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7376 · **Task:** EliteaAI/elitea_issues#7711 · **AC:** AC3

**Objective:** Verify that the answer language follows the language of each question.

**Coverage:**
- The language of each question is detected
- A non-English question: English answer plus the text in its language
- An English question: no second language
- API: translation_language, answer_local and answer_en on the answer message

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (viewers have no chat)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A config with a small security logging policy document in English as source

## Test Data

| Field | Value |
|-------|-------|
| English question | How are security events logged and monitored? |
| Hungarian question | Hogyan naplózzák és figyelik a biztonsági eseményeket? |

Use small synthetic policy documents with made-up facts, so every expected result is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Pick the config and ask the Hungarian question. | The answer is shown in English and, under the label Hungarian, in Hungarian. Both say the same and the references are shown. |
| 2 | In the same chat ask the English question. | The answer is in English only; there is no Hungarian text. |
| 3 | Ask a Hungarian question that the sources cannot answer. | Status Not found, with the reason in English and in Hungarian. |
| 4 | Read the chat with GET chat/sessions/<id> (optional). | Hungarian answers have translation_language hu and answer_local; the English answer has no translation fields. |

## Expected Final State

Each answer is in the language of its question, plus English when that is not English.

## Pass/Fail Criteria

**Pass:**
- Both languages for Hungarian questions, English only for the English one

**Fail:**
- A Hungarian question is answered in one language only
- An English question gets a second language
- The two texts contradict each other or Translation failed is shown
