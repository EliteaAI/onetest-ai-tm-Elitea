---
id: ELITEA-5377
title: "Parallel small uploads do not stall the health check or restart the main service"
priority: high
type: performance
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:backend, nfr:performance]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5377: Parallel small uploads do not stall the health check or restart the main service

**Module:** artifacts · **Priority:** high · **Type:** performance

---

## Preconditions

- STAGE environment with many buckets in storage
- Bucket `qa-7862-load` exists in the project
- A script can send parallel 3 KB uploads through the S3-compatible API
- Access to pylon_main container restart count and logs

---

## Test Data

| Field | Value |
|-------|-------|
| Environment | STAGE |
| Bucket | `qa-7862-load` |
| Burst 1 | 50 parallel uploads, 3 KB each |
| Burst 2 | 170 parallel uploads, 3 KB each |
| Health poll | every 0.5 s, 2 s timeout |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start polling the platform health endpoint every 0.5 s and record response times | Health responses are fast at baseline |
| 2 | Send 50 parallel 3 KB uploads to `qa-7862-load` | All uploads succeed; no health response takes longer than 2 s |
| 3 | Send 170 parallel 3 KB uploads | All uploads succeed; no health response takes longer than 2 s |
| 4 | Check the pylon_main restart count and logs | The restart count is unchanged; no liveness failures are logged |

---

## Expected Final State

The main service stayed responsive and was not restarted during the upload bursts.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- All uploads succeed
- No health-check gap over 2 s
- No restart

**Fail:**
- Any step produces an error or unexpected result
- A health response times out or the gap exceeds 2 s
- pylon_main restarts

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC8
