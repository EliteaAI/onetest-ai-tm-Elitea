---
id: ELITEA-5549
title: "A fact only a context gives is Suggested with context_only; a context is never a reference; the run keeps the texts"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:context-management, issue:7358]
requirements: [7358]
---
# ELITEA-5549: A fact only a context gives is Suggested with context_only; a context is never a reference; the run keeps the texts

**Module:** Questionnaire (Contexts) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7358 · **AC:** AC4 / AC3

**Objective:** Verify context-only answers are suggestions, references are only source documents, and the run stores the exact texts it used.

**Coverage:**
- Status Suggested, flag context_only, note "supported by context, not by a source document"
- No reference names a context
- Run contexts view shows every text used
- A later context edit changes neither the run nor the config
- Excel shows the suggestions

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-contexts/README.md`
- Contexts **QA-Ctx-Overall** ("Our company name is ZEPHYR. Facilities manages all CCTV cameras."), **QA-Ctx-Group** ("For the Security sheet: the Physical Security team manages the CCTV cameras.") and **QA-Ctx-Question** ("For this question: the Security Operations team manages the CCTV cameras.")
- A config with one source that says nothing about CCTV or the company name, overall context QA-Ctx-Overall and group Security → QA-Ctx-Group
- The finished run of ELITEA-5548

## Test Data

| Field | Value |
|-------|-------|
| Run | of ELITEA-5548 |

See `test-data/questionnaire-contexts/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open each answer. | Status Suggested, flag `context_only`, the note; 0 references. |
| 2 | Open the run's contexts (API `GET runs/<id>/contexts`). | Texts of the overall, group, question and run contexts. |
| 3 | Edit QA-Ctx-Overall (new version); open the run and the config again. | The run and the config still show the old text. |
| 4 | Download Excel. | The answers are in the file as suggestions. |

## Expected Final State

Context helps understand questions but is not evidence.

## Pass/Fail Criteria

**Pass:**
- Suggested + context_only, no context reference, snapshot kept

**Fail:**
- Answered with a context as reference
- Run shows the new text
