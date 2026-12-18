---
id: ELITEA-5566
title: "Each answer has a review priority, and the list can be sorted and filtered by it"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-flags, issue:7364]
requirements: [7364]
---
# ELITEA-5566: Each answer has a review priority, and the list can be sorted and filtered by it

**Module:** Questionnaire (Answer checks and flags) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7364 · **AC:** User story

**Objective:** Verify review_priority and the priority order of the answers list.

**Coverage:**
- Levels: high = no_reference, reference_not_found, page_mismatch, excluded_document, context_only; medium = negative_wording, additional_source, reworded, audience_both_sides, weak_evidence, policy_changed_since_approval; low = all others (too_many_references, long_answer, ...)
- Highest level of the answer's flags; no flag → no level
- Sort by priority: high, medium, low, then answers with no flag
- Filter by priority and by flag
- Old runs get the level too (computed when read)

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-answer-flags/README.md`
- A small uploaded-files source (primary) with about 10 security and HR policy PDFs with numbered sections (see the test-data README), one of them about patch management; an additional Jira source with issues about deploying Elitea in a Kubernetes playground
- Config **QA-Flags**: that primary source, then the additional Jira source; exclusion: the patch management document; Max references 1; Answer length short
- A finished run of `TD-34_answer_flags.xlsx` with config QA-Flags (Confirm in review with no change)

## Test Data

| Field | Value |
|-------|-------|
| Run | TD-34 with QA-Flags (expected: some high, one medium, some without flags) |

See `test-data/questionnaire-answer-flags/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the run answers and sort by priority. | High rows first, then medium, then low, then rows with no flag. |
| 2 | Filter by priority High. | Only answers with a high flag. |
| 3 | Filter by flag Additional source. | Only F-5. |
| 4 | Open an older run. | Priorities shown as well. |

## Expected Final State

Reviewers start with the riskiest answers.

## Pass/Fail Criteria

**Pass:**
- Levels and order as listed

**Fail:**
- A medium answer above a high one
- Wrong level for a flag
