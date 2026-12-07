---
id: ELITEA-5261
title: "Upload to a missing bucket still returns the same not-found error on REST and S3"
priority: critical
type: functional
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, eng:backend, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5261: Upload to a missing bucket still returns the same not-found error on REST and S3

**Module:** artifacts · **Priority:** critical · **Type:** functional

**Objective:** Verify that replacing the list-all-buckets check with a single lookup keeps the error for a missing bucket unchanged: `404 NoSuchBucket` on the S3 API and the usual error on REST.

---

## Preconditions

- User has the project's API token and S3 credentials.
- The bucket `qa-no-such-bucket` does not exist in the project.
- A bucket `qa-deleted-bucket` has been created and then deleted.

---

## Test Data

| Field | Value |
|-------|-------|
| Missing bucket | qa-no-such-bucket |
| Deleted bucket | qa-deleted-bucket |
| File | `missing.txt` (about 3 KB) |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Upload `missing.txt` to `qa-no-such-bucket` through the S3 API (`put-object`) | The response is `404 NoSuchBucket`, in the same XML error format as before the change |
| 2 | Upload `missing.txt` to `qa-no-such-bucket` through the REST upload endpoint | The same bucket-not-found error as before is returned. There is no 500 and no hang |
| 3 | Repeat steps 1 and 2 with `qa-deleted-bucket` | The same errors as in steps 1 and 2 |
| 4 | Create `qa-no-such-bucket` in the Artifacts page, then repeat the S3 upload | The upload now succeeds, with no stale "not found" result |

---

## Expected Final State

No file exists in the missing or deleted buckets. Delete the test bucket after the run.

---

## Pass/Fail Criteria

**Pass:**
- S3 returns `404 NoSuchBucket`, REST returns its usual error, and the same bucket works once created.

**Fail:**
- The upload returns 500, hangs, or silently creates the bucket.
- A newly created bucket still reports not found.
