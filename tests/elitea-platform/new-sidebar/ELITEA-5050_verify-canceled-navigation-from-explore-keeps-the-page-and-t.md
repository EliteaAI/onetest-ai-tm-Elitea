---
id: ELITEA-5050
title: "Verify canceled navigation from Explore keeps the page and the sidebar expanded"
priority: critical
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7564, EliteaAI/elitea_issues#7560]
---
# ELITEA-5050: Verify canceled navigation from Explore keeps the page and the sidebar expanded

## Preconditions

- User is logged in to `{{base_url}}`
- The sidebar is expanded

## Test Data

| # | Blocking condition | Where |
|---|--------------------|-------|
| 1 | Unsaved changes | Edit page of any entity (agent, pipeline, etc.) without saving |
| 2 | Active response | A chat while the model is still answering |

## Steps

| # | Action | Expected Result |
|---|--------------------|-----------------|
| 1 | Create the blocking condition from Test Data row 1 | The page shows unsaved changes |
| 2 | Open **Explore** and select any section | The existing leave-confirmation dialog appears; the page doesn't change |
| 3 | Cancel the dialog | The same page stays open with the unsaved changes; the sidebar stays expanded and doesn't collapse |
| 4 | Select the section again and confirm leaving | The section page opens and the sidebar collapses |
| 5 | Repeat steps 2–4 for Test Data row 2 | Cancel keeps the chat open, the answer keeps streaming and the sidebar stays expanded; confirm opens the section and collapses the sidebar |
| 6 | Repeat steps 2–3 with the sidebar collapsed, opening **Explore** from the rail | Cancel keeps the page and the sidebar stays collapsed |

## Expected Final State

The sidebar changes state only after navigation really happens.

## Pass/Fail Criteria

**Pass:**
- Canceling keeps the current page, its work and the sidebar state
- Confirming opens the section and collapses the sidebar

**Fail:**
- The sidebar collapses even though navigation was canceled
- Unsaved work or the streaming answer is lost after canceling
