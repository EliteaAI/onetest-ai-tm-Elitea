---
id: ELITEA-5373
title: "S3-compatible API object operations work on an existing bucket"
priority: critical
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:backend, eng:api]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5373: S3-compatible API object operations work on an existing bucket

**Module:** artifacts · **Priority:** critical · **Type:** regression

---

## Preconditions

- An S3 client (for example `aws s3api` or boto3) is configured with the project's S3-compatible endpoint and credentials
- Bucket `qa-7862-s3` exists in the project

---

## Test Data

| Field | Value |
|-------|-------|
| Bucket | `qa-7862-s3` |
| Object | `obj-1.txt`, content `s3 7862` |
| Copy | `obj-1-copy.txt` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | `put_object` `obj-1.txt` into `qa-7862-s3` | Success; an ETag is returned |
| 2 | `head_object` `obj-1.txt` | Success; the content length is 7 |
| 3 | `get_object` `obj-1.txt` | The body is `s3 7862` |
| 4 | `copy_object` `obj-1.txt` to `obj-1-copy.txt` in the same bucket | Success |
| 5 | `list_objects_v2` on `qa-7862-s3` | Both `obj-1.txt` and `obj-1-copy.txt` are listed |
| 6 | `delete_object` `obj-1-copy.txt`, then `list_objects_v2` again | The delete succeeds and only `obj-1.txt` is listed |

---

## Expected Final State

`qa-7862-s3` contains only `obj-1.txt`; every S3 operation responded as on the previous release.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- All six operations succeed with the expected results

**Fail:**
- Any step produces an error or unexpected result
- Any operation errors, returns wrong data or a changed response shape

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC4
