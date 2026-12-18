---
id: ELITEA-5569
title: "The questionnaire language is detected and can be changed in review before answering"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:translation, issue:7365]
requirements: [7365]
---
# ELITEA-5569: The questionnaire language is detected and can be changed in review before answering

**Module:** Questionnaire (Translation) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7365 · **AC:** AC3

**Objective:** Verify the run language comes from the questions and that a reviewer can change it before Confirm.

**Coverage:**
- Hungarian and Czech files are detected as Hungarian and Czech
- Review shows the language in "Answer language"
- A change in review is logged and used after Confirm
- A viewer cannot change it

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-translation/README.md`
- An uploaded-files source (primary) with about 10 English security and HR policy PDFs (logging and monitoring, background checks, access to systems, physical security, ...)
- Config **QA-Translation**: that primary source; default settings (source language English)

## Test Data

| Field | Value |
|-------|-------|
| Files | TD-36 (Hungarian), TD-37 (Czech) |
| New language | German |

See `test-data/questionnaire-translation/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run of TD-36 and wait for Review questions. | Answer language: Hungarian. |
| 2 | Start a run of TD-37 and wait for Review questions. | Answer language: Czech. |
| 3 | In the TD-36 run pick German in Answer language. | The picker shows German; the run history logs "language changed from hu to de"; the run language stays Hungarian until Confirm. |
| 4 | As a viewer, try to change the language of the same run. | Not allowed (no picker, or the request is refused with 403). |
| 5 | Cancel the TD-36 run that was changed to German. | Run cancelled, no answering cost. |

## Expected Final State

Each run answers in the language of its questionnaire unless a reviewer chose another.

## Pass/Fail Criteria

**Pass:**
- Both languages detected; change in review logged; viewer blocked

**Fail:**
- Wrong or unknown language for a clear Hungarian/Czech file
- The change is lost or applied without a log entry
