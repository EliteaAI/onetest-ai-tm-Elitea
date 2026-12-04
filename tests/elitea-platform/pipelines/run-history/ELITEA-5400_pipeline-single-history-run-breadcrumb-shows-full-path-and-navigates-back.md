---
id: ELITEA-5400
title: "Pipeline — single History run breadcrumb shows the full path and each segment navigates back"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
size: S
tags: [r-2.0.9, feat:run_history, feat:pipelines, nfr:usability]
requirements: ["EliteaAI/elitea_issues#7800"]
---

# ELITEA-5400: Pipeline — single History run breadcrumb shows the full path and each segment navigates back

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify that when a single run is opened from a pipeline's History, the breadcrumb shows the full path (pipeline test page → History List → [Run]), and that each parent segment takes the user back to the right page. This checks that the agent fix also works for pipelines.

---

## Preconditions

- User is logged in to `{{base_url}}`
- A pipeline exists with at least 2 runs in its History (run the pipeline twice if needed)

---

## Test Data

| Field | Value |
|-------|-------|
| Pipeline | any pipeline with ≥ 2 history runs |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the pipeline and go to its run (test) page | The pipeline run page opens |
| 2 | Open the History list | The History List view shows the past runs |
| 3 | Open one run | The single run view opens with that run's messages / node outputs |
| 4 | Look at the breadcrumb in the top-left corner | The breadcrumb shows the full path: `[Test page segment]` → `History List` → `[Run name/ID]`. The first segment uses pipeline wording (or the same wording as agents), and the last segment matches the opened run |
| 5 | Click the `History List` segment | The History List view opens with all runs |
| 6 | Open a different run | The last breadcrumb segment updates to the second run |
| 7 | Click the first (test page) segment | The pipeline run page opens. The Flow / YAML tabs still work, and History is not open |

---

## Expected Final State

The pipeline single run view shows the full breadcrumb, and its parent segments open the History List and the pipeline run page.

---

## Pass/Fail Criteria

**Pass:**
- The full 3-segment breadcrumb is shown for pipeline runs
- The last segment matches the opened run
- Each parent segment opens the correct page

**Fail:**
- The breadcrumb shows only the run (the fix works only for agents)
- A segment opens an agent page, a wrong page, or nothing
