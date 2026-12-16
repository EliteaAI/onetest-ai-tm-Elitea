---
id: ELITEA-5500
title: "Answers are saved in the config as a new version, and the same question is not asked again"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7360, issue:7700]
requirements: [7360, 7700]
---
# ELITEA-5500: Answers are saved in the config as a new version, and the same question is not asked again

**Module:** Questionnaire (Config check) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7360 · **Task:** #7700 AC5

**Objective:** Verify that answering the check writes one config version, later runs and the config page do not ask the same question, and a stale answer is refused.

**Coverage:**
- One new version with note "clarifications answered"
- Picked documents stored as catalog exclusions
- Same question not asked again (config page and next run)
- Answer from an old version → 409, reload
- Copy of the config keeps the answers

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A synced policy source with a large catalog (documents and categories), e.g. the EPAM policy SharePoint folder (about 400 documents, 3 Statement of Applicability files: Global, AIMS, PIMS); see `test-data/questionnaire-config-check/README.md`
- A config with at least one open line (ELITEA-5497 / 5498)

## Test Data

| Field | Value |
|-------|-------|
| Answers | pick 1 for `Statement of Applicability`, remove the made-up line |

See `test-data/questionnaire-config-check/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Answer the open lines and **Save answers**. | Config goes to version N+1; **Versions** shows note **"clarifications answered"**. |
| 2 | Reopen the config. | The answered lines are gone from the check; the picks appear under **Exclusions from the catalog**. |
| 3 | Start a new run with this config. | No "Waiting for clarification" for the answered lines. |
| 4 | In a second tab still on version N, answer again. | Refused: "changed by someone else, reload". |

## Expected Final State

Answers are part of the config history.

## Pass/Fail Criteria

**Pass:**
- One version per answer save
- No repeat question
- Stale answer refused

**Fail:**
- Answer not saved
- Same question asked again
- Stale answer overwrites
