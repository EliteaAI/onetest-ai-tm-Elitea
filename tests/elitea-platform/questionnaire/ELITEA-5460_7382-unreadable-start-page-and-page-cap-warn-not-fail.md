---
id: ELITEA-5460
title: "A missing start page or the page limit gives a warning, and the run still indexes the files"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:toolkits, int:sharepoint, issue:7382, issue:7691]
requirements: [7382, 7691]
---
# ELITEA-5460: A missing start page or the page limit gives a warning, and the run still indexes the files

**Module:** Questionnaire (SharePoint portal mode) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7382 · **Task:** #7691 AC14

**Objective:** Verify that problems reading the site structure are reported as warnings and never fail silently.

**Coverage:**
- Site Pages Start pointing to a missing page
- Site Pages Limit reached
- Files still indexed
- No item removed by a capped run

## Preconditions

- Logged in to {{base_url}} as a project admin
- A SharePoint toolkit with a **delegated Microsoft (Graph) sign-in**; the toolkit shows "Connected!"
- Portal test site prepared as in `test-data/sharepoint-portal-mode/README.md` (library `QA_Portal`, 4 published pages, site navigation, attached PDF)

## Test Data

| Field | Value |
|-------|-------|
| Index A | qa_pages_bad, Site Pages Start = /sites/<site>/SitePages/NoSuchPage.aspx |
| Index B | qa_pages_lim, Site Pages Limit = 2 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create index A with Include Site Pages on and the missing start page. | Run completes. |
| 2 | Open the summary of A. | Warning "The start page was not found". Library files are still indexed. |
| 3 | Create index B with Include Site Pages on and Site Pages Limit 2. | Run completes. |
| 4 | Open the summary of B. | Site pages read = 2. Warning "N pages were not read: the page limit is 2". Library files are indexed. |
| 5 | Re-run B without Clean Index. | No previously indexed item is removed. |

## Expected Final State

Both problems are visible as warnings; the runs succeed.

## Pass/Fail Criteria

**Pass:**
- Both warnings shown
- Files indexed
- Nothing removed

**Fail:**
- Run fails
- No warning
- Items removed by a capped run
