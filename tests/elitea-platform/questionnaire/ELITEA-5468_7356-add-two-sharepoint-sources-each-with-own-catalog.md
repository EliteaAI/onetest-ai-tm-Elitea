---
id: ELITEA-5468
title: "Add two SharePoint sources on different sites; each shows its own catalog after the first sync"
priority: critical
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7356, issue:7685]
requirements: [7356, 7685]
---
# ELITEA-5468: Add two SharePoint sources on different sites; each shows its own catalog after the first sync

**Module:** Questionnaire (Sources) · **Priority:** Critical · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7356 · **Task:** #7685 AC1, AC4

**Objective:** Verify that a user can add SharePoint sources for two different sites and that each one lists its own items, last sync, item count and status.

**Coverage:**
- Add source → SharePoint with site, library, file types, credential
- Sync now from the source row
- Separate catalog per source
- Last sync, items and status in the list

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (the app runs inside ELITEA, so sign-in dialogs can open)
- A SharePoint credential with a delegated Microsoft sign-in; the browser holds a Microsoft token (if not: open the SharePoint toolkit, Logout → Login)
- Site 1: the policy portal `https://epam.sharepoint.com/sites/policy`, library `EPAM Regulations`
- Site 2: the portal test site (`test-data/sharepoint-portal-mode/README.md`), library `QA_Portal`

## Test Data

| Field | Value |
|-------|-------|
| Source 1 | Name QA-SP-Policy, Primary, library EPAM Regulations, .pdf .docx, category column `area` |
| Source 2 | Name QA-SP-TestSite, Additional, library QA_Portal, .pdf |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Sources → **Add source**. | The form shows "Content you index will be visible to all project members." and the fields Name, Type, Role. |
| 2 | Create source 1 (Type SharePoint) with the data above and save. | The source appears in the list with status New. |
| 3 | Click **Sync now** on source 1. | No error. The row shows Sync running; when done: Last sync = now, Items ≈ 380, status OK. |
| 4 | Create source 2 and Sync now. | Status OK, Items = 11 (the QA_Portal PDFs). |
| 5 | Open each source → Items. | Source 1 lists only policy documents; source 2 lists only the QA_Portal files (both `QA_Duplicate.pdf` rows are kept). |
| 6 | Compare the list columns. | Each row shows its own Last sync, Items and Status. |

## Expected Final State

Two SharePoint sources, each with its own catalog and sync details.

## Pass/Fail Criteria

**Pass:**
- Both sources sync
- Catalogs are separate
- Last sync, items and status shown

**Fail:**
- Sync error
- Items of one site appear in the other source
