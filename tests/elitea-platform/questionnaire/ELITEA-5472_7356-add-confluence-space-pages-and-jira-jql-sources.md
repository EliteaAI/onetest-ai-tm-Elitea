---
id: ELITEA-5472
title: "Add a Confluence space, Confluence pages with and without child pages, and a Jira project with JQL"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7356, issue:7688]
requirements: [7356, 7688]
---
# ELITEA-5472: Add a Confluence space, Confluence pages with and without child pages, and a Jira project with JQL

**Module:** Questionnaire (Sources) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7356 · **Task:** #7688 AC2

**Objective:** Verify the Confluence and Jira source settings and their item counts.

**Coverage:**
- Confluence space
- Pages without children
- Pages with children
- Jira project + JQL filter
- Input checks for JQL and credential

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (the app runs inside ELITEA, so sign-in dialogs can open)
- Confluence and Jira credentials in the project (personal tokens)
- A Confluence page that has child pages (e.g. the space home page)

## Test Data

| Field | Value |
|-------|-------|
| Confluence space | a space key |
| Page | the space home page id |
| Jira | project key + JQL `created >= -365d` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add a Confluence source with the space key; Sync now. | OK; Items = pages of the space (N). |
| 2 | Add a Confluence source with the home page id, **Include child pages off**; Sync now. | Items = 1. |
| 3 | Same page, **Include child pages on**; Sync now. | Items = N (home + all descendants). |
| 4 | Add a Jira source with project only; Sync now. | Items = all project issues (P). |
| 5 | Add a Jira source with the JQL filter; Sync now. | Items < P and equals the JQL result count. |
| 6 | Try JQL with `ORDER BY`. | Refused: "jql must not hold ORDER BY". |
| 7 | Try a JQL that returns no issues, then Sync now. | Clear message "the Jira project and filter have no issues to index". |
| 8 | Try a credential title that does not exist (API). | Refused: "this credential is not available; pick a project or shared Jira credential". |

## Expected Final State

Each scope gives the expected item count; bad input is refused clearly.

## Pass/Fail Criteria

**Pass:**
- Counts match the scope
- Children option changes the count
- Validation messages shown

**Fail:**
- Children option ignored
- JQL ignored
- Silent failure on bad input
