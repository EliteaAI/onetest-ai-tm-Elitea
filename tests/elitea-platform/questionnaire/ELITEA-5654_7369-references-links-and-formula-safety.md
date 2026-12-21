---
id: ELITEA-5654
title: "References are aligned per document, URLs are plain text on Answers, and no cell becomes a formula"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:excel-export, issue:7369]
requirements: [7369]
---
# ELITEA-5654: References are aligned per document, URLs are plain text on Answers, and no cell becomes a formula

**Module:** Questionnaire (Excel export) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7369 · **AC:** AC4

**Objective:** Verify the reference cells, the Links sheet and formula safety.

**Coverage:**
- References: document names (with the Document ID when known) separated by " ;; "
- Page / Section, Owner (approver) and Approval date have one entry per reference in the same order; Jira has no page
- No hyperlinks on Answers; the Links sheet lists each document with a clickable http(s) URL
- Text from the questionnaire or the answer that starts with =, +, -, @ stays text (a leading apostrophe); #N/A stays text

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with a document source and a Jira or Confluence source
- A small questionnaire whose question texts start with =HYPERLINK("http://example.com","click"), +1, -2, @SUM(A1:A2) and #N/A

## Test Data

| Field | Value |
|-------|-------|
| File | 6 questions with formula-like starts (e.g. TD-41) |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the questionnaire and download the Excel. | - |
| 2 | Open the Answers sheet in Excel. | The question texts show as typed; no cell computes or shows a formula result; nothing is clickable. |
| 3 | Read a row with several references. | Names joined by ;; and the pages / sections, owner and date entries in the same order. |
| 4 | Open the Links sheet. | One row per document with page / section and URL; the URLs are clickable. |

## Expected Final State

The file is safe to open and every reference can be found.

## Pass/Fail Criteria

**Pass:**
- No formula cell, no link on Answers, aligned entries

**Fail:**
- A cell becomes a formula
- A hyperlink on Answers
- Entries out of order
