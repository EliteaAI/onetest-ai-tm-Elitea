---
id: ELITEA-5732
title: "After a source sync removes a mapped document, the mapping shows Removed from the catalog on that entry"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:mapping, issue:7970]
requirements: [7970]
---
# ELITEA-5732: After a source sync removes a mapped document, the mapping shows Removed from the catalog on that entry

**Module:** Questionnaire (Control-area mapping) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7970 · **AC:** AC6

**Objective:** Verify that a mapped policy that left the catalog is flagged on its entry without changing the stored mapping.

**Coverage:**
- Flag after a sync that removes the document
- Other entries stay without a flag
- The version and the stored areas do not change by the sync

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- A throwaway source (Uploaded files) with two synthetic documents
- A mapping with one Matched entry for each of the two documents

## Test Data

| Field | Value |
|-------|-------|
| Throwaway documents | Backup policy.pdf and Retention policy.pdf |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the mapping. | Both entries are Matched with no flag. |
| 2 | Delete Retention policy.pdf from the source and sync the source. Wait until the sync ends. | The sync reports 1 removed. |
| 3 | Open the mapping again. | The entry of the deleted document shows Matched · Removed from the catalog and keeps its document name. The other entry has no flag. The version number is the same. |
| 4 | In the Versions table choose View on the current version. | The same entry shows Removed from the catalog. |
| 5 | API check (optional): GET mappings/<id>. | The policy of the deleted document has flag removed. |

**Note:** Entries to decide counts only Not found and Several matches entries. A removed entry is shown on the entry itself, not in that list.

## Expected Final State

The team sees which mapped policy is no longer in the source and can replace or remove it.

## Pass/Fail Criteria

**Pass:**
- The removed entry is flagged after the sync
- No other entry and no stored data changes

**Fail:**
- No warning on the removed entry
- The entry is silently dropped or matched to another document
