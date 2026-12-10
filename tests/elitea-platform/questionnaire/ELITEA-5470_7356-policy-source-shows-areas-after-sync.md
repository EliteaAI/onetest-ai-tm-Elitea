---
id: ELITEA-5470
title: "Policy SharePoint source shows the portal areas in its catalog after sync"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7356, issue:7685]
requirements: [7356, 7685]
---
# ELITEA-5470: Policy SharePoint source shows the portal areas in its catalog after sync

**Module:** Questionnaire (Sources) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7356 · **Task:** #7685 AC1, AC7 (#7382)

**Objective:** Verify that the EPAM policy portal areas (#7382 / #7705) reach the app catalog of a SharePoint source.

**Coverage:**
- Areas summary on the source
- Area rows in the catalog
- "In: …" areas per document
- Documents without an area counted

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (the app runs inside ELITEA, so sign-in dialogs can open)
- A SharePoint credential with a delegated Microsoft sign-in; the browser holds a Microsoft token (if not: open the SharePoint toolkit, Logout → Login)
- SharePoint source on `https://epam.sharepoint.com/sites/policy`, library `EPAM Regulations` (ELITEA-5468 source 1)
- SDK with the EPAM profile (elitea-sdk #1074 and #1109)

## Test Data

| Field | Value |
|-------|-------|
| Source | QA-SP-Policy |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Sync now the policy source and open it. | Detail shows "Synced." and "Areas: updated. 14 areas · … document places · N documents without an area". No warning. |
| 2 | Items list. | Rows of kind **Area** (e.g. AI Compliance, Security) are listed with the documents. |
| 3 | Find `EPAM_InformationSecurityAndPrivacyPolicy.pdf`. | Shows "In: Data Privacy; Quality Management; Security". |
| 4 | Sync now again with no change on the portal. | Areas stay; no duplicate area rows; no "stale" warning. |

## Expected Final State

The source catalog shows the portal areas.

## Pass/Fail Criteria

**Pass:**
- 14 areas, documents placed
- Per-document areas shown
- Re-sync keeps them

**Fail:**
- 0 areas or "This sync found no newer area list" after a fresh sync
