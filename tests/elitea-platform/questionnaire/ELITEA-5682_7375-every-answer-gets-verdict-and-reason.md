---
id: ELITEA-5682
title: "With the AI reviewer on, every Answered or Suggested answer gets a verdict and a one-sentence reason"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:ai-reviewer, issue:7375]
requirements: [7375]
---
# ELITEA-5682: With the AI reviewer on, every Answered or Suggested answer gets a verdict and a one-sentence reason

**Module:** Questionnaire (AI reviewer) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7375 · **AC:** AC1

**Objective:** Verify that the reviewer checks each final answer against its evidence when the switch is on.

**Coverage:**
- Settings, Run: the switch AI reviewer checks answers (default off)
- Prompts: AI reviewer; Models: AI reviewer model (empty = same as the answering model)
- A checking stage after answering, before translation
- Each Answered or Suggested answer gets Supported, Partly supported or Not supported and a one-sentence reason
- Answer detail on the run page: AI reviewer section; API: ai_review on each answer

## Preconditions

- Logged in to {{base_url}} as a project admin for the Settings steps (Settings are admin-only); a project editor can run and review
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- The AI reviewer switch is off before the test
- A config with a small retention policy document as source

## Test Data

| Field | Value |
|-------|-------|
| Questions | 3-5 questions the document clearly answers |

Use small synthetic policy documents and a context with made-up facts, so every expected verdict is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In Settings, Run, turn on AI reviewer checks answers and save. | Saved; the switch is on. |
| 2 | Start a run with the config and the question file. | The run goes through a checking stage after answering and finishes. |
| 3 | Open each Answered or Suggested answer on the run page. | The AI reviewer section shows a verdict and a one-sentence reason; answers backed by the document read Supported. |
| 4 | Turn the switch off again in Settings. | Saved; the switch is off. |

## Expected Final State

Every Answered or Suggested answer of the run has an AI review.

## Pass/Fail Criteria

**Pass:**
- Each such answer has a verdict and a reason

**Fail:**
- An Answered or Suggested answer has no verdict or error
- A verdict has no reason
