---
id: ELITEA-5684
title: "On a gold set, the AI reviewer flags wrong answers that the simple checks missed"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:ai-reviewer, issue:7375]
requirements: [7375]
---
# ELITEA-5684: On a gold set, the AI reviewer flags wrong answers that the simple checks missed

**Module:** Questionnaire (AI reviewer) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7375 · **AC:** AC3

**Objective:** Verify the value of the reviewer by comparing evaluations of the same questions with the switch off and on.

**Coverage:**
- Gold set evaluation (Evaluation menu, admin) of two runs of the same questions and config, switch off and on
- Comparison of the two evaluations
- Wrong answers with no flag without the reviewer are flagged Weak evidence with it

## Preconditions

- Logged in to {{base_url}} as a project admin for the Settings steps (Settings are admin-only); a project editor can run and review
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A project admin
- A config with a small policy document
- A gold set with approved answers for a question file that includes some hard questions

## Test Data

| Field | Value |
|-------|-------|
| Gold set | 10-20 questions with approved answers |

Use small synthetic policy documents and a context with made-up facts, so every expected verdict is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With the AI reviewer switch off, run the question file and evaluate the run against the gold set. | Evaluation with the flag rate and, if chosen, AI judge grades. |
| 2 | Turn the switch on, run the same file with the same config version and evaluate it against the same gold set. | A second evaluation; answers now have AI reviewer verdicts. |
| 3 | Compare the two evaluations and check the wrong answers of the second run. | Some wrong answers that had no flag without the reviewer carry Weak evidence; note how many correct answers were flagged too. |
| 4 | Turn the switch off again. | Saved; the switch is off. |

## Expected Final State

The reviewer adds flags on wrong answers that the simple checks missed.

## Pass/Fail Criteria

**Pass:**
- At least one missed wrong answer is flagged, or there is no wrong unflagged answer to find (record this)

**Fail:**
- Wrong unflagged answers exist and the reviewer calls all of them Supported
