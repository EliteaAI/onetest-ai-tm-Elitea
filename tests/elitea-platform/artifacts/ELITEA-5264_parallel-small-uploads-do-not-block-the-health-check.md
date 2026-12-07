---
id: ELITEA-5264
title: "A burst of parallel small uploads does not block the main process health check"
priority: high
type: functional
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, eng:backend, r-2.0.9, nfr:performance]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5264: A burst of parallel small uploads does not block the main process health check

**Module:** artifacts · **Priority:** high · **Type:** functional

**Objective:** Verify that a burst of parallel small uploads does not block the main process health check, does not restart the main process, and leaves the UI responsive.

---

## Preconditions

- Test environment is dev or stage2, with the fix deployed.
- A load tool or script that can send parallel uploads (for example 50 and 170 concurrent requests).
- A way to poll the main process health endpoint every 0.5 s with a 2 s timeout.
- Test bucket `qa-burst` exists in a project on this environment.

---

## Test Data

| Field | Value |
|-------|-------|
| Bucket | qa-burst |
| File size | about 3 KB |
| Parallel uploads | 50 and 170 |
| Health check | poll every 0.5 s, 2 s timeout |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start polling the health endpoint and record the gap between answers | The health check answers within the timeout and baseline gaps are under 1 s |
| 2 | Send 50 parallel 3 KB uploads to `qa-burst` through the S3 `put_object` path | All 50 uploads succeed |
| 3 | Send 170 parallel 3 KB uploads to `qa-burst` through the S3 path | All 170 uploads succeed, with no health-check timeouts and no multi-second gaps |
| 4 | Send 50 parallel 3 KB uploads through the REST upload path | All 50 uploads succeed, with no health-check timeouts and no multi-second gaps |
| 5 | During step 3, open the platform UI in a second browser session and navigate between pages | Pages load normally and the user stays logged in |
| 6 | Check the main process restart count | The restart count is unchanged, so there was no liveness restart |

---

## Expected Final State

`qa-burst` holds the uploaded files. Delete the test bucket and files after the run.

---

## Pass/Fail Criteria

**Pass:**
- All uploads succeed.
- The health check never times out.
- The UI stays responsive.
- The main process does not restart.

**Fail:**
- The health check times out or shows multi-second gaps.
- The main process restarts.
- The UI becomes unresponsive or users are logged out during the burst.
- Any upload fails.

---

## Notes

- Background from the issue, measured with 50,000 buckets in storage and 170 parallel uploads:
  - Before the fix there was a 64 s health-check gap and a liveness restart.
  - After the fix there was a 6.4 s median upload time and a 0.9 s longest gap.
- This case does not require a high bucket count.
- Do not run on production.
