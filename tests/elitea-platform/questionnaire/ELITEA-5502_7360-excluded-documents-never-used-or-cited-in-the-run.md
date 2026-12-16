---
id: ELITEA-5502
title: "Excluded documents are never used or cited in that run"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7360, issue:7701]
requirements: [7360, 7701]
---
# ELITEA-5502: Excluded documents are never used or cited in that run

**Module:** Questionnaire (Config check) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7360 · **Task:** #7701 AC7

**Objective:** Verify that a document resolved by the check is left out of retrieval and references for the run.

**Coverage:**
- Baseline run without exclusion cites the document
- Same question with the document excluded (answer of the check) → not cited
- Category exclusion → no document of it cited
- Sheet-limited exclusion only applies to that sheet

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A synced policy source with a large catalog (documents and categories), e.g. the EPAM policy SharePoint folder (about 400 documents, 3 Statement of Applicability files: Global, AIMS, PIMS); see `test-data/questionnaire-config-check/README.md`
- A question for which one policy is clearly the best source (e.g. AI acceptable use → EPAM_AcceptableUseOfAIPolicy)

## Test Data

| Field | Value |
|-------|-------|
| Question file | `1q_policy_ai.xlsx` (sheet Security) |
| Exclusion | the AI policy (picked in the check), then category `AI Compliance` |

See `test-data/questionnaire-config-check/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the question with no exclusion. | The answer cites the AI policy. |
| 2 | Exclude the AI policy (via the check answer), run again. | The AI policy is not in the references or quotes; another document or a Suggested answer is given. |
| 3 | Exclude the category of the policy, run again. | No document of that category is cited. |
| 4 | Limit the exclusion to sheet `General`, run the `Security` question again. | The policy may be cited again (limit applies to another sheet). |

## Expected Final State

Excluded documents never appear in a run's answers.

## Pass/Fail Criteria

**Pass:**
- Excluded document never cited
- Baseline proves it would be cited

**Fail:**
- Excluded document or category cited
- Sheet limit ignored
