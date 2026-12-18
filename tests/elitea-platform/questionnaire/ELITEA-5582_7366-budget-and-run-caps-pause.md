---
id: ELITEA-5582
title: "A used-up budget or an admin run cap pauses the run with a clear message, and Resume works after it is raised"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:long-runs, issue:7366]
requirements: [7366]
---
# ELITEA-5582: A used-up budget or an admin run cap pauses the run with a clear message, and Resume works after it is raised

**Module:** Questionnaire (Long runs) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7366 · **AC:** AC6

**Objective:** Verify the limit pauses.

**Coverage:**
- Project budget used up → Paused "Project budget used up"
- Personal limit used up → Paused "Your personal limit used up"
- Admin cap: maximum questions per run or maximum estimated amount → Paused (run limit) before more model calls
- After the limit or cap is raised, Resume answers only the questions left

## Preconditions

- Logged in to {{base_url}} as a project editor (the user who starts the run)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-long-runs/README.md`
- An uploaded-files source with about 10 English security and HR policy PDFs, and a config **QA-Long** that uses it with default settings (3 questions per call, 4 parallel calls)
- Project admin rights (settings and budgets)

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-38_long_run_30q.xlsx` (30 questions) |
| Cap | maximum estimated amount 0.05 (USD) or maximum questions 10 |

See `test-data/questionnaire-long-runs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As admin set the maximum questions per run to 10, then start TD-38 (30 questions). | The run pauses before answering with a run-limit message. |
| 2 | Raise the cap to 0 (no cap) and press Resume. | The run answers and finishes. |
| 3 | Set the maximum estimated amount to a small value, run TD-38 again. | It pauses with a run-limit message once the estimate passes it. |
| 4 | If possible, use up a small project or personal budget. | Paused with the named limit. |
| 5 | Reset all caps. | Defaults restored. |

## Expected Final State

Costs stay inside the limits and runs can continue.

## Pass/Fail Criteria

**Pass:**
- Pauses with the right reason; Resume works

**Fail:**
- The run goes over the cap
- Failed instead of Paused
- Unclear reason
