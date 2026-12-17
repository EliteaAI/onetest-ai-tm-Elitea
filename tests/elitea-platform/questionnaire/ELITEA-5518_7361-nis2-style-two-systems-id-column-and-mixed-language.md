---
id: ELITEA-5518
title: "NIS2-style workbook with one tab per system: requirement ids from column D, section rows and intro skipped"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7361, issue:7686]
requirements: [7361, 7686]
---
# ELITEA-5518: NIS2-style workbook with one tab per system: requirement ids from column D, section rows and intro skipped

**Module:** Questionnaire (Extraction) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7361 · **Task:** #7686 AC1

**Objective:** Verify a Brind-like layout: help tab, 11 columns, section rows, merged 'Requirement text' intro, requirement id in D, section number in C, evaluation dropdown, EN and HU tabs.

**Coverage:**
- Help tab (Hungarian instructions) gives no questions
- Client number = id in D (K91.001_P[1]), not the section number in C
- Merged intro cell is file context, not a question
- Evaluation pre-filled (Completed / Megvalósult) not read
- Mixed EN/HU file: one language is detected and can be changed

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A config with at least one synced knowledge source (any); extraction does not depend on the sources. Test files: see `test-data/questionnaire-extraction/README.md`

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-22_nis2_style_two_systems.xlsx` (SYS-A English 7, SYS-B Hungarian 5 = 12) |

See `test-data/questionnaire-extraction/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run the file to review. | 12 questions with the ids from column D and the texts from column E. |
| 2 | Check the help tab and section rows. | Not counted; listed as skipped. |
| 3 | Check the group and context of a SYS-B question. | Group = tab or section; context = the section title or the requirement intro. |
| 4 | Check the language. | One language shown; it can be changed in review. |

## Expected Final State

A NIS2 workbook per system is extracted without mapping.

## Pass/Fail Criteria

**Pass:**
- 12/12 ids and texts
- Help tab and sections skipped

**Fail:**
- Section number used as the id
- Intro text counted as a question
