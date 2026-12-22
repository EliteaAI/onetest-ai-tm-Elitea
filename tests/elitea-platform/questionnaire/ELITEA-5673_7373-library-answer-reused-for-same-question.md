---
id: ELITEA-5673
title: "A new run reuses the library answer for the same or nearly the same question and marks it From library"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-library, issue:7373]
requirements: [7373]
---
# ELITEA-5673: A new run reuses the library answer for the same or nearly the same question and marks it From library

**Module:** Questionnaire (Answer library) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7373 · **AC:** AC2

**Objective:** Verify that matching library answers are reused and labelled.

**Coverage:**
- Config setting Answer library: Off, Library first, then search, Search first, library when nothing is found
- Library first: a question with the same words (case, punctuation, small extra words) gets the library answer without a document search
- The answer is Suggested, marked From library on the run page and in the Excel Search step column, with the entry's references
- A question about another subject that shares some words is not matched
- A reworded question with the same meaning may not match and is answered by search (word overlap match)
- Search first, library when nothing is found: the library is used only when the search finds no answer
- Off: the library is never used

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Library entries from ELITEA-5672, e.g. "How long are security logs retained?"
- Config C

## Test Data

| Field | Value |
|-------|-------|
| Questionnaire Q2 | Q2-1 the same question as an entry; Q2-2 the same with other case and punctuation; Q2-3 "How long are backups retained?"; Q2-4 "Where are security logs stored?"; Q2-5 the same meaning in other words |

The policy documents are small synthetic files made for the test, so every expected answer is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Set Answer library of C to Library first, then search and run Q2. | Q2-1 and Q2-2: Suggested, From library, the entry's answer and references. |
| 2 | Check Q2-3 and Q2-4. | Answered by the document search, not with the logs entry. |
| 3 | Check Q2-5. | From library or answered by search; note which (no wrong entry is reused). |
| 4 | Export the run to Excel. | Search step From library for Q2-1 and Q2-2. |
| 5 | Set Search first, library when nothing is found and run Q2-1 plus a question that no document answers and that has no entry. | Q2-1 is answered by search; the other is Not found. |
| 6 | Set Off and run Q2-1. | Answered by search; no From library. |

## Expected Final State

Approved answers are reused only for matching questions and are clearly labelled.

## Pass/Fail Criteria

**Pass:**
- Matches and labels as described

**Fail:**
- A different question gets a library answer
- A library answer is not marked From library
- The library is used while Off
