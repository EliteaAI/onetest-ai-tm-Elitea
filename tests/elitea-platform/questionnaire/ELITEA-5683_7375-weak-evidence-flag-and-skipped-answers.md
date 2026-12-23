---
id: ELITEA-5683
title: "Weakly supported answers are flagged Weak evidence, and answers without excerpts, library and Not found answers are handled as designed"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:ai-reviewer, issue:7375]
requirements: [7375]
---
# ELITEA-5683: Weakly supported answers are flagged Weak evidence, and answers without excerpts, library and Not found answers are handled as designed

**Module:** Questionnaire (AI reviewer) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7375 · **AC:** AC2

**Objective:** Verify what the reviewer does with weak evidence and which answers it does not send to the model.

**Coverage:**
- Partly supported or Not supported: flag Weak evidence, medium priority
- Not supported and Answered: the answer becomes Suggested, the text is kept, and the reason goes into the not-found reason when that is empty
- An answer without excerpts (context only): Not supported, No evidence excerpts to check., without a model call
- Better wording is shown when the reviewer gives one; it is advice and is not applied
- Library answers and Not found answers are not reviewed

## Preconditions

- Logged in to {{base_url}} as a project admin for the Settings steps (Settings are admin-only); a project editor can run and review
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- The AI reviewer switch is on (project admin)
- A config with a small policy document, the answer library turned on with one saved answer
- A context with made-up facts that the document does not contain

## Test Data

| Field | Value |
|-------|-------|
| Context fact 1 | a claim the document only partly covers, e.g. visitors sign in and are escorted at all times |
| Context fact 2 | a fact found nowhere in the document, e.g. an encryption standard |
| Other questions | one already in the library, one with no answer anywhere |

Use small synthetic policy documents and a context with made-up facts, so every expected verdict is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run with questions on both context facts, the library question and the unanswerable question. | The run finishes. |
| 2 | Open the answer that is only partly backed by its excerpts. | Partly supported with a reason, and Better wording when given; flag Weak evidence (medium priority); the answer text is not changed. |
| 3 | Open the context-only answer. | Not supported, reason No evidence excerpts to check.; flags context_only and Weak evidence; no model call is spent on it. |
| 4 | Open an answer that cites a document about another subject (e.g. a question on account lockout answered from a passwordless-login excerpt), which the answering step marked Answered. | Not supported with a reason such as "The excerpt discusses … not account lockout thresholds."; status Suggested, the text is kept, and the reason is in the not-found reason. |
| 5 | Open the library answer and the Not found answer. | Neither has an AI reviewer section or a Weak evidence flag from the reviewer. |

## Expected Final State

Weak answers stand out for the human reviewer and keep their text.

## Pass/Fail Criteria

**Pass:**
- Flags, statuses and skipped answers as described

**Fail:**
- A Partly or Not supported answer has no Weak evidence flag
- A Not supported answer stays Answered
- The answer text is replaced
- A library or Not found answer is reviewed
