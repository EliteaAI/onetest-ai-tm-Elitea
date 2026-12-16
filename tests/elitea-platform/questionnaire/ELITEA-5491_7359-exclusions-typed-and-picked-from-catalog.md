---
id: ELITEA-5491
title: "Exclusions typed as text and picked from the source catalog are saved in a new version"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7359, issue:7697]
requirements: [7359, 7697]
---
# ELITEA-5491: Exclusions typed as text and picked from the source catalog are saved in a new version

**Module:** Questionnaire (Configs) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7359 · **Task:** #7697 AC5

**Objective:** Verify both ways to add exclusions and how the app checks a typed line against the catalog.

**Coverage:**
- Text exclusion matching one document (clear)
- Text exclusion matching several (choose)
- Text exclusion matching nothing (none)
- Catalog pick (document and category)
- Remove a catalog exclusion
- Open item stops the run at Waiting for clarification

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test project has at least 3 synced sources (one can be primary) and 2 contexts; see `test-data/questionnaire-configs/README.md`
- A config with a source whose catalog has documents and categories

## Test Data

| Field | Value |
|-------|-------|
| Text lines | a real document title (e.g. `Communication framework`), a common word (e.g. `policy`), a made-up title (`Zebra Unicorn Policy 9999`) |
| Catalog | one document and one category of the source |

See `test-data/questionnaire-configs/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Type the 3 text lines in **Exclusions, one per line**, **Save**. | New version. **Check of the exclusions**: the real title shows → its document; the common word asks to choose; the made-up line says "No document matches this line" ("1 line needs an answer" or more). |
| 2 | In **Exclusions from the catalog**, pick a source in **Catalog of**, add one document and one category, **Save**. | New version lists both catalog exclusions with their names. |
| 3 | Remove the catalog document with its remove button, **Save**. | New version without it; the previous version still lists it. |
| 4 | Start a run while a line is still open. | After the sync the run goes to **Waiting for clarification** ("N exclusions of the config need an answer"); Continue is off until answered. |
| 5 | Answer the open lines (remove the line / write it again / pick), **Save answers**, Continue. | New config version; the run continues. |

## Expected Final State

Typed and catalog exclusions are saved per version; open lines are asked before answering.

## Pass/Fail Criteria

**Pass:**
- Both kinds saved
- Check outcomes shown per line
- Run waits for open lines

**Fail:**
- Catalog pick not saved
- Made-up line accepted with no question
- Run answers with open lines
