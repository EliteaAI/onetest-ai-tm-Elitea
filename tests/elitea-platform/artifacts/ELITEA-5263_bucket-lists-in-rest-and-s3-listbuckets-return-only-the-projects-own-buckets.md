---
id: ELITEA-5263
title: "REST bucket list and S3 ListBuckets return only the project's own buckets"
priority: critical
type: functional
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, eng:backend, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5263: REST bucket list and S3 ListBuckets return only the project's own buckets

**Module:** artifacts · **Priority:** critical · **Type:** functional

**Objective:** Verify that the REST bucket list and S3 `ListBuckets`, which now read only the project's own buckets, return the complete and correctly isolated set.

---

## Preconditions

- The user has access to two projects, A and B.
- An S3 client is configured with credentials for project A.
- Project A has buckets `qa-list-a1` and `qa-list-a2`. Project B has `qa-list-b1` and also a bucket named `qa-list-a1`.

---

## Test Data

| Field | Value |
|-------|-------|
| Project A buckets | qa-list-a1, qa-list-a2 |
| Project B buckets | qa-list-b1, qa-list-a1 |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In project A, open the Artifacts page | The list shows `qa-list-a1` and `qa-list-a2`, with correct names and sizes, and no bucket from project B |
| 2 | Run S3 `ListBuckets` with project A credentials | The response contains exactly `qa-list-a1` and `qa-list-a2` (plus any other project A buckets), with names decoded correctly |
| 3 | Upload a file to `qa-list-a1` in project A and open `qa-list-a1` in project B | The file appears only in project A's bucket |
| 4 | Create a bucket in project A and list again through REST and S3 | The new bucket appears immediately in both lists |
| 5 | Delete a bucket in project A and list again | The bucket no longer appears in either list |

---

## Expected Final State

Each project's lists contain only its own buckets. Delete the test buckets in both projects after the run.

---

## Pass/Fail Criteria

**Pass:**
- Both lists contain exactly the project's own buckets, with no missing, extra or foreign buckets.

**Fail:**
- A bucket from another project appears, a project bucket is missing, a name is decoded wrongly, or same-named buckets in two projects get mixed up.
