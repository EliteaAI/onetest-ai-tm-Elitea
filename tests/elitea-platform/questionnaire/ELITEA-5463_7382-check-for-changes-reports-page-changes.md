---
id: ELITEA-5463
title: "Check for changes reports added, changed and removed site pages and changed links"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:toolkits, int:sharepoint, issue:7382, issue:7692]
requirements: [7382, 7692]
---
# ELITEA-5463: Check for changes reports added, changed and removed site pages and changed links

**Module:** Questionnaire (SharePoint portal mode) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7382 · **Task:** #7692 AC7

**Objective:** Verify that change detection (#7353) also covers site pages, and that a changed link shows as a changed page.

**Coverage:**
- Added page
- Edited page text
- Changed link → changed page
- Deleted page
- needs_clean_reindex status

## Preconditions

- Logged in to {{base_url}} as a project admin
- A SharePoint toolkit with a **delegated Microsoft (Graph) sign-in**; the toolkit shows "Connected!"
- Portal test site prepared as in `test-data/sharepoint-portal-mode/README.md` (library `QA_Portal`, 4 published pages, site navigation, attached PDF)
- Index qa_pages exists and nothing changed on the site since it was built

## Test Data

| Field | Value |
|-------|-------|
| New page | QA-New with one link to QA_PolicyE-IN.pdf |
| Edited | text of QA-Section-HR |
| Changed link | QA-Section-Security: QA_PolicyH → QA_ProcedureD |
| Deleted | QA-Orphan |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In SharePoint: create and **publish** QA-New; edit and publish QA-Section-HR; change the link on QA-Section-Security and publish; delete QA-Orphan. | Changes are published. |
| 2 | ELITEA: Toolkit → Test → **Check for changes**, Index Name `qa_pages`. | Result: added = QA-New.aspx; changed = QA-Section-HR.aspx, QA-Section-Security.aspx; removed = QA-Orphan.aspx; status `needs_clean_reindex`. |
| 3 | Check the unchanged count and warnings. | All other items unchanged. Any limitation is shown as a warning (e.g. "Files linked from site pages are not checked"). |
| 4 | Re-index `qa_pages` with Clean Index and run Check for changes again. | No changes reported. |

## Expected Final State

Page-level changes are reported; after a clean re-index the index is up to date.

## Pass/Fail Criteria

**Pass:**
- All four changes reported correctly
- No false changes

**Fail:**
- A change is missing
- Unchanged pages reported as changed
