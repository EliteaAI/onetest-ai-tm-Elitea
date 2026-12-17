---
id: ELITEA-5557
title: "Additional sources are used only when the primary sources have no evidence; the step is recorded"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answering, issue:7363]
requirements: [7363]
---
# ELITEA-5557: Additional sources are used only when the primary sources have no evidence; the step is recorded

**Module:** Questionnaire (Answering) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7363 · **AC:** AC5 / AC8

**Objective:** Verify the search steps stop at the first good evidence and the producing step is recorded.

**Coverage:**
- Primary answers record `area_focused` / `primary_focused` / `related_items` / `primary_all`
- A question only the additional source covers records `additional_sources` and flag `additional_source`
- Queries (1-3) and domain recorded on every answer

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-answering/README.md`
- A small uploaded-files source (primary) with about 10 security and HR policy documents (see the test-data README), one of them about patch management; an additional Jira source with issues about deploying Elitea in a Kubernetes playground
- Config **QA-Answering**: that primary source, then the additional Jira source; exclusion: the patch management document; Max references 3
- A finished run of `TD-32_answering_security.xlsx` with config QA-Answering (Confirm in review with no change)

## Test Data

| Field | Value |
|-------|-------|
| Questions | A-6 "How is Elitea deployed in the Kubernetes playground?" (only in Jira); A-1..A-5 (in the policies) |

See `test-data/questionnaire-answering/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open A-6 (API `runs/<id>/answers`: `search_step`, `flags`). | Step `additional_sources`, flag `additional_source`, references from the Jira source. |
| 2 | Open A-1..A-5. | A primary step; no `additional_sources`. |
| 3 | Look at `queries` and `domain` of each answer. | 1-3 English queries and a domain. |

## Expected Final State

Primary sources come first; the trail is kept.

## Pass/Fail Criteria

**Pass:**
- Steps as listed

**Fail:**
- Additional source cited while the primary had evidence
- No step recorded
