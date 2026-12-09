---
id: ELITEA-5459
title: "With Include Site Pages off, indexing behaves exactly as before"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:toolkits, int:sharepoint, issue:7382, issue:7691]
requirements: [7382, 7691]
---
# ELITEA-5459: With Include Site Pages off, indexing behaves exactly as before

**Module:** Questionnaire (SharePoint portal mode) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7382 · **Task:** #7691 AC8

**Objective:** Verify that existing SharePoint toolkit users see no change unless they turn the option on.

**Coverage:**
- No page reads with the option off
- No new metadata keys
- No new report groups
- Same totals on re-index

## Preconditions

- Logged in to {{base_url}} as a project admin
- A SharePoint toolkit with a **delegated Microsoft (Graph) sign-in**; the toolkit shows "Connected!"
- Portal test site prepared as in `test-data/sharepoint-portal-mode/README.md` (library `QA_Portal`, 4 published pages, site navigation, attached PDF)

## Test Data

| Field | Value |
|-------|-------|
| Index name | qa_off |
| Form Name | QA_Portal |
| Include Site Pages | off (default) |
| Site Profile | auto (default) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create an index `qa_off` with Form Name `QA_Portal` and all other fields at their defaults. | Indexing completes. |
| 2 | Open the summary. | Only the library files are indexed (12 for the test data). No groups Site pages read / Documents found through site pages / Related links not matched. |
| 3 | Search the index and open the metadata of a PDF. | No `section_path`, `section`, `linked_from`, `related_docs`, `referenced_by`, `area` keys. |
| 4 | Re-index `qa_off` without Clean Index. | Same totals as the first run; no new groups or warnings. |

## Expected Final State

The option-off index is identical to a pre-feature index.

## Pass/Fail Criteria

**Pass:**
- No site page data at all
- Same totals on re-run

**Fail:**
- Pages read or new metadata with the option off
