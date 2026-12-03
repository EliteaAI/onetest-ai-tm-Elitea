---
id: ELITEA-5371
title: "Upload, list and download a file through the REST artifacts API on an existing bucket"
priority: critical
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:backend, eng:api]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5371: Upload, list and download a file through the REST artifacts API on an existing bucket

**Module:** artifacts · **Priority:** critical · **Type:** regression

---

## Preconditions

- User has a personal access token for the project (`{project_id}`)
- Bucket `qa-7862-rest` exists in the project

---

## Test Data

| Field | Value |
|-------|-------|
| Bucket | `qa-7862-rest` |
| File | `qa-7862-rest.txt`, content `hello 7862` |
| Auth | `Authorization: Bearer <token>` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Upload `qa-7862-rest.txt` to bucket `qa-7862-rest` through the REST artifact upload endpoint | The response is a success status |
| 2 | List the files of bucket `qa-7862-rest` through the REST API | `qa-7862-rest.txt` is in the list with its size |
| 3 | Download `qa-7862-rest.txt` through the REST API | The downloaded content is exactly `hello 7862` |

---

## Expected Final State

The file uploaded through REST is stored, listed and downloadable unchanged.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- Upload, list and download all succeed and the content matches

**Fail:**
- Any step produces an error or unexpected result
- Any call returns an error
- The downloaded content differs from the uploaded content

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC2
