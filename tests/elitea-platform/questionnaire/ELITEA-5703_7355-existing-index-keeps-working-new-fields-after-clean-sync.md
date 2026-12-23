---
id: ELITEA-5703
title: "An index built before the change keeps working, and the new page and section fields appear after a Clean index"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:indexer, issue:7355]
requirements: [7355]
---
# ELITEA-5703: An index built before the change keeps working, and the new page and section fields appear after a Clean index

**Module:** Questionnaire (Index: page and section) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7355 · **AC:** AC6

**Objective:** Verify that old indexes are still searched and cited, and that they get page_number, the page range and the section only after a Clean index or when a file changes.

**Coverage:**
- Search and answers on an old index work without errors
- Unchanged files keep their old fields after a normal sync
- Clean sync (Clean index) adds the new fields

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A source or toolkit index of PDF files with headings, built before the build that adds the fields and not re-indexed since
- A config that uses it

## Test Data

| Field | Value |
|-------|-------|
| Old index | synthetic PDFs with bookmarks or numbered headings; at least one page with a known statement |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run search_index on the old index for the known statement. | Hits come back without error. The chunks have page (0-based) and no page_number, page_number_from, page_number_to or section fields. |
| 2 | Ask the same in Chat on the config. | The answer is correct. The reference shows the viewer page (page + 1) and no section. |
| 3 | Run Sync now (or a re-index without Clean index) with no file change, then search again. | Unchanged files are skipped; their chunks still have no new fields. |
| 4 | Run Clean sync on the source (for an existing toolkit index: index it with Clean index), wait until it ends and search again. | The chunks now have page_number, page_number_from, page_number_to and the section fields; page is unchanged. |
| 5 | Ask the same question in Chat again. | The reference shows the same page and now the section. |

**Note:** If no index built before the change is left, mark steps 1-3 Blocked. An Existing toolkit source has no Clean sync button; run Clean index on the toolkit itself.

## Expected Final State

Nothing breaks for old indexes, and a Clean index brings them the new fields.

## Pass/Fail Criteria

**Pass:**
- The old index is searched and cited without errors
- All new fields are present after Clean index

**Fail:**
- An error or no results on an old index
- Fields still missing after Clean index
- page changes its meaning
