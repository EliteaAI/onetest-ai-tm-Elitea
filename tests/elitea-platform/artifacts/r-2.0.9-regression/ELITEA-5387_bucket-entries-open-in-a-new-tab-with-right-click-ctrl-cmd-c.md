---
id: ELITEA-5387
title: "Bucket entries open in a new tab with right-click, Ctrl/Cmd-click and middle-click"
priority: medium
type: functional
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:frontend, nfr:usability]
requirements: [EliteaAI/elitea_issues#7642]
---

# ELITEA-5387: Bucket entries open in a new tab with right-click, Ctrl/Cmd-click and middle-click

**Module:** artifacts · **Priority:** medium · **Type:** functional

---

## Preconditions

- User has buckets `qa-7642-a` and `qa-7642-b`

---

## Test Data

| Field | Value |
|-------|-------|
| Buckets | `qa-7642-a`, `qa-7642-b` |
| Inputs | right-click; Ctrl/Cmd-click; middle-click |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | On the Artifacts page, right-click bucket `qa-7642-a` | The context menu offers **Open in new tab** |
| 2 | Ctrl/Cmd-click bucket `qa-7642-b` | The bucket opens in a new browser tab |
| 3 | Middle-click bucket `qa-7642-a` | The bucket opens in a new browser tab |
| 4 | Switch to each new tab | Each tab shows the correct bucket in the same project; the original tab is unchanged |

---

## Expected Final State

Buckets can be opened in new tabs like other navigation items.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- All three inputs open the correct bucket in a new tab

**Fail:**
- Any step produces an error or unexpected result
- No Open in new tab option
- A new tab opens the wrong bucket or project

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC22
