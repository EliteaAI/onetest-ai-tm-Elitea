---
id: ELITEA-5380
title: "Artifact access from code in a governed run returns a clear result"
priority: high
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:sdk, feat:pipelines, feat:schedules]
requirements: [EliteaAI/elitea_issues#7719]
---

# ELITEA-5380: Artifact access from code in a governed run returns a clear result

**Module:** artifacts · **Priority:** high · **Type:** regression

---

## Preconditions

- A pipeline has a code node that calls `elitea_client.list_artifacts("qa-7719")`
- A schedule exists on the pipeline (governed, run-token run)

---

## Test Data

| Field | Value |
|-------|-------|
| Bucket | `qa-7719` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Trigger the schedule (Test run) | The run starts |
| 2 | Open Run History and open the run | The run details are shown |
| 3 | Check the code node step | The artifact call either succeeds, or fails with a clear, user-readable error — never a raw `PermissionError` traceback |

---

## Expected Final State

Governed runs either support artifact access from code or explain why not.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- The result is a success or a readable error

**Fail:**
- Any step produces an error or unexpected result
- A raw `PermissionError` traceback is shown

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC13
