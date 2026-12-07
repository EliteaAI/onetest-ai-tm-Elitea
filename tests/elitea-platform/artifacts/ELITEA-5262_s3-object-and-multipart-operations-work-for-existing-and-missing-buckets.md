---
id: ELITEA-5262
title: "S3 object and multipart operations work on an existing bucket and return NoSuchBucket on a missing one"
priority: critical
type: functional
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, eng:backend, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5262: S3 object and multipart operations work on an existing bucket and return NoSuchBucket on a missing one

**Module:** artifacts · **Priority:** critical · **Type:** functional

**Objective:** Verify that the per-object S3 operations (get, head, delete, copy, list objects, multipart upload) still work after they stop listing all buckets.

---

## Preconditions

- An S3 client is configured with the project's S3-compatible API credentials.
- Buckets `qa-s3-src` and `qa-s3-dst` exist. The bucket `qa-s3-missing` does not exist.
- A local file `big.bin` of about 12 MB (large enough for multipart).

---

## Test Data

| Field | Value |
|-------|-------|
| Source bucket | qa-s3-src |
| Destination bucket | qa-s3-dst |
| Missing bucket | qa-s3-missing |
| Objects | `a.txt` (3 KB), `big.bin` (12 MB) |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Put `a.txt` in `qa-s3-src`, then run `head-object`, `get-object` and `list-objects` on it | Head returns the correct size, get returns identical content, and the list contains `a.txt` |
| 2 | Copy `a.txt` from `qa-s3-src` to `qa-s3-dst` | The copy succeeds and the object exists in `qa-s3-dst` with the same content |
| 3 | Upload `big.bin` to `qa-s3-src` with multipart upload (create, upload parts, complete) | The upload completes and the downloaded object matches the original |
| 4 | Start a multipart upload and abort it | The abort succeeds and no partial object remains |
| 5 | Delete `a.txt` from `qa-s3-src` | The object is deleted and no longer listed |
| 6 | Run get, head, delete, list, copy (as source) and create-multipart-upload against `qa-s3-missing` | Each operation returns `404 NoSuchBucket`, in the same format as before |

---

## Expected Final State

Both buckets contain only the objects created above. Delete the test buckets after the run.

---

## Pass/Fail Criteria

**Pass:**
- All S3 object and multipart operations behave correctly on existing buckets.
- Missing-bucket calls return `NoSuchBucket`.

**Fail:**
- Any operation fails, returns the wrong content, or returns an error other than `NoSuchBucket` for the missing bucket.
