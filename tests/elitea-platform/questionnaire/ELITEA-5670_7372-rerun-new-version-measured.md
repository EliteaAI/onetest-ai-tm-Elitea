---
id: ELITEA-5670
title: "Re-running the corrected questions with the new config version is measured against the reviewed answers"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:config-proposals, issue:7372]
requirements: [7372]
---
# ELITEA-5670: Re-running the corrected questions with the new config version is measured against the reviewed answers

**Module:** Questionnaire (Improve config) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7372 · **AC:** AC4

**Objective:** Verify that the effect of the accepted proposals can be measured.

**Coverage:**
- Re-run of the corrected questions with the latest config version
- The reviewed export as a gold set (Answers sheet, columns by the export layout)
- Evaluation of the original run and the re-run against that gold set, then compare
- Each corrected question: grade before and after
- A run of a config with an accepted exclusion does not stop for a clarification (known issue #8059)

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- The run R, the edited export E1 and the config C with accepted proposals (ELITEA-5669)
- Project admin for Evaluation

## Test Data

| Field | Value |
|-------|-------|
| Gold mapping | sheet Answers, header row 1, number A, group B, question D, answer E, documents F, pages G, comment M, not found = "not found" |
| Expected | the corrected questions are answered closer to E1; when the model answers the same, the comparison shows no change for them |

The reviewed files are edited copies of the app's own export of one finished run, so every change is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | On R select the corrected questions and Re-run with the latest config version, then Start. | The re-run finishes with the new version; it does not wait for a clarification. |
| 2 | Load E1 as a gold set with the gold mapping. | The gold set has the questions of R. |
| 3 | Evaluate R and the re-run against it with the judge, and compare. | The comparison shows each corrected question as better, worse or same. |

## Expected Final State

The value of an accepted proposal is visible in numbers.

## Pass/Fail Criteria

**Pass:**
- Re-run and comparison as described; no clarification stop

**Fail:**
- The re-run uses the old version
- The run stops on an accepted exclusion
