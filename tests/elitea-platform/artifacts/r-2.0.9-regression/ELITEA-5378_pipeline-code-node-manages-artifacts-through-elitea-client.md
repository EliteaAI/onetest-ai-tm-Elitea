---
id: ELITEA-5378
title: "Pipeline code node manages artifacts through elitea_client"
priority: critical
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:sdk, feat:pipelines]
requirements: [EliteaAI/elitea_issues#7719]
---

# ELITEA-5378: Pipeline code node manages artifacts through elitea_client

**Module:** artifacts · **Priority:** critical · **Type:** regression

---

## Preconditions

- User has a pipeline with one code node
- No bucket `qa-7719` exists in the project

---

## Test Data

| Field | Value |
|-------|-------|
| Bucket | `qa-7719` |
| Artifact | `note.txt`, content `hello 7719` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In the code node, call `elitea_client.bucket_exists("qa-7719")` and print the result | Code is saved |
| 2 | Add `elitea_client.create_bucket("qa-7719")` and `elitea_client.create_artifact("qa-7719", "note.txt", "hello 7719")` | Code is saved |
| 3 | Add `elitea_client.list_artifacts("qa-7719")` and `elitea_client.download_artifact("qa-7719", "note.txt")` and print both | Code is saved |
| 4 | Add `elitea_client.delete_artifact("qa-7719", "note.txt")` | Code is saved |
| 5 | Run the pipeline and open Run Details | The run succeeds; `bucket_exists` printed False, the list contains `note.txt` and the download printed `hello 7719` |
| 6 | Open **Artifacts** | Bucket `qa-7719` exists and `note.txt` is no longer in it |

---

## Expected Final State

Every elitea_client artifact call worked through the sandbox bridge.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- All calls succeed with the expected values
- The pipeline finishes without error

**Fail:**
- Any step produces an error or unexpected result
- Any elitea_client call raises an error
- Bucket or file state is wrong afterwards

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC10
