---
id: ELITEA-5675
title: "Library entries can be searched, edited and deleted, and invalid edits are refused"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answer-library, issue:7373]
requirements: [7373]
---
# ELITEA-5675: Library entries can be searched, edited and deleted, and invalid edits are refused

**Module:** Questionnaire (Answer library) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7373 · **AC:** AC4

**Objective:** Verify the Library page.

**Coverage:**
- Search by any words of the question or answer, case-insensitive; no match shows none
- Paging of the list
- Edit question, answer and references; the editor becomes the approver
- Refused edits: empty answer, no reference, more than 10 references, a document that is not in the entry's sources
- Delete (admin): the entry is gone and no longer reused
- A gold set can be saved to the library by an admin; an entry with the same question is replaced

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Library entries from ELITEA-5672
- A project admin
- A gold set G that shares one question with the entries (optional)

## Test Data

| Field | Value |
|-------|-------|
| Search | a word in one answer only, e.g. "retained"; the same in upper case; "zzzz" |

The policy documents are small synthetic files made for the test, so every expected answer is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Library and search the word. | Only the entries that contain it; the same for upper case; zzzz shows none. |
| 2 | Edit an entry: clear the answer and save. | Refused with a message; the entry is unchanged. |
| 3 | Remove every reference and save. | Refused: an entry needs 1 to 10 documents. |
| 4 | Change the answer and save. | Saved; Approved by is you, with today's date. |
| 5 | As admin delete the entry and run its question with Library first, then search. | The entry is gone; the question is answered by search. |
| 6 | As admin save G to the library (optional). | Saved and updated counts; the shared question now holds the answer of G. |

## Expected Final State

The library can be kept up to date, and only valid entries are stored.

## Pass/Fail Criteria

**Pass:**
- Search, edit, delete and refusals as described

**Fail:**
- An invalid edit is saved
- A deleted entry is still reused
