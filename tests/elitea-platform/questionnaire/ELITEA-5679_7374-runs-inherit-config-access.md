---
id: ELITEA-5679
title: "Runs, copies and clones of a confidential config or run are confidential with the same members"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:confidential-access, issue:7374]
requirements: [7374]
---
# ELITEA-5679: Runs, copies and clones of a confidential config or run are confidential with the same members

**Module:** Questionnaire (Confidential access) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7374 · **AC:** AC2

**Objective:** Verify that access is inherited.

**Coverage:**
- A run created from a confidential config is confidential; its starter is the owner; the config owner and members are members
- A config or context copy keeps the flag and members; the source owner becomes a member
- A clone and a re-run of a confidential run keep its access
- The access is copied when the item is made: a member added to the config later does not get older runs

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Confidential config C of user A with member B (ELITEA-5678)
- A run R1 of C made by A before B was added (optional)

## Test Data

| Field | Value |
|-------|-------|
| Questions | a 1-2 question file |

All items are throwaway test objects; the context text is a made-up fact, so a leak is easy to spot.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As B create a run R2 from C. | R2 is Confidential, owner B, member A. |
| 2 | As A clone R2 or re-run one of its questions. | The new run is Confidential with the same people. |
| 3 | As B copy C. | The copy is Confidential, owner B, member A. |
| 4 | As B open R1 (made before B was added). | Not found: R1 kept its own access. |

## Expected Final State

Nothing made from a confidential item is open to more people than the item.

## Pass/Fail Criteria

**Pass:**
- Inherited access as described

**Fail:**
- A run or copy of C is open to everyone
- A member added later reads older runs without being added to them
