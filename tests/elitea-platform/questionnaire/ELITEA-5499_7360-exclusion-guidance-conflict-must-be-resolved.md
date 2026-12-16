---
id: ELITEA-5499
title: "A conflict between an exclusion and guidance is shown and must be resolved"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7360, issue:7701]
requirements: [7360, 7701]
---
# ELITEA-5499: A conflict between an exclusion and guidance is shown and must be resolved

**Module:** Questionnaire (Config check) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7360 · **Task:** #7701 AC4

**Objective:** Verify that guidance telling the app to use an excluded document is shown as a conflict with the four choices, and the choice is applied.

**Coverage:**
- Conflict text: "Guidance: ... names X, which the exclusion ... leaves out."
- Keep the exclusion and remove the guidance line
- Keep the guidance line and remove the exclusion
- Limit the exclusion / guidance line to one sheet
- Limit of a line that lifts nothing refused
- Other guidance sentences kept

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A synced policy source with a large catalog (documents and categories), e.g. the EPAM policy SharePoint folder (about 400 documents, 3 Statement of Applicability files: Global, AIMS, PIMS); see `test-data/questionnaire-config-check/README.md`
- A config on the policy source

## Test Data

| Field | Value |
|-------|-------|
| Exclusion | `EPAM_AcceptableUseOfAIPolicy.pdf` |
| Guidance | `For AI questions use the Acceptable Use of AI Policy. Answer briefly.` |

See `test-data/questionnaire-config-check/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Save the exclusion and the guidance. | Section shows **"1 conflict needs a choice."** and the conflict text naming the AI policy and the guidance sentence. |
| 2 | Choose **Keep the exclusion and remove the guidance line**, **Save answers**. | New version: guidance is `Answer briefly.`; the exclusion stays; no conflict. |
| 3 | Recreate the conflict and choose **Keep the guidance line and remove the exclusion**. | Exclusion removed; guidance unchanged; no conflict. |
| 4 | Recreate it and choose **Limit the exclusion to one sheet** with sheet `Security`. | The exclusion is saved with the sheet limit; no conflict. |
| 5 | Start a run while a conflict is open. | The run waits for clarification (see ELITEA-5501). |

## Expected Final State

Every conflict is resolved by an explicit choice.

## Pass/Fail Criteria

**Pass:**
- Conflict shown with the right names
- Each choice changes exclusion/guidance as labelled

**Fail:**
- No conflict shown
- A choice changes the wrong item
- Other guidance text lost
