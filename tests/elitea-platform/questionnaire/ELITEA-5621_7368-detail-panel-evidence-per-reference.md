---
id: ELITEA-5621
title: "The answer detail panel shows the full answer and the evidence excerpt of each reference"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:results-rerun, issue:7368]
requirements: [7368]
---
# ELITEA-5621: The answer detail panel shows the full answer and the evidence excerpt of each reference

**Module:** Questionnaire (Results and re-run) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7368 · **AC:** AC2

**Objective:** Verify the read-only detail panel of a result row.

**Coverage:**
- Question (original and English), status, full answer
- Flags with review priority, AI review when stored, search step, area
- Each reference on its own: name (link when the source has one), page and section, source, excerpt
- A reference with no excerpt says so
- Document, Confluence and Jira references
- No answer editing in the app

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run R of a questionnaire (e.g. TD-38, 30 questions) with config C, with Answered, Suggested and Not found answers and several flags
- Answers with references from a document source and from a Confluence or Jira source

## Test Data

| Field | Value |
|-------|-------|
| Run | R |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click a row with document references. | The panel opens with the full answer and each reference with page / section, source and excerpt. |
| 2 | Compare the excerpt with the document page. | The excerpt is text of that page. |
| 3 | Open a row with a Jira or Confluence reference and click its name. | The excerpt is shown; the link opens the issue or page. |
| 4 | Look for an edit field for the answer. | None; only feedback labels (when enabled). |

## Expected Final State

A reviewer sees why an answer was given without leaving the app.

## Pass/Fail Criteria

**Pass:**
- Every reference shows its excerpt

**Fail:**
- A reference without excerpt or location
- The answer can be edited in the app
