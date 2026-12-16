---
id: ELITEA-5493
title: "Source order by drag and drop, arrows and keyboard; the primary source always stays first"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7359, issue:7697]
requirements: [7359, 7697]
---
# ELITEA-5493: Source order by drag and drop, arrows and keyboard; the primary source always stays first

**Module:** Questionnaire (Configs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7359 · **Task:** #7697 AC6

**Objective:** Verify that the user can order sources and that no additional source can move above a primary source.

**Coverage:**
- Drag and drop
- Up/down arrows (first up and last down disabled)
- Keyboard (Tab + Enter/Space on arrows, focus kept)
- Primary stays above additional
- Order saved in a version

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test project has at least 3 synced sources (one can be primary) and 2 contexts; see `test-data/questionnaire-configs/README.md`
- A config with 3 sources, 1 primary and 2 additional

## Test Data

| Field | Value |
|-------|-------|
| Sources | P = primary, A1, A2 = additional |

See `test-data/questionnaire-configs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In **Order of sources**, drag A2 above A1, **Save**. | Order P, A2, A1 saved in a new version. |
| 2 | Use the arrows to move A1 up. | A1 moves above A2; the **up** arrow of the first row and **down** of the last row are disabled. |
| 3 | Try to move an additional source above P (arrow and drag). | Not possible: P stays first (arrow disabled / drop refused). |
| 4 | With the keyboard only, Tab to an arrow and press Enter/Space. | The row moves; focus stays on the moved row's arrow; the order status is announced. |
| 5 | Open the version list and compare. | Compare shows "Same items in another order" for sources. |

## Expected Final State

Order is saved per version and primary sources lead.

## Pass/Fail Criteria

**Pass:**
- Drag, arrows and keyboard work
- Primary always first
- Order saved

**Fail:**
- Additional source above primary
- Order lost after save
- Keyboard path does not work
