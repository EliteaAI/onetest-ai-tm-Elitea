---
id: ELITEA-5372
title: "Upload to a non-existent bucket returns NoSuchBucket and creates no bucket"
priority: critical
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:backend, eng:api]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5372: Upload to a non-existent bucket returns NoSuchBucket and creates no bucket

**Module:** artifacts · **Priority:** critical · **Type:** regression

---

## Preconditions

- User has a personal access token and S3-compatible API credentials for the project
- No bucket named `qa-7862-missing` exists in the project

---

## Test Data

| Field | Value |
|-------|-------|
| Bucket | `qa-7862-missing` (does not exist) |
| File | `qa-7862-x.txt` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | `put_object` `qa-7862-x.txt` into `qa-7862-missing` through the S3-compatible API | The API returns **404 NoSuchBucket** |
| 2 | Upload `qa-7862-x.txt` to `qa-7862-missing` through the REST artifact upload endpoint | The REST call returns the same error status and message as on the previous release |
| 3 | Open **Artifacts** in the UI | No bucket `qa-7862-missing` is listed |

---

## Expected Final State

No bucket was created and both APIs reported the missing bucket correctly.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- S3 returns 404 NoSuchBucket
- REST error is unchanged from the previous release
- No bucket is created

**Fail:**
- Any step produces an error or unexpected result
- Either upload succeeds or returns a different error
- Bucket `qa-7862-missing` appears

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC3
