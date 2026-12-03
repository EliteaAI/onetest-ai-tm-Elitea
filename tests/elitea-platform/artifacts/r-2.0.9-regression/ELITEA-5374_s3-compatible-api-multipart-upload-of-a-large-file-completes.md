---
id: ELITEA-5374
title: "S3-compatible API multipart upload of a large file completes with an intact file"
priority: high
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:backend, eng:api]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5374: S3-compatible API multipart upload of a large file completes with an intact file

**Module:** artifacts · **Priority:** high · **Type:** regression

---

## Preconditions

- An S3 client is configured with the project's S3-compatible endpoint and credentials
- Bucket `qa-7862-s3` exists in the project
- A 30 MB file `qa-7862-large.bin` is available locally

---

## Test Data

| Field | Value |
|-------|-------|
| Bucket | `qa-7862-s3` |
| File | `qa-7862-large.bin` (30 MB) |
| Part size | 5 MB |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create a multipart upload for `qa-7862-large.bin` and upload all parts (5 MB each) | Every part upload succeeds |
| 2 | Complete the multipart upload | Success |
| 3 | Open bucket `qa-7862-s3` in the Artifacts UI | The file is listed with size 30 MB |
| 4 | Download the file and compare its checksum with the original | The checksums match |

---

## Expected Final State

The large file is stored complete and unchanged.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- Multipart upload completes and the checksum matches

**Fail:**
- Any step produces an error or unexpected result
- Any part or the completion fails
- The size or checksum differs

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC5
