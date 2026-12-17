---
id: ELITEA-5517
title: "Evidence request list: each request is a question with its evidence id"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5517: Evidence request list: each request is a question with its evidence id

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 Section 3

**Objective:** Verify an audit evidence list (index column, EVD id, request, evidence, status, comments) as .xlsx. (.xls and .csv are out of scope.)

**Coverage:**
- Request statements ("Please provide…") count as questions
- Client number = EVD id, not the index 1-8
- Multi-line cells
- Pre-filled evidence/status/comments not read as questions

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-21_evidence_requests.xlsx` (8 requests EVD0001001 … EVD0001008) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the file to review. | 8 questions numbered EVD0001001 … EVD0001008 with the request texts. |
| 2 | Check that comments and evidence links are not questions. | Only the 8 requests are counted. |

## Expected Final State

Evidence lists are standard inputs.

## Pass/Fail Criteria

**Pass:**
- 8/8 with EVD ids

**Fail:**
- Index number used as the client number
- Comments counted
