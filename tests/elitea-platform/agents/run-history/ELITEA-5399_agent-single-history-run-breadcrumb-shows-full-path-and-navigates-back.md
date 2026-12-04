---
id: ELITEA-5399
title: "Agent — single History run breadcrumb shows Test Agent / History List / [Run] and each segment navigates back"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
size: S
tags: [r-2.0.9, feat:run_history, feat:agents, nfr:usability]
requirements: ["EliteaAI/elitea_issues#7800"]
---

# ELITEA-5399: Agent — single History run breadcrumb shows Test Agent / History List / [Run] and each segment navigates back

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify that when a single run is opened from an agent's History, the breadcrumb shows the full path (Test Agent → History List → [Run]), and that the "History List" and "Test Agent" segments take the user back to the right pages.

---

## Preconditions

- User is logged in to `{{base_url}}`
- An agent exists with at least 2 runs in its History (run the agent twice with different inputs if needed)

---

## Test Data

| Field | Value |
|-------|-------|
| Agent | any agent with ≥ 2 history runs |
| Run 1 input | `Say hello` |
| Run 2 input | `Say goodbye` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the agent and go to its test (chat) page | The agent test page opens |
| 2 | Open the History list | The History List view shows the past runs |
| 3 | Open one run (for example, the "Say hello" run) | The single run view opens with that run's messages |
| 4 | Look at the breadcrumb in the top-left corner | The breadcrumb shows the full path: `Test Agent` → `History List` → `[Run name/ID]`. The last segment matches the opened run |
| 5 | Click the `History List` segment | The History List view opens with all runs. The single run view is closed |
| 6 | Open a different run (for example, the "Say goodbye" run) | The breadcrumb updates. The last segment now shows the second run, and the earlier segments stay the same |
| 7 | Click the `Test Agent` segment | The agent test (chat) page opens. History is not open |
| 8 | Open History again and open any run, then reload the page (F5) | After reload, the same run is shown and the breadcrumb still shows the full 3-segment path |

---

## Expected Final State

The single run view always shows the 3-segment breadcrumb. "History List" opens the run list and "Test Agent" opens the agent test page.

---

## Pass/Fail Criteria

**Pass:**
- The breadcrumb shows `Test Agent` → `History List` → `[Run]` for every opened run
- The last segment matches the opened run
- `History List` and `Test Agent` each open the correct page
- The breadcrumb is still correct after a page reload

**Fail:**
- The breadcrumb shows only the run, or a segment is missing
- A segment is not clickable or opens the wrong page
- The breadcrumb shows the wrong run or is lost after reload
