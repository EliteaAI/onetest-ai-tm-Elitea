---
id: ELITEA-5681
title: "Open items behave as before, and confidential content does not reach other users through runs or the library"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:confidential-access, issue:7374]
requirements: [7374]
---
# ELITEA-5681: Open items behave as before, and confidential content does not reach other users through runs or the library

**Module:** Questionnaire (Confidential access) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7374 · **AC:** AC4

**Objective:** Verify that open items are unchanged and that confidential content stays hidden in derived results.

**Coverage:**
- Open configs, contexts and runs: every project member sees and uses them as before; card Every member of the project can open it
- A confidential context added to an open config: other users see it as restricted (no name, no text); their save of the config keeps it
- A run on that config started by a non-member must not show the context text in answers or the Excel export (known issue, see the story comment of 2026-12-22)
- A confidential run cannot be saved to the answer library; library entries of a run that turns confidential are hidden

## Preconditions

- Logged in to {{base_url}} as a project editor or admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Open config O, confidential context X of user A (no members), user B
- A finished run R of B

## Test Data

| Field | Value |
|-------|-------|
| Question | a question answered only by the fact in X, e.g. "What is the client code name?" |

All items are throwaway test objects; the context text is a made-up fact, so a leak is easy to spot.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As B open O and an open run. | Opens as before; card says every member can open it. |
| 2 | As A add X to the overall contexts of O. | Saved. |
| 3 | As B open O and save it with another change. | X shows as restricted, no name or text; after the save X is still in O. |
| 4 | As B run O with the question. | The answer does not contain the fact of X (Not found or answered from documents), also in the Excel export. |
| 5 | As B make R confidential and try Save to library on it. | Refused: a confidential run cannot be saved to the library. |

## Expected Final State

Open items work as in Phase 1, and confidential content never shows to users without access.

## Pass/Fail Criteria

**Pass:**
- Open items unchanged; no confidential text in B's run

**Fail:**
- B's answer or export contains the text of X
- A confidential run is saved to the library
