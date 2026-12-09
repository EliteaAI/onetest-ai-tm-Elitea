---
id: ELITEA-5461
title: "related_docs and referenced_by are built from page links and the PDF "Related artifacts" section"
priority: critical
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:toolkits, int:sharepoint, issue:7382, issue:7692]
requirements: [7382, 7692]
---
# ELITEA-5461: related_docs and referenced_by are built from page links and the PDF "Related artifacts" section

**Module:** Questionnaire (SharePoint portal mode) · **Priority:** Critical · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7382 · **Task:** #7692 AC3, AC4

**Objective:** Verify the document relations: matched links, the reverse links, and the report of links that can't be matched.

**Coverage:**
- related_docs from the PDF section and page links
- referenced_by is the exact reverse
- Missing document → not matched with reason
- Ambiguous name → not matched
- Custom section name via Related Sections

## Preconditions

- Logged in to {{base_url}} as a project admin
- A SharePoint toolkit with a **delegated Microsoft (Graph) sign-in**; the toolkit shows "Connected!"
- Portal test site prepared as in `test-data/sharepoint-portal-mode/README.md` (library `QA_Portal`, 4 published pages, site navigation, attached PDF)

## Test Data

| Field | Value |
|-------|-------|
| Index | qa_pages (ELITEA-5457) |
| Index with custom names | qa_pages_sa, Related Sections = ["Related artifacts", "Related documents", "See also"] |
| Expected | test-data/sharepoint-portal-mode/EXPECTED_PORTAL.json |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Search `qa_pages` and open the metadata of QA_PolicyA. | `related_docs` = ids of QA_PolicyB and QA_PolicyC. |
| 2 | Open QA_PolicyB, QA_PolicyC, QA_ProcedureD. | B.related_docs = A (cycle). C.related_docs = D. D.referenced_by = C, E and the QA-Section-HR page. |
| 3 | For each pair, compare `related_docs` and `referenced_by`. | Every A→B has B.referenced_by containing A. |
| 4 | Open the summary → **Related links not matched**. | `QA_PolicyA.pdf: QA Missing Document (no indexed document matches)` is listed. |
| 5 | Check QA_PolicyH in `qa_pages`. | No related_docs (its section is "See also", not a default name). |
| 6 | Create `qa_pages_sa` with the custom Related Sections and check QA_PolicyH. | H.related_docs = QA_PolicyA. The summary lists `QA_PolicyH.pdf: QA_Duplicate.pdf (ambiguous)`; it is not matched to either duplicate. |

## Expected Final State

Relations match EXPECTED_PORTAL.json; unmatched links are reported with a reason.

## Pass/Fail Criteria

**Pass:**
- All expected relations present
- referenced_by is the reverse
- Missing and ambiguous links reported
- Custom section name works

**Fail:**
- Wrong or missing relations
- Fuzzy / similar-name match
- Unmatched links not reported
