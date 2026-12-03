---
id: ELITEA-5389
title: "Artifact toolkit index results include the bucket and object path"
priority: medium
type: functional
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, feat:indexer, feat:toolkits]
requirements: [EliteaAI/elitea_issues#6962]
---

# ELITEA-5389: Artifact toolkit index results include the bucket and object path

**Module:** artifacts · **Priority:** medium · **Type:** functional

---

## Preconditions

- Bucket `qa-6962` contains `root.md` and `docs/sub.md`
- An Artifact toolkit on bucket `qa-6962` with indexing enabled

---

## Test Data

| Field | Value |
|-------|-------|
| Bucket | `qa-6962` |
| Files | `root.md`, `docs/sub.md` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run **index data** on the toolkit and wait | Indexing completes successfully |
| 2 | Search the index for text that is only in `docs/sub.md` | A result is returned |
| 3 | Open the result's JSON output | It includes the bucket name `qa-6962` and the object path `docs/sub.md` |

---

## Expected Final State

Index results can be traced back to their bucket and file.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- Bucket and object path are present

**Fail:**
- Any step produces an error or unexpected result
- Source location is missing or wrong

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC25
