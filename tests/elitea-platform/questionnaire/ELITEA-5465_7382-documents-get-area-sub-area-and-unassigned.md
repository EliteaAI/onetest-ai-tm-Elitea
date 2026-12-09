---
id: ELITEA-5465
title: "Each policy document has the area and sub-area shown on the portal; unlinked documents are Unassigned"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:toolkits, int:sharepoint, issue:7382, issue:7705]
requirements: [7382, 7705]
---
# ELITEA-5465: Each policy document has the area and sub-area shown on the portal; unlinked documents are Unassigned

**Module:** Questionnaire (SharePoint portal mode) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7382 · **Task:** #7705 AC10, AC11

**Objective:** Verify the area tagging against what the portal shows.

**Coverage:**
- area matches the portal
- Document in several areas keeps all
- sub_area matches the portal
- Unassigned documents listed in the report

## Preconditions

- Logged in to {{base_url}} as a project admin
- A SharePoint toolkit with a **delegated Microsoft (Graph) sign-in**; the toolkit shows "Connected!"
- A SharePoint toolkit pointing to `https://epam.sharepoint.com/sites/policy` (policy.epam.com), with read access
- Index qa_pol_areas exists (ELITEA-5464)

## Test Data

| Field | Value |
|-------|-------|
| Areas to compare | Security and Global People Management |
| Multi-area example | EPAM_InformationSecurityAndPrivacyPolicy.pdf |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | On policy.epam.com open the area pages Security and Global People Management and note their documents (and sub-areas). | Reference list. |
| 2 | Search the index with filter {"area": {"$like": "%Security%"}} (Search Top 100) and compare with the reference. | Every portal document is found with `area` containing Security; no extra documents. |
| 3 | Open EPAM_InformationSecurityAndPrivacyPolicy.pdf. | `area` lists all its areas joined with "; " (e.g. Data Privacy; Quality Management; Security). |
| 4 | Check `sub_area` of the compared documents. | `sub_area` equals the sub-area shown on the portal (e.g. Global People Management → Background Check Screening). |
| 5 | Open the summary → Unassigned documents and check two of them on the portal. | They are not listed under any area on the portal. Their `area` = Unassigned. |

## Expected Final State

Area and sub-area tagging matches the portal.

## Pass/Fail Criteria

**Pass:**
- Areas match
- Multi-area kept
- Sub-areas match
- Unassigned are really unassigned

**Fail:**
- Missing or wrong area
- sub_area empty where the portal shows one
- A document with a portal area is Unassigned
