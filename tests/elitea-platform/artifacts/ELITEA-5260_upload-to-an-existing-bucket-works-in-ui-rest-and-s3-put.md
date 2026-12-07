---
id: ELITEA-5260
title: "Upload to an existing bucket works through the Artifacts UI, REST and S3 put_object"
priority: critical
type: functional
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, eng:backend, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5260: Upload to an existing bucket works through the Artifacts UI, REST and S3 put_object

**Module:** artifacts · **Priority:** critical · **Type:** functional

**Objective:** Verify that the bucket existence check on upload, now a single-bucket lookup, still lets uploads into an existing bucket succeed on every upload path.

---

## Preconditions

- User is logged in to `{{base_url}}` with the Editor or Admin role in the project.
- An S3 client (for example AWS CLI or `s3cmd`) is configured with the project's S3-compatible API credentials.
- The test bucket `qa-upload-check` exists in the project.

---

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/artifacts` |
| Bucket | qa-upload-check |
| Files | `ui-upload.txt`, `rest-upload.txt`, `s3-upload.txt` (each about 3 KB, unique content) |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In the Artifacts page, open `qa-upload-check` and upload `ui-upload.txt` | The upload succeeds and the file appears in the bucket list |
| 2 | Upload `rest-upload.txt` through the REST upload endpoint (or a chat attachment that saves to a bucket) | The request succeeds and the file appears in the bucket |
| 3 | Upload `s3-upload.txt` to `qa-upload-check` through the S3 API (`put-object`) | The request returns success (HTTP 200) |
| 4 | Refresh the Artifacts page, then open and download each of the three files | Each file opens or downloads with the content that was uploaded |

---

## Expected Final State

The bucket contains the three uploaded files. Delete the test bucket after the run.

---

## Pass/Fail Criteria

**Pass:**
- Uploads on the UI, REST and S3 paths all succeed and the content is intact.

**Fail:**
- Any upload to an existing bucket is rejected, returns a "bucket not found" error, or produces a file with wrong content.
