---
id: ELITEA-5591
title: "Deleting a context, a source or its app toolkit keeps old runs intact and blocks reuse with clear messages"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:run-history, issue:7367]
requirements: [7367]
---
# ELITEA-5591: Deleting a context, a source or its app toolkit keeps old runs intact and blocks reuse with clear messages

**Module:** Questionnaire (Run history) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7367 · **AC:** AC1, AC2, AC6

**Objective:** Verify that deleting objects a run depends on never corrupts past runs and that clone, re-run and start explain why they are refused.

**Coverage:**
- A context or source delete needs admin and a confirm that lists the configs using it
- The config gets a new version without the deleted object (change note)
- Old runs keep answers, input files, Excel and new exports
- A deleted app toolkit is recreated by the next run
- Clone, re-run and start are refused with a message naming what was deleted (no error 500)

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Throwaway source S (uploaded files, 2 small documents), context X and config C using both
- A finished run R1 on C and a draft clone of R1
- A project admin

## Test Data

| Field | Value |
|-------|-------|
| Objects | S, X, C, R1 and its clone - test objects only |

See `test-data/questionnaire-long-runs/README.md` for TD-38; any small questionnaire works.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Note R1's answers, input file and Excel. | - |
| 2 | In ELITEA Toolkits delete the toolkit created for S, then start a new run R2 on C and finish it. | R1 unchanged; R2 recreates the toolkit, syncs S and finishes. |
| 3 | As editor try to delete X and S. | Refused (403 / no Delete action). |
| 4 | As admin delete X without confirming, then confirm. | First a warning listing C; then deleted. C shows that X was deleted and is left out; old runs unchanged. |
| 5 | Start a new run on C and start the clone of R1. | Refused: a context of the config was deleted; fix the config first. |
| 6 | Remove X from C, then as admin delete S and confirm. | First a warning listing C; then C gets a new version without S. |
| 7 | Open R1: answers, input file, Excel; create a new export. | All as noted; the export works. |
| 8 | Click Clone run and Re-run on R1. | Refused: a source of this run was deleted; create a new run. |
| 9 | Start a new run on C (now without a source). | Refused with a clear message (pick at least one source); no crash. |

## Expected Final State

Past runs stay a full record; nobody can reuse a deleted object by mistake.

## Pass/Fail Criteria

**Pass:**
- Old runs unchanged
- Each refusal has a clear message

**Fail:**
- An old run loses answers, files or Excel
- An error 500 or a run that starts with a deleted object
- A delete without the admin confirm
