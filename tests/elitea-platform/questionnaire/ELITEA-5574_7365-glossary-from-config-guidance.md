---
id: ELITEA-5574
title: "The config guidance glossary is used in the translation"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:translation, issue:7365]
requirements: [7365]
---
# ELITEA-5574: The config guidance glossary is used in the translation

**Module:** Questionnaire (Translation) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7365 · **AC:** –

**Objective:** Verify the translator follows terms given in the config guidance.

**Coverage:**
- Guidance text is sent to the translation as a glossary
- Made-up target terms prove the glossary was used
- English answers unchanged

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-translation/README.md`
- An uploaded-files source (primary) with about 10 English security and HR policy PDFs (logging and monitoring, background checks, access to systems, physical security, ...)
- Config **QA-Translation-Glossary**: a copy of QA-Translation with this guidance: `Translation glossary (Hungarian): translate "security event" as "QA-esemény"; translate "background check" as "QA-átvilágítás"; translate "account lockout" as "QA-zárolás".`

## Test Data

| Field | Value |
|-------|-------|
| File | TD-36 (Hungarian) |
| Terms | QA-esemény, QA-átvilágítás, QA-zárolás |

See `test-data/questionnaire-translation/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run TD-36 with QA-Translation-Glossary and Confirm the review. | The run finishes. |
| 2 | Open the Hungarian answers of H-1, H-2 and H-3. | They use QA-esemény, QA-átvilágítás and QA-zárolás. |
| 3 | Open the English answers. | No glossary terms in English. |

## Expected Final State

Client or company terminology can be enforced in the translation.

## Pass/Fail Criteria

**Pass:**
- The glossary terms are used

**Fail:**
- Usual Hungarian terms instead of the glossary terms
