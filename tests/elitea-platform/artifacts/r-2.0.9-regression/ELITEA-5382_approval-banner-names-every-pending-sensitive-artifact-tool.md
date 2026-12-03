---
id: ELITEA-5382
title: "Approval banner names every pending sensitive Artifact tool"
priority: high
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, feat:schedules]
requirements: [EliteaAI/elitea_issues#7432]
---

# ELITEA-5382: Approval banner names every pending sensitive Artifact tool

**Module:** artifacts · **Priority:** high · **Type:** regression

---

## Preconditions

- Artifact toolkit with `create_file` and `delete_file` both on the Sensitive Action Tools list
- A schedule on an agent with the toolkit, approval rule **Pause and ask me**

---

## Test Data

| Field | Value |
|-------|-------|
| Prompt | `Create qa-7432.txt with text x in bucket qa-sch, then delete it.` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Test run the schedule so `create_file` and `delete_file` are requested in the same turn | The run pauses |
| 2 | Open the waiting run | The banner names every pending tool, e.g. `Artifact · create_file, Artifact · delete_file` |
| 3 | Check the banner text | No generic "(+1 more)" replaces the tool names |

---

## Expected Final State

The user can see every tool they are approving.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- All pending tool names are listed

**Fail:**
- Any step produces an error or unexpected result
- Only the first tool is named
- "(+N more)" is shown instead of names

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC16
