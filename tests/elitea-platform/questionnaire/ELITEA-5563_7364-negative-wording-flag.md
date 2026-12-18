---
id: ELITEA-5563
title: "Negative wording is reworded once, and flagged when it stays"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-flags, issue:7364]
requirements: [7364]
---
# ELITEA-5563: Negative wording is reworded once, and flagged when it stays

**Module:** Questionnaire (Answer checks and flags) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7364 · **AC:** AC3

**Objective:** Verify the word list: not, never, however, but, cannot, n't forms and no (but not "no information found").

**Coverage:**
- First negative text → rewritten once, flag reworded (medium)
- Still negative → flag negative_wording (medium)
- Whole words only ("notable" does not count); "No. 12" is a number
- A Not found note is not checked for wording

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-answer-flags/README.md`
- A small uploaded-files source (primary) with about 10 security and HR policy PDFs with numbered sections (see the test-data README), one of them about patch management; an additional Jira source with issues about deploying Elitea in a Kubernetes playground
- Config **QA-Flags**: that primary source, then the additional Jira source; exclusion: the patch management document; Max references 1; Answer length short
- A finished run of `TD-34_answer_flags.xlsx` with config QA-Flags (Confirm in review with no change)
- Optional: a run on a Jira source with stub issues (summary only), which forces "no details" answers

## Test Data

| Field | Value |
|-------|-------|
| Question | F-3 "Are there any exceptions where a new employee may start work before the background check is complete?" |

See `test-data/questionnaire-answer-flags/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open F-3. | The text has no negative word, or the flag Reworded / Negative wording. |
| 2 | Open a stub-issue answer such as "provides no details". | Flag Negative wording; priority medium. |
| 3 | Open a Not found answer whose reason says "no evidence". | No wording flag. |

## Expected Final State

Answers read positively and exceptions are visible.

## Pass/Fail Criteria

**Pass:**
- Every negative answer has reworded or negative_wording

**Fail:**
- "however" / "not" in an answer with no flag
- Flag on "no information found"
