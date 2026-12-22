---
id: ELITEA-5686
title: "The reviewer cost is shown apart from the run cost, and the Excel export carries the Weak evidence flag"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:ai-reviewer, issue:7375]
requirements: [7375]
---
# ELITEA-5686: The reviewer cost is shown apart from the run cost, and the Excel export carries the Weak evidence flag

**Module:** Questionnaire (AI reviewer) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7375 · **AC:** Cost and export

**Objective:** Verify how the reviewer cost and result appear on the run page and in the export.

**Coverage:**
- Run page: Reviewer cost as its own line
- Excel Summary: Reviewer tokens in, Reviewer tokens out and estimated cost amount
- The reviewer cost is not counted in the run cost limit
- Excel: Flags column has weak_evidence; Summary counts Flag: Weak evidence
- Run page: the flag counts of the run include Weak evidence
- In this version the Answers sheet has no verdict, reason or better wording columns; they are on the run page only

## Preconditions

- Logged in to {{base_url}} as a project admin for the Settings steps (Settings are admin-only); a project editor can run and review
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A finished run made with the AI reviewer on that has at least one Weak evidence answer (ELITEA-5683)

## Test Data

| Field | Value |
|-------|-------|
| Export | the Excel export of the run |

Use small synthetic policy documents and a context with made-up facts, so every expected verdict is known.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the run page. | Reviewer cost is shown apart from the run cost; Weak evidence is counted in the flags of the run. |
| 2 | Compare the run cost with the reviewer cost. | The reviewer amount and tokens are not part of the run cost or its limit. |
| 3 | Download the Excel export and open Summary. | Rows for Reviewer tokens in, out and estimated cost amount, and Flag: Weak evidence with the right count. |
| 4 | Open the Answers sheet. | The Flags column has weak_evidence on the flagged answers. |

## Expected Final State

The reviewer spend is visible on its own, and flagged answers can be found in Excel.

## Pass/Fail Criteria

**Pass:**
- Cost lines, flag and count as described

**Fail:**
- The reviewer cost is added to the run cost or counts against its limit
- A flagged answer has no flag in Excel
