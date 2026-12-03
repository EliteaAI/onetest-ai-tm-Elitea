---
id: ELITEA-5385
title: "The user who starts a test run as themselves can approve it from Run History"
priority: high
type: regression
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:frontend, feat:schedules]
requirements: [EliteaAI/elitea_issues#7798]
---

# ELITEA-5385: The user who starts a test run as themselves can approve it from Run History

**Module:** artifacts · **Priority:** high · **Type:** regression

---

## Preconditions

- Team project; the **editor** owns a schedule on `QA-SCH Agent Artifact` with rule **Pause and ask me**
- `delete_file` is a sensitive tool
- A run of the schedule is waiting for approval

---

## Test Data

| Field | Value |
|-------|-------|
| Action | **Start a new run as yourself** |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the admin, open the waiting run and click **Start a new run as yourself** | Toast "Test run started as you" |
| 2 | Open **Agents → QA-SCH Agent Artifact → Run History** and open the new run (Event **Test**) | Status **Awaiting approval** |
| 3 | Check the "Sensitive Action Authorization Required" card | **Authorize**, **Block** and **Block with Comment** are enabled |
| 4 | Click **Authorize** | The run continues and finishes |

---

## Expected Final State

The admin decided their own test run from Run History.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- Decision buttons are enabled for the run's starter and the run completes

**Fail:**
- Any step produces an error or unexpected result
- The buttons are disabled for the starter

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC19
