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

**Objective:** Verify the value of the reviewer on a gold set: it flags wrong answers that the simple checks miss, and it does not flag most correct answers.

**Coverage:**
- Gold set evaluation (Evaluation menu, admin) of two runs of the same questions and config, switch off and on
- Comparison of the two evaluations
- Wrong answers with no flag without the reviewer are flagged Weak evidence with it
- Precision: how many answers that the judge grades Correct get Weak evidence (a flag on nearly every answer gives the reviewer no guidance)
- Correct answers moved from Answered to Suggested by a Not supported verdict

**Last run (dev, 2026-12-23):** 30 policy questions, library off, gold set with judge. Of 12 answers graded Wrong or Partly correct, the reviewer flagged 11 and the simple checks 9; 2 wrong answers were flagged by the reviewer only. But it also flagged all 13 answers graded Correct (Weak evidence on 28 of 29 reviewed answers), and moved 2 correct answers to Suggested. Step 4 failed on precision; tracked as an enhancement (reviewer sees only short excerpts). Reviewer cost was about 11% of the run cost.

## Preconditions

- Logged in to {{base_url}} as a project admin for the Settings steps (Settings are admin-only); a project editor can run and review
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A project admin
- A config with a small policy document
- A gold set with approved answers for a question file that includes some hard questions

## Test Data

| Field | Value |
|-------|-------|
| Gold set | 20-30 questions with approved answers (judge on), including a few the answering step gets wrong |
| Config | the library off, so every answer comes from the search |

Use small synthetic policy documents and a context with made-up facts, so every expected verdict is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With the AI reviewer switch off, run the question file and evaluate the run against the gold set. | Evaluation with the flag rate and, if chosen, AI judge grades. |
| 2 | Turn the switch on, run the same file with the same config version and evaluate it against the same gold set. | A second evaluation; answers now have AI reviewer verdicts. |
| 3 | List the answers graded Wrong or Partly correct in the second evaluation and check their flags. | Most carry Weak evidence; at least one of them has no other flag (only the reviewer caught it). Record both numbers. |
| 4 | List the answers graded Correct and check their flags and status. | Most have no Weak evidence and keep their status; record how many are flagged and how many moved from Answered to Suggested. |
| 5 | Note the Reviewer cost against the run cost. | Shown apart; record the share. |
| 6 | Turn the switch off again. | Saved; the switch is off. |

## Expected Final State

The reviewer adds flags on wrong answers that the simple checks missed, without flagging most correct answers.

## Pass/Fail Criteria

**Pass:**
- At least one wrong answer that no other check flagged gets Weak evidence (or there is none to find: record this)
- Fewer than half of the answers graded Correct get Weak evidence

**Fail:**
- Wrong unflagged answers exist and the reviewer calls all of them Supported
- Most answers graded Correct get Weak evidence, or correct Answered answers drop to Suggested because the excerpt is short
