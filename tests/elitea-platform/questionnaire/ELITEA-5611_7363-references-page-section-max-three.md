---
id: ELITEA-5611
title: "Answered and Suggested answers have 1-3 references with the page or section"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answering, issue:7363]
requirements: [7363]
---
# ELITEA-5611: Answered and Suggested answers have 1-3 references with the page or section

**Module:** Questionnaire (Answering) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7363 · **AC:** AC1

**Objective:** Verify every Answered or Suggested answer cites 1 to 3 references to items of the run's sources, each with a location.

**Coverage:**
- 1..3 references (config Max references 3)
- Document: name + page and section number/title
- Jira: issue key and summary + link
- Confluence: page title (+ section) + link
- References are rebuilt from the chunk, never from the model's memory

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
| Questions | A-1, A-2, A-3, A-5, A-8 of TD-32 |

See `test-data/questionnaire-answering/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the answers of A-2 (physical access) and A-3 (logging). | Answered; 1-3 references; each shows the document name, page and section. |
| 2 | Open every other Answered or Suggested answer. | Each has 1-3 references with a page or section. |
| 3 | Open A-6 (Jira). | References show the issue key and summary with a link. |
| 4 | Download Excel. | The same references are in the rows. |

## Expected Final State

Every answer points to where the evidence is.

## Pass/Fail Criteria

**Pass:**
- Every Answered/Suggested answer has 1-3 located references

**Fail:**
- An answer without a reference
- More than 3 documents
- A reference without page or section
