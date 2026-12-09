---
id: ELITEA-5458
title: "section_path and section follow the site navigation; a page outside the navigation goes to the fallback group"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:toolkits, int:sharepoint, issue:7382, issue:7691]
requirements: [7382, 7691]
---
# ELITEA-5458: section_path and section follow the site navigation; a page outside the navigation goes to the fallback group

**Module:** Questionnaire (SharePoint portal mode) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7382 · **Task:** #7691 AC2

**Objective:** Verify that each indexed document and page gets `section_path` and `section` from the site navigation.

**Coverage:**
- section_path / section from navigation
- Nested navigation level
- Page outside navigation → fallback group
- Warning when navigation can't be read

## Preconditions

- Logged in to {{base_url}} as a project admin
- A SharePoint toolkit with a **delegated Microsoft (Graph) sign-in**; the toolkit shows "Connected!"
- Portal test site prepared as in `test-data/sharepoint-portal-mode/README.md` (library `QA_Portal`, 4 published pages, site navigation, attached PDF)
- The credential stores a refresh token (Auto refresh token on), so the SharePoint navigation can be read

## Test Data

| Field | Value |
|-------|-------|
| Index | qa_pages (from ELITEA-5457) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the index summary of `qa_pages`. | No warning "Site navigation could not be read". |
| 2 | Search the index and open the metadata of QA_PolicyA, QA_PolicyC, QA_PolicyG-IT, QA_AttachedF and QA_RootDoc. | QA_PolicyA: section `QA Security`. QA_PolicyC: section `QA HR`. QA_PolicyG-IT and QA_AttachedF: section_path `QA HR / Onboarding`, section `Onboarding`. |
| 3 | Check QA_RootDoc (linked only from QA-Orphan, which is not in the navigation). | It is in the fallback group (section `Other`). |
| 4 | Negative: index with a credential that has no refresh token. | The summary warns "Site navigation could not be read … sections are set to Other". The run does not fail. |

## Expected Final State

Sections match the site navigation; unknown places use the fallback group with a visible warning.

## Pass/Fail Criteria

**Pass:**
- 5 checked documents match the navigation
- Fallback group for the orphan page
- Warning when navigation is unreadable

**Fail:**
- Sections empty or wrong
- Navigation failure without a warning
