---
id: ELITEA-5517
title: "Evidence request list (.xlsx and .csv): each request is a question with its evidence id"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5517: Evidence request list (.xlsx and .csv): each request is a question with its evidence id

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 Section 3

**Objective:** Verify an audit evidence list (index column, EVD id, request, evidence, status, comments) as .xlsx and as .csv.

**Coverage:**
- Request statements ("Please provide…") count as questions
- Client number = EVD id, not the index 1-8
- Multi-line quoted cells
- Pre-filled evidence/status/comments not read as questions
- .csv accepted (listed in the story) or refused with a clear message

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| Files | `TD-21_evidence_requests.xlsx`, `TD-21_evidence_requests.csv` (UTF-8 with BOM, 8 requests EVD0001001 … EVD0001008) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the .xlsx to review. | 8 questions numbered EVD0001001 … EVD0001008 with the request texts. |
| 2 | Check that comments and evidence links are not questions. | Only the 8 requests are counted. |
| 3 | Start a run with the .csv. | Same 8 questions, or (until .csv is supported) a clear message naming the supported types; no silent failure. |

## Expected Final State

Evidence lists are standard inputs.

## Pass/Fail Criteria

**Pass:**
- 8/8 with EVD ids
- .csv handled or clearly refused

**Fail:**
- Index number used as the client number
- Comments counted
- .csv run fails without a message
