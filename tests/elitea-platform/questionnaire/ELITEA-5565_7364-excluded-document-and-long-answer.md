---
id: ELITEA-5565
title: "An excluded document never stays in an answer, and an over-long answer is flagged"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-flags, issue:7364]
requirements: [7364]
---
# ELITEA-5565: An excluded document never stays in an answer, and an over-long answer is flagged

**Module:** Questionnaire (Answer checks and flags) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7364 · **AC:** –

**Objective:** Verify the excluded_document guard and the long_answer flag against the answer length.

**Coverage:**
- Excluded document removed from the references, flag excluded_document (high), Issues line "Excluded document removed: <name>"
- Answer length short = 2 sentences, standard = 3, detailed = 5
- More sentences → flag long_answer (low), also on a Not found note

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
| Questions | F-4 patching (its best document is excluded); F-7 "List every step of the incident handling process ..." |

See `test-data/questionnaire-answer-flags/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open F-4. | No reference to the patch management document; answered from another document or Not found. |
| 2 | Open F-7 and count the sentences. | ≤ 2 sentences with no flag, or more with the flag Long answer. |
| 3 | Change the config Answer length to detailed in a copy and re-run F-7 (optional). | Up to 5 sentences without the flag. |

## Expected Final State

Exclusions hold and long answers are visible.

## Pass/Fail Criteria

**Pass:**
- Excluded document never cited
- long_answer exactly when over the limit

**Fail:**
- Excluded document in references
- Too many sentences with no flag
