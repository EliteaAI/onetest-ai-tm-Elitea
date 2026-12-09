---
id: ELITEA-5462
title: "Search filtered by section returns only that section; Get related documents returns depth 1 and 2"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:toolkits, int:sharepoint, issue:7382, issue:7692]
requirements: [7382, 7692]
---
# ELITEA-5462: Search filtered by section returns only that section; Get related documents returns depth 1 and 2

**Module:** Questionnaire (SharePoint portal mode) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7382 · **Task:** #7692 AC5, AC6

**Objective:** Verify the section filter of Search Index and the new read-only tool Get related documents.

**Coverage:**
- search_index filter on section_path / section / linked_from
- get_related_documents depth 1 and 2
- Depth other than 1 or 2 refused
- Lookup by id and by URL
- Cycle shown once

## Preconditions

- Logged in to {{base_url}} as a project admin
- A SharePoint toolkit with a **delegated Microsoft (Graph) sign-in**; the toolkit shows "Connected!"
- Portal test site prepared as in `test-data/sharepoint-portal-mode/README.md` (library `QA_Portal`, 4 published pages, site navigation, attached PDF)
- Index qa_pages exists (ELITEA-5457)

## Test Data

| Field | Value |
|-------|-------|
| Filter 1 | {"section_path": {"$like": "QA HR%"}} |
| Filter 2 | {"linked_from": {"$like": "%QA-Section-HR%"}} |
| Document | id or URL of QA_PolicyA.pdf |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Index → Search → Search Index, query "QA test document", Filter 1, Search Top 40. | Every hit has section_path starting with `QA HR` (needs ELITEA-5458 navigation). |
| 2 | Repeat with Filter 2. | Hits: QA_PolicyC, QA_PolicyE, QA_PolicyE-IN, QA_ProcedureD, QA-Sub-Onboarding only. |
| 3 | Toolkit → Test → **Get related documents**: Index Name `qa_pages`, Document = QA_PolicyA id, Depth 1. | Returns QA_PolicyB, QA_PolicyC (direction related) and QA_AttachedF, QA-Section-Security (direction referenced_by), each with id, name, URL, section_path, depth 1. |
| 4 | Run again with Depth 2. | Adds depth-2 items (e.g. QA_ProcedureD, QA-Section-HR). QA_PolicyB appears once (cycle A↔B dropped). |
| 5 | Run with Document = the URL of QA_PolicyA. | Same result as by id. |
| 6 | Run with Depth 3. | Refused: "depth must be 1 or 2". |

## Expected Final State

The filter limits hits to the section; the helper follows relations 1 or 2 levels.

## Pass/Fail Criteria

**Pass:**
- Filtered hits all match
- Depth 1 / 2 correct, no duplicates
- Depth 3 refused

**Fail:**
- Hits outside the filter
- Cycle loops or duplicates
- Depth 3 accepted
