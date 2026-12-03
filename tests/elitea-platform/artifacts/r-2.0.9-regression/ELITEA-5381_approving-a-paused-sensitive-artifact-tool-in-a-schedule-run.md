---
id: ELITEA-5381
title: "Approving a paused sensitive Artifact tool in a schedule runs it once and does not re-pause"
priority: critical
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, feat:schedules, feat:workflow]
requirements: [EliteaAI/elitea_issues#7538]
---

# ELITEA-5381: Approving a paused sensitive Artifact tool in a schedule runs it once and does not re-pause

**Module:** artifacts · **Priority:** critical · **Type:** regression

---

## Preconditions

- Team project
- Artifact toolkit `qa-sch-artifact` with `delete_file` on the Sensitive Action Tools list
- Agent `QA-SCH Agent Artifact` uses the toolkit
- A schedule on the agent with the approval rule **Pause and ask me**
- Bucket `qa-sch` contains `to-delete.txt`

---

## Test Data

| Field | Value |
|-------|-------|
| Prompt | `Delete to-delete.txt from bucket qa-sch, then answer DONE.` |
| Sensitive tool | `delete_file` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Test run the schedule with the prompt | The run starts |
| 2 | Wait until the run pauses | Status **Waiting for approval**; one pause for `delete_file` |
| 3 | Open the run's chat and **Approve** the call | The tool runs |
| 4 | Wait for the run to finish | The run continues without pausing again for the same call and ends **Success** |
| 5 | Open bucket `qa-sch` | `to-delete.txt` is gone |

---

## Expected Final State

The approved tool ran exactly once and the run completed.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- One pause, one execution, run Success, file deleted

**Fail:**
- Any step produces an error or unexpected result
- The run pauses again for the same call after approval
- The file is still present

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC15
