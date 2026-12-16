---
id: ELITEA-5492
title: "Documents excluded by text, by catalog document or by category are never cited in answers"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7359, issue:7697]
requirements: [7359, 7697]
---
# ELITEA-5492: Documents excluded by text, by catalog document or by category are never cited in answers

**Module:** Questionnaire (Configs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7359 · **Task:** #7697 AC5

**Objective:** Verify that exclusions really change the answers.

**Coverage:**
- Text exclusion (resolved)
- Catalog document exclusion
- Catalog category exclusion
- Same question before and after

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test project has at least 3 synced sources (one can be primary) and 2 contexts; see `test-data/questionnaire-configs/README.md`
- A source where one document clearly answers the test question (e.g. Jira issue CRM-4 for "communication framework")

## Test Data

| Field | Value |
|-------|-------|
| Question | a question answered by that one document |
| Exclusion | that document (text, then catalog), then its category |

See `test-data/questionnaire-configs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the question with **no** exclusion. | The answer cites the document. |
| 2 | Exclude the document by text (resolved to it), rerun. | The document is **not** cited; another document or a Suggested/no-source answer is given. |
| 3 | Replace with the catalog pick of the same document, rerun. | Not cited. |
| 4 | Replace with a catalog category that holds the document, rerun. | No document of that category is cited. |

## Expected Final State

Excluded documents never show in references.

## Pass/Fail Criteria

**Pass:**
- Excluded document never cited in any of the 3 ways

**Fail:**
- Excluded document or category cited
