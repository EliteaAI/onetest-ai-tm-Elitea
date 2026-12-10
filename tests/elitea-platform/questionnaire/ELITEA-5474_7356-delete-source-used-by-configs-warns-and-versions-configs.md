---
id: ELITEA-5474
title: "Deleting a source used by configs warns with the config names and gives each config a new version"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7356, issue:7696]
requirements: [7356, 7696]
---
# ELITEA-5474: Deleting a source used by configs warns with the config names and gives each config a new version

**Module:** Questionnaire (Sources) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7356 · **Task:** #7696 AC6

**Objective:** Verify the delete warning and what happens to the configs.

**Coverage:**
- Warning names every config using the source
- Keep cancels
- Delete anyway: source removed, configs get a new version
- Unused source: no warning

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (the app runs inside ELITEA, so sign-in dialogs can open)
- Two QA sources A and B (e.g. Uploaded files)
- Configs QA-DelCfg-1 (sources A + another) and QA-DelCfg-2 (source A)

## Test Data

| Field | Value |
|-------|-------|
| Source used | A |
| Source unused | B |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Sources → **Delete** on A. | Dialog "Delete source?": "A is used by the current version of QA-DelCfg-1, QA-DelCfg-2. … each one gets a new version. Earlier versions and finished runs keep it." |
| 2 | Click **Keep**. | Nothing changes: A is listed; both configs keep their version. |
| 3 | Delete A again → **Delete anyway**. | A disappears from the list. |
| 4 | Open both configs → versions. | Each has a new version without A, change note "source A deleted"; the earlier version still lists A; the other source of QA-DelCfg-1 is kept. |
| 5 | Delete B. | Deleted with no warning. |

## Expected Final State

Configs are updated safely and visibly when a used source is deleted.

## Pass/Fail Criteria

**Pass:**
- Warning lists both configs
- Keep cancels
- New config versions without the source

**Fail:**
- No warning
- Configs silently broken or older versions changed
