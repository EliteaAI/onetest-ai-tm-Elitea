---
id: ELITEA-5471
title: "Add an Uploaded files source and an Existing toolkit source"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7356, issue:7685]
requirements: [7356, 7685]
---
# ELITEA-5471: Add an Uploaded files source and an Existing toolkit source

**Module:** Questionnaire (Sources) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7356 · **Task:** #7685 AC3

**Objective:** Verify the two non-listed source types.

**Coverage:**
- Uploaded files: upload, pending state, sync, catalog
- Existing toolkit: pick toolkit and index, no re-index
- Last index time of the toolkit shown

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (the app runs inside ELITEA, so sign-in dialogs can open)
- 3–5 small PDFs on disk
- A toolkit in the project with a completed index

## Test Data

| Field | Value |
|-------|-------|
| Upload source | QA-Upload, Additional |
| Toolkit source | QA-Other-TK, toolkit + index name |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add source → Type **Uploaded files**, name QA-Upload → Create. | Row with an **Upload files** action. |
| 2 | Upload files → pick the PDFs. | Status "files pending sync"; the file names are listed. |
| 3 | Sync now. | "indexing N files" → OK; Items = N; the catalog lists the file names. |
| 4 | Add source → Type **Existing toolkit**, pick the toolkit and its index → Create, then Sync now. | Sync finishes at once (decision toolkit index, "N files, M chunks (completed)"); Items = the index item count. |
| 5 | Open the toolkit index in ELITEA. | Its date did not change: the app did not re-index or clean it. |

## Expected Final State

Both source types are added and listed.

## Pass/Fail Criteria

**Pass:**
- Upload → sync → catalog works
- Toolkit index reused unchanged

**Fail:**
- Toolkit index re-indexed or cleaned by the app
