---
id: ELITEA-5626
title: "An editor marks an answer correct or wrong and each reference right or wrong, with a comment"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-feedback, issue:7667]
requirements: [7667]
---
# ELITEA-5626: An editor marks an answer correct or wrong and each reference right or wrong, with a comment

**Module:** Questionnaire (Answer feedback) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7667 · **AC:** AC1

**Objective:** Verify giving, changing and removing feedback in the answer detail panel.

**Coverage:**
- Answer label Correct / Wrong and, for each reference, Right / Wrong
- An optional plain-text comment (up to 2,000 characters) with a label
- Saved labels show who gave them (You / the user) and the comment
- A new label replaces the user's own; Remove deletes it
- Table row shows the labels of the row
- The answer, its status and references never change

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Feedback is on for the app (default). A finished run R of a questionnaire (e.g. TD-38, 30 questions) with config C, with Answered, Suggested and Not found answers and several flags
- An answer with two or more references

## Test Data

| Field | Value |
|-------|-------|
| Run | R |
| Comment | e.g. "Policy says 90 days, not 30" |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a row of R with two references. | The panel shows Correct / Wrong for the answer and Right / Wrong under each reference. |
| 2 | Choose Wrong for the answer, type the comment and Save. | The panel shows Wrong (You) with the comment and a Remove button. |
| 3 | Mark the first reference Right and the second Wrong. | Each reference shows its own label. |
| 4 | Change the answer label to Correct. | Only one answer label of yours is kept: Correct. |
| 5 | Close the panel and look at the row. | The row shows the labels (e.g. Answer: Correct 1 · Reference: Right 1 · Reference: Wrong 1). |
| 6 | Compare the answer text, status and references with before. | Unchanged. |
| 7 | Remove each of your labels. | The labels are gone; the counts go back. |

## Expected Final State

Reviewers record what is right or wrong without changing the answers.

## Pass/Fail Criteria

**Pass:**
- Labels and comment saved, changed and removed; answer unchanged

**Fail:**
- A label is lost or doubled
- The answer changes
- A comment is saved without a label
