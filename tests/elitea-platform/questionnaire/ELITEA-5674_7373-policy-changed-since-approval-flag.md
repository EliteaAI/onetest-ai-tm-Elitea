---
id: ELITEA-5674
title: "A library answer whose policy document changed after approval is flagged Policy changed since approval"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-library, issue:7373]
requirements: [7373]
---
# ELITEA-5674: A library answer whose policy document changed after approval is flagged Policy changed since approval

**Module:** Questionnaire (Answer library) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7373 · **AC:** AC3

**Objective:** Verify that changed policies are flagged on reused answers.

**Coverage:**
- The entry keeps the version of each referenced document at approval
- The document is replaced in the source and the source is synced (new version)
- A reused answer that cites it gets the flag Policy changed since approval (medium) on the run page and in the Excel Flags column
- An answer that cites only unchanged documents gets no flag
- Editing and saving the entry takes the current versions; the next run has no flag
- A referenced document removed from the source also flags the answer

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Throwaway source S with documents D1 and D2
- Library entries E-D1 (cites D1) and E-D2 (cites D2) approved before the change
- Config C with Answer library Library first, then search

## Test Data

| Field | Value |
|-------|-------|
| D1 v2 | the same document with one fact changed, e.g. a retention period |

The policy documents are small synthetic files made for the test, so every expected answer is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Replace D1 with D1 v2 in S and sync the source. | The sync reports 1 changed. |
| 2 | Run the questions of E-D1 and E-D2. | Both From library; E-D1 shows Policy changed since approval, E-D2 has no flag. |
| 3 | Export the run. | Flags column holds policy_changed_since_approval for E-D1 only. |
| 4 | Open Library, edit E-D1 (update the answer to the new fact) and save. | Approved by is the editor; the reference version is the current one. |
| 5 | Run the question of E-D1 again. | From library, no flag. |

## Expected Final State

A reused answer never hides that its policy changed since it was approved.

## Pass/Fail Criteria

**Pass:**
- Flags as described

**Fail:**
- No flag after the document changed
- A flag on an answer whose documents did not change
- The flag stays after the edit
