---
id: ELITEA-5379
title: "No credentials are exposed inside the code node sandbox"
priority: critical
type: security
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:sdk, feat:pipelines, nfr:security]
requirements: [EliteaAI/elitea_issues#7719]
---

# ELITEA-5379: No credentials are exposed inside the code node sandbox

**Module:** artifacts · **Priority:** critical · **Type:** security

---

## Preconditions

- User has a pipeline with one code node

---

## Test Data

| Field | Value |
|-------|-------|
| Code | print `os.environ`, `dir(elitea_client)` and `elitea_client.auth_token` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In the code node, print the environment variables and the attributes of `elitea_client` | Code is saved |
| 2 | Print `elitea_client.auth_token` | Code is saved |
| 3 | Add `elitea_client.list_artifacts("qa-7719")` and print the result | Code is saved |
| 4 | Run the pipeline and open the output | No project token, personal token or secret value appears; the artifact list is returned |

---

## Expected Final State

The sandbox holds no credentials, and artifact calls still work.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- No credential value is visible
- Artifact calls still succeed

**Fail:**
- Any step produces an error or unexpected result
- Any token or secret appears in output
- Artifact calls stop working

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC11
