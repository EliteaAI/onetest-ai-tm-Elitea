---
id: ELITEA-5587
title: "Clone run creates a linked copy with the same files and config, and the original is unchanged"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:run-history, issue:7367]
requirements: [7367]
---
# ELITEA-5587: Clone run creates a linked copy with the same files and config, and the original is unchanged

**Module:** Questionnaire (Run history) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7367 · **AC:** AC2, AC4

**Objective:** Verify Clone run and Clone and review questions.

**Coverage:**
- The clone is a new run "Copy of ..." linked to the original
- Same input files, config version and reviewed question list
- Clone run skips the review; Clone and review questions stops in review
- The clone syncs the sources again and answers all questions again (no answer copied)
- The original's status, results and Excel do not change

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a small questionnaire (e.g. TD-38 or any 5-10 question Excel) with a config C, started by the editor on a known day

## Test Data

| Field | Value |
|-------|-------|
| Run | R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Note R's status, duration, results and the time of its Excel. | - |
| 2 | Click Clone and review questions. | A new run Copy of R opens; it shows it was cloned from R; same file and config version; it stops in Review questions with R's question list. |
| 3 | Cancel the clone (or Confirm it if you want the full check). | Cancelled; if confirmed it answers all questions again. |
| 4 | Click Clone run on R. | A new linked run that goes straight to answering without review; cancel it. |
| 5 | Open R again. | Status, results and Excel exactly as noted. |

## Expected Final State

Runs can be repeated without touching the record of the original.

## Pass/Fail Criteria

**Pass:**
- Linked clones with the same inputs; original unchanged

**Fail:**
- Clone not linked or with other files or config
- Original changed
