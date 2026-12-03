---
id: ELITEA-5375
title: "Bucket lists show only the project's own buckets with correct sizes"
priority: high
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:backend, eng:api]
requirements: [EliteaAI/elitea_issues#7862, EliteaAI/elitea_issues#7841]
---

# ELITEA-5375: Bucket lists show only the project's own buckets with correct sizes

**Module:** artifacts · **Priority:** high · **Type:** regression

---

## Preconditions

- User is a member of project A and project B
- Project A has buckets `qa-a-1` (2 files) and `qa-a-2` (empty); project B has bucket `qa-b-1`

---

## Test Data

| Field | Value |
|-------|-------|
| Project A buckets | `qa-a-1` (2 files), `qa-a-2` (empty) |
| Project B bucket | `qa-b-1` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In project A, open **Artifacts** | Only `qa-a-1` and `qa-a-2` are listed |
| 2 | Check bucket sizes in project A | `qa-a-1` shows the size of its 2 files; `qa-a-2` shows 0 |
| 3 | List buckets for project A through the REST API | Only `qa-a-1` and `qa-a-2` are returned, with the same sizes |
| 4 | List buckets through the S3-compatible API (`ListBuckets`) with project A credentials | Only `qa-a-1` and `qa-a-2` are returned |
| 5 | Switch to project B and open **Artifacts** | Only `qa-b-1` is listed |

---

## Expected Final State

Each project sees only its own buckets in the UI, REST and S3 API.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- No project ever sees another project's buckets
- Sizes are correct

**Fail:**
- Any step produces an error or unexpected result
- A bucket from another project appears
- Sizes are missing or wrong

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC6
