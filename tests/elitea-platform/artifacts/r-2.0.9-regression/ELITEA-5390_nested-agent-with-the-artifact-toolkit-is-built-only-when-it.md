---
id: ELITEA-5390
title: "Nested agent with the Artifact toolkit is built only when it is called"
priority: medium
type: functional
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, feat:agents, nfr:performance]
requirements: [EliteaAI/elitea_issues#7759]
---

# ELITEA-5390: Nested agent with the Artifact toolkit is built only when it is called

**Module:** artifacts · **Priority:** medium · **Type:** functional

---

## Preconditions

- Parent agent with two sub-agents; sub-agent `qa-7759-art` has the Artifact toolkit on bucket `qa-7759`

---

## Test Data

| Field | Value |
|-------|-------|
| Sub-agent | `qa-7759-art` |
| File | `lazy.txt` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Ask the parent a question that needs no sub-agent | The parent answers; the trace shows `qa-7759-art` was not built |
| 2 | Ask the parent to have `qa-7759-art` create `lazy.txt` in bucket `qa-7759` | The sub-agent is built and calls `create_file` |
| 3 | Open **Artifacts** → `qa-7759` | `lazy.txt` is present |

---

## Expected Final State

The sub-agent is built on demand and its Artifact tools still work.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- No build when not called; file created when called

**Fail:**
- Any step produces an error or unexpected result
- The sub-agent is built eagerly
- The file is not created

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC26
