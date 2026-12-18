---
id: ELITEA-5564
title: "The reference limit holds, and an additional-source answer is flagged"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-flags, issue:7364]
requirements: [7364]
---
# ELITEA-5564: The reference limit holds, and an additional-source answer is flagged

**Module:** Questionnaire (Answer checks and flags) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7364 · **AC:** –

**Objective:** Verify max_references counts documents and the additional_source flag.

**Coverage:**
- One reference = one document with its pages
- More documents than Max references → the first N kept, flag too_many_references (low)
- A kept reference from the additional step → flag additional_source (medium)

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
| Questions | F-1 broad question over several policies; F-5 "How is Elitea deployed in the Kubernetes playground?" |

See `test-data/questionnaire-answer-flags/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open F-1. | References from 1 document only (Max references 1); if the model cited more, the flag Too many references. |
| 2 | Open F-5. | Search step additional_sources; reference from the Jira source; flag Additional source; priority medium. |

## Expected Final State

The reviewer sees answers from outside the primary sources.

## Pass/Fail Criteria

**Pass:**
- ≤ Max references documents; additional_source on F-5

**Fail:**
- More documents than the limit
- Additional-source answer with no flag
