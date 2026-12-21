---
id: ELITEA-5618
title: "Not found has a short reason; a non-English question is searched in English"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answering, issue:7363]
requirements: [7363]
---
# ELITEA-5618: Not found has a short reason; a non-English question is searched in English

**Module:** Questionnaire (Answering) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7363 · **AC:** §3.1 / §3.4

**Objective:** Verify the Not found status and the translation for the search.

**Coverage:**
- Nothing relevant → Not found, short reason, 0 references
- Hungarian question → English queries, English evidence
- Statuses: Answered = stated directly; Suggested = partly or indirectly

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
| Questions | A-7 (CCTV on the Moon); A-8 (Hungarian: incident handling) |

See `test-data/questionnaire-answering/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open A-7. | Not found with a short reason; 0 references. |
| 2 | Open A-8 queries and answer. | English queries (e.g. "information security incident management procedure"); answered in English from the incident-handling document. |
| 3 | Compare A-1 (Suggested) with A-2 (Answered). | A-1's cited text covers the requirement only indirectly; A-2's states it directly. |

## Expected Final State

Users see why a question has no answer.

## Pass/Fail Criteria

**Pass:**
- Reason shown; English search for A-8

**Fail:**
- Not found with no reason
- Hungarian queries only
