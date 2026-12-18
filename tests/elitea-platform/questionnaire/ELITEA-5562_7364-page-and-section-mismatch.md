---
id: ELITEA-5562
title: "A cited page or section that the evidence does not carry is flagged Page mismatch"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-flags, issue:7364]
requirements: [7364]
---
# ELITEA-5562: A cited page or section that the evidence does not carry is flagged Page mismatch

**Module:** Questionnaire (Answer checks and flags) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7364 · **AC:** AC2

**Objective:** Verify the page and section numbers written in an answer are checked against the cited references.

**Coverage:**
- Page cited in the text must be one of the reference pages; a range matches when it contains one
- Section cited must equal the section number of a reference (exact: 4.2.1 is not 4.2)
- "12 pages" and pages of the questionnaire itself are not citations
- Flag page_mismatch, priority high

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
| Question | F-2 "On which page and in which section are the logging tools described?" |
| Also | F-1, F-3 |

See `test-data/questionnaire-answer-flags/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open F-2 and compare the page and section in the text with the reference. | Page equals a reference page → no mismatch for the page. |
| 2 | If the text names a section different from the reference section (e.g. 4.3 vs reference 4.2), check the flags. | Flag Page mismatch, priority high. |
| 3 | Open an answer whose page and section both match its reference. | No Page mismatch flag. |

## Expected Final State

Wrong page or section numbers are caught before export.

## Pass/Fail Criteria

**Pass:**
- Mismatch flagged; matching citations not flagged

**Fail:**
- A page not among the reference pages without a flag
- Flag on a citation that matches
