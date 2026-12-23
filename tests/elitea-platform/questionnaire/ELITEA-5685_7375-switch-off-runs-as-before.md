---
id: ELITEA-5685
title: "With the AI reviewer off, runs work as before, and the switch is taken when the run starts"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:ai-reviewer, issue:7375]
requirements: [7375]
---
# ELITEA-5685: With the AI reviewer off, runs work as before, and the switch is taken when the run starts

**Module:** Questionnaire (AI reviewer) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7375 · **AC:** AC4

**Objective:** Verify that off means no change, and that a running run keeps the setting it started with.

**Coverage:**
- Off: no AI review, no Weak evidence flag from the reviewer, no reviewer cost
- Off: the recorded versions of the run do not list the reviewer prompt and model
- The switch is recorded at Start; changing it later does not affect a running run
- Runs from before the feature count as off

## Preconditions

- Logged in to {{base_url}} as a project admin for the Settings steps (Settings are admin-only); a project editor can run and review
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A project admin
- A config with a small policy document and a context with made-up facts

## Test Data

| Field | Value |
|-------|-------|
| Questions | the same 3-5 question file for both runs |

Use small synthetic policy documents and a context with made-up facts, so every expected verdict is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With the switch off, start a run and let it finish. | The run finishes as before. |
| 2 | Check the answers, the flags, the cost and the recorded versions. | No AI reviewer section, no Weak evidence flag from the reviewer, no Reviewer cost, no reviewer prompt or model in the versions. |
| 3 | Turn the switch on, start a second run, and turn the switch off while it is still answering. | Saved; the run continues. |
| 4 | Open the second run when it has finished. | Its answers have AI reviewer verdicts, Reviewer cost is shown and the versions list the reviewer. |

## Expected Final State

Each run follows the switch as it was at Start.

## Pass/Fail Criteria

**Pass:**
- Both runs as described

**Fail:**
- A run started with the switch off has any reviewer result or cost
- A change during a run changes that run
