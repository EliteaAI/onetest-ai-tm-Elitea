---
id: ELITEA-5370
title: "Upload single and multiple files to an existing bucket from the Artifacts page"
priority: critical
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:backend]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5370: Upload single and multiple files to an existing bucket from the Artifacts page

**Module:** artifacts · **Priority:** critical · **Type:** regression

---

## Preconditions

- User is logged in to `{{base_url}}` and has a project
- Bucket `qa-7862-ui` exists in the project

---

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Bucket | `qa-7862-ui` |
| Single file | `qa-7862-small.txt` (3 KB) |
| Multi-upload files | `qa-7862-a.txt`, `qa-7862-b.txt` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Artifacts** and select bucket `qa-7862-ui` | The bucket opens and shows its file list |
| 2 | Upload `qa-7862-small.txt` to the bucket root | The upload completes without an error toast; the file is listed with its size |
| 3 | Upload `qa-7862-a.txt` and `qa-7862-b.txt` in one upload action | Both uploads complete without an error toast; both files are listed |
| 4 | Refresh the page and open the bucket again | All three files are still listed with the correct names and sizes |

---

## Expected Final State

Bucket `qa-7862-ui` contains the three uploaded files with correct names and sizes.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- Every upload succeeds and every file stays listed after refresh

**Fail:**
- Any step produces an error or unexpected result
- Any upload fails, hangs or shows an error toast
- A file is missing or has the wrong size

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC1
