---
id: ELITEA-5401
title: "Skill — single Run History entry breadcrumb shows the full path and each segment navigates back"
priority: medium
type: functional
module: skills
status: draft
execution_type: manual
size: S
tags: [r-2.0.9, feat:run_history, feat:skills, nfr:usability]
requirements: ["EliteaAI/elitea_issues#7800"]
---

# ELITEA-5401: Skill — single Run History entry breadcrumb shows the full path and each segment navigates back

**Module:** skills · **Priority:** medium · **Type:** functional

**Objective:** Verify that when a single run is opened from a skill's Run History, the breadcrumb shows the full path (skill test page → History List → [Run]), and that each parent segment takes the user back, the same way as for agents and pipelines.

---

## Preconditions

- User is logged in to `{{base_url}}`
- An own (not Catalog) skill exists with at least 2 runs in its Run History

---

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/skills/all/[skillId]/history` |
| Skill | any own skill with ≥ 2 history runs (for example, `uppercase-text-converter`) |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the skill and go to its run (test) page | The skill run page opens |
| 2 | Open Run History | The History List shows the past runs |
| 3 | Open one run | The single run view opens with that run's input and output |
| 4 | Look at the breadcrumb in the top-left corner | The breadcrumb shows the full path: `[Test page segment]` → `History List` → `[Run name/ID]`. The last segment matches the opened run |
| 5 | Click the `History List` segment | The Run History list opens with all runs |
| 6 | Open a different run, then click the first (test page) segment | The skill run page opens. History is not open |

---

## Expected Final State

The skill single run view shows the same full breadcrumb as agents and pipelines, and its parent segments open the correct pages.

---

## Pass/Fail Criteria

**Pass:**
- The full 3-segment breadcrumb is shown for skill runs
- The last segment matches the opened run
- Each parent segment opens the correct page

**Fail:**
- The breadcrumb shows only the run, or a segment is missing
- A segment opens a wrong page or nothing
