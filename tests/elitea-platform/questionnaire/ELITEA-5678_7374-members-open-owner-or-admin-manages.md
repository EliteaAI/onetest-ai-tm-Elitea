---
id: ELITEA-5678
title: "Members open a confidential item, but only the owner or a project admin changes its access"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:confidential-access, issue:7374]
requirements: [7374]
---
# ELITEA-5678: Members open a confidential item, but only the owner or a project admin changes its access

**Module:** Questionnaire (Confidential access) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7374 · **AC:** AC1

**Objective:** Verify the member list and who may change it.

**Coverage:**
- The member picker lists the project members by name
- A member opens the item and sees who has access (read-only card)
- A member cannot change the access (refused)
- The owner and a project admin change it
- A user who is not a project member cannot be added
- Turning Confidential off opens the item to everyone again

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Confidential config C of user A from ELITEA-5677
- User B (editor) and a project admin D

## Test Data

| Field | Value |
|-------|-------|
| Members | B |

All items are throwaway test objects; the context text is a made-up fact, so a leak is easy to spot.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As A add B to the members of C and save. | The card lists B. |
| 2 | As B open C. | C opens; the card reads Confidential, only the owner and 1 member, with B's name; no Save access. |
| 3 | As B try to change the access (API PUT access). | Refused: only the owner or a project admin can change the access. |
| 4 | Add a user id that is not in the project (API). | Refused: not project members. |
| 5 | As D (admin, not a member) remove B and save; then turn Confidential off. | Saved both times; after off every member sees C. |

## Expected Final State

Access is changed only by the owner or an admin, and only to project members.

## Pass/Fail Criteria

**Pass:**
- Card, refusals and changes as described

**Fail:**
- A member changes the access
- An outsider is added
