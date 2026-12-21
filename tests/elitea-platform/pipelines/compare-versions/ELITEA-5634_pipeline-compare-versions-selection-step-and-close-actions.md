---
id: ELITEA-5634
title: "Compare Versions — Selection step lists other versions newest first; Cancel, ✕ and Esc close it; load error shown"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5634: Compare Versions — Selection step lists other versions newest first; Cancel, ✕ and Esc close it; load error shown

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify the version selection step: the base version, the Compare with list, the close actions and the load error.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role in a team project
- A pipeline with at least 3 versions. Example: versions `base` and `v2` from the test data, plus `v3` saved from `v2` with no changes

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Versions | 3 or more | `base`, `v2`, `v3` |
| Request to block | the version details request | DevTools → Network → right-click the version details request → Block request URL |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the newest version → **Compare versions** | The selection dialog opens. **Base version** is the open version, with its date and author, read-only (e.g. `v3`) |
| 2 | Open the **Compare with** dropdown | It lists every other version, newest first, each with a date and author; the open version isn't listed (e.g. `v2`, `base`) |
| 3 | Close the dropdown | The newest other version is pre-selected and **Compare** is enabled (same as agents) |
| 4 | Click **Cancel** | The dialog closes; nothing changes |
| 5 | Reopen and click **✕**; reopen and press **Esc** | The dialog closes each time |
| 6 | Reopen, pick the oldest version → **Compare** | "Loading version details" is shown briefly, then the wizard opens at step 1 |
| 7 | Close. Block the version details request. Reopen → **Compare** | "Failed to load version details" is shown and the dialog can be closed |

## Expected Final State

The selection step shows the right versions and closes cleanly; a load failure shows an error.

## Teardown

- Delete the pipelines, versions, schedules and tools created for this case
- Remove the request block in DevTools

## Pass/Fail Criteria

**Pass:**
- The list excludes the open version and is newest first
- Every close action works
- The load error is shown

**Fail:**
- The open version is listed, the order is wrong, or the dialog hangs on a load error

## Notes

- The pre-selected version and enabled Compare differ from story AC-3 (placeholder, disabled); accepted because agents behave the same
