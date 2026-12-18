---
id: ELITEA-5571
title: "References and document names stay the same in both languages"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:translation, issue:7365]
requirements: [7365]
---
# ELITEA-5571: References and document names stay the same in both languages

**Module:** Questionnaire (Translation) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7365 · **AC:** AC2

**Objective:** Verify translation never changes evidence: one reference list, document names unchanged in the local text.

**Coverage:**
- One reference list per answer, used for both languages
- A document name in the English answer appears unchanged in the local answer
- A changed name fails the row: flag Translation failed, English kept (covered by unit tests; hard to force live)

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-translation/README.md`
- An uploaded-files source (primary) with about 10 English security and HR policy PDFs (logging and monitoring, background checks, access to systems, physical security, ...)
- Config **QA-Translation**: that primary source; default settings (source language English)
- A finished run of `TD-36_translation_hu.xlsx` (Hungarian) with config QA-Translation (Confirm in review with no change)

## Test Data

| Field | Value |
|-------|-------|
| Example | "Background Check Screening Policy", "Security Logging and Monitoring" |

See `test-data/questionnaire-translation/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open H-1 and H-2 of the Hungarian run. | The same references for English and Hungarian. |
| 2 | Find each document name of the English answer in the Hungarian answer. | Every name is unchanged (not translated). |
| 3 | Filter the results by the flag Translation failed. | No answer, or each such answer keeps its English text only. |

## Expected Final State

Evidence is identical whatever the answer language.

## Pass/Fail Criteria

**Pass:**
- Names and references unchanged

**Fail:**
- A translated or changed document name
- References differ between languages
