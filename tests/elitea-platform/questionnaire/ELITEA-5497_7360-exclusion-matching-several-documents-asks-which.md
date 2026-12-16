---
id: ELITEA-5497
title: "An exclusion that matches several documents, or a weak / typo match, asks which ones to exclude"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7360, issue:7700]
requirements: [7360, 7700]
---
# ELITEA-5497: An exclusion that matches several documents, or a weak / typo match, asks which ones to exclude

**Module:** Questionnaire (Config check) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7360 · **Task:** #7700 AC2

**Objective:** Verify that a line with more than one close document, or only a weak match, is not guessed: the user is asked to pick.

**Coverage:**
- "Statement of Applicability" with Global, AIMS, PIMS
- Exact name that also has close neighbours
- Typo ("Antimony Laundring Policy")
- Up to 10 options, best first
- Pick one or several

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A synced policy source with a large catalog (documents and categories), e.g. the EPAM policy SharePoint folder (about 400 documents, 3 Statement of Applicability files: Global, AIMS, PIMS); see `test-data/questionnaire-config-check/README.md`
- The policy source holds the three Statement of Applicability files (Global, AIMS, PIMS)

## Test Data

| Field | Value |
|-------|-------|
| Lines | `Statement of Applicability`, `Statement of Applicability Global`, `Antimony Laundring Policy` |

See `test-data/questionnaire-config-check/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add the lines, **Save**. | Each line shows **"Which documents does this line mean?"** with checkboxes; `Statement of Applicability` lists Global, AIMS and PIMS; the typo line lists the Anti Money Laundering policy. |
| 2 | Read the summary at the top of the section. | "3 lines need an answer." |
| 3 | For `Statement of Applicability` tick **Global** only; tick the matches of the other lines; **Save answers**. | New version; the lines are replaced by the picked documents; the summary no longer counts them. |

## Expected Final State

Ambiguous lines are answered by the user, not guessed.

## Pass/Fail Criteria

**Pass:**
- Several matches → question with options
- Weak match → question
- Picked documents saved

**Fail:**
- The app picks one of several silently
- Wrong options
- Pick not saved
