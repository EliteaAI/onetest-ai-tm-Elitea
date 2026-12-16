---
id: ELITEA-5498
title: "An exclusion with no match asks to remove or rephrase it"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7360, issue:7700]
requirements: [7360, 7700]
---
# ELITEA-5498: An exclusion with no match asks to remove or rephrase it

**Module:** Questionnaire (Config check) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7360 · **Task:** #7700 AC3

**Objective:** Verify the no-match path: the user must remove the line or write it again, and a rephrased line is checked again.

**Coverage:**
- Made-up title → "No document matches this line"
- Remove the line
- Write the line again → new check
- Rephrase that still matches nothing asks again

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A synced policy source with a large catalog (documents and categories), e.g. the EPAM policy SharePoint folder (about 400 documents, 3 Statement of Applicability files: Global, AIMS, PIMS); see `test-data/questionnaire-config-check/README.md`
- A config on the policy source

## Test Data

| Field | Value |
|-------|-------|
| Lines | `Zebra Unicorn Policy 9999`, `Unicorn Handbook XYZ` |

See `test-data/questionnaire-config-check/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add both lines, **Save**. | Both show **"No document matches this line. Remove it or write it again."** with **Remove the line** and **Write the line again**. |
| 2 | For the first line tick **Remove the line**; for the second write `EPAM_AntivirusProtectionWIGLO`; **Save answers**. | New version: the first line is gone; the second line is now resolved to the Antivirus document. |
| 3 | Rephrase a line to another made-up text and save. | It is asked again (no match). |

## Expected Final State

No unmatched line stays in the config without the user deciding.

## Pass/Fail Criteria

**Pass:**
- No-match lines are asked
- Remove and rephrase both work
- Rephrased line re-checked

**Fail:**
- Unmatched line accepted silently
- Remove or rephrase not saved
