---
id: ELITEA-5677
title: "A confidential config, context or run is hidden from project members who are not on its access list"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:confidential-access, issue:7374]
requirements: [7374]
---
# ELITEA-5677: A confidential config, context or run is hidden from project members who are not on its access list

**Module:** Questionnaire (Confidential access) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7374 · **AC:** AC1

**Objective:** Verify that a non-member can neither see nor download a confidential item.

**Coverage:**
- Access card on the config, context and run page: Confidential switch, member list, Save access
- Lists and search leave the item out for a non-member
- Opening its link: the item does not exist (not found), the same as a missing item
- No answers, Excel export, uploaded file download, copy, clone or new run from it
- A project admin who is not a member sees the name only, marked Restricted, and cannot open the content
- The owner and the members open it as before

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- User A (owner, editor or admin) and user B (editor) of the same project, B not an admin
- Throwaway config C, context X and a finished run R of A

## Test Data

| Field | Value |
|-------|-------|
| Context X text | a made-up fact, e.g. "the client code name is HERON-TEST" |

All items are throwaway test objects; the context text is a made-up fact, so a leak is easy to spot.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As A open C, turn on Confidential with no members and click Save access; do the same for X and R. | Each card shows Confidential; only A is allowed. |
| 2 | As B open Configs, Contexts and Runs and search the names. | C, X and R are not listed. |
| 3 | As B open the links of C, X and R (and the Excel download link of R). | Not found / This run does not exist; nothing downloads. |
| 4 | As B start a new run with C (API or a saved link). | Refused as an unknown config. |
| 5 | As a project admin who is not a member open the lists and R. | The names show as Restricted; opening R shows nothing of its content. |
| 6 | As A open C, X and R. | Everything opens as before. |

## Expected Final State

Only the owner and the chosen members see a confidential item.

## Pass/Fail Criteria

**Pass:**
- Hidden, not found and admin name-only as described

**Fail:**
- B sees or downloads any content of C, X or R
- An admin non-member reads the content
