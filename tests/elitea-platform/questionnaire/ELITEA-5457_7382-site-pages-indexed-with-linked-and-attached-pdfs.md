---
id: ELITEA-5457
title: "Include Site Pages indexes the pages and the PDFs linked from or attached to them"
priority: critical
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:toolkits, int:sharepoint, issue:7382, issue:7691]
requirements: [7382, 7691]
---
# ELITEA-5457: Include Site Pages indexes the pages and the PDFs linked from or attached to them

**Module:** Questionnaire (SharePoint portal mode) · **Priority:** Critical · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7382 · **Task:** #7691 AC1

**Objective:** Verify that with **Include Site Pages** on, the index contains the site pages, the PDFs they link to, and a PDF attached to a page that is not in any library.

**Coverage:**
- Site pages become indexed items
- Linked PDFs are found through pages
- A PDF attached to a page (Site Assets) is indexed
- Report groups: Site pages read, Documents found through site pages

## Preconditions

- Logged in to {{base_url}} as a project admin
- A SharePoint toolkit with a **delegated Microsoft (Graph) sign-in**; the toolkit shows "Connected!"
- Portal test site prepared as in `test-data/sharepoint-portal-mode/README.md` (library `QA_Portal`, 4 published pages, site navigation, attached PDF)

## Test Data

| Field | Value |
|-------|-------|
| Toolkit | SharePoint toolkit of the portal test site |
| Index name | qa_pages |
| Form Name | QA_Portal |
| Include Site Pages | on |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open Toolkits & Indexes → the SharePoint toolkit → **+ Index**. | The New Index form opens. It shows the fields Include Site Pages, Site Pages Start, Site Pages Limit (500), Related Sections and Site Profile (auto). |
| 2 | Fill Index Name `qa_pages`, Form Name `QA_Portal`, tick **Include Site Pages**, click **Index**. | Indexing starts. |
| 3 | Wait until the index is Completed and open its run history / summary. | Status Completed. The summary has the groups **Site pages read** and **Documents found through site pages**. |
| 4 | Check **Site pages read**. | Lists the published pages of the site (QA-Section-Security, QA-Section-HR, QA-Sub-Onboarding, QA-Orphan, Home …). |
| 5 | Check **Documents found through site pages**. | Lists the PDFs linked from the pages, including `QA_AttachedF.pdf` from `SiteAssets/SitePages/QA-Sub-Onboarding/`. |
| 6 | Search the index (Search → Search Index) for "QA test document" and open the metadata of `QA_AttachedF.pdf` and of a page. | `QA_AttachedF.pdf` has `source_type = site_page_link`; pages have `source_type = site_page`. Each item has `linked_from` with the linking page URLs. |
| 7 | Check the warnings. | Links to other hosts are counted as "N links to other hosts not followed"; they are not indexed. |

## Expected Final State

The index holds the site pages, the library files, the PDFs found through the pages, and the attached PDF that is outside the library.

## Pass/Fail Criteria

**Pass:**
- Pages and the attached PDF are indexed
- Report shows pages read and documents found through pages
- `linked_from` is filled
- External links are not followed

**Fail:**
- The attached PDF is missing
- Pages are not indexed
- External sites are crawled
