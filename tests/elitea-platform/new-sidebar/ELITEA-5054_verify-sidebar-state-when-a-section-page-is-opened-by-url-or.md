---
id: ELITEA-5054
title: "Verify sidebar state when a section page is opened by URL or reloaded"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7564, EliteaAI/elitea_issues#7560]
---
# ELITEA-5054: Verify sidebar state when a section page is opened by URL or reloaded

## Preconditions

- User is logged in to `{{base_url}}`
- The URL of any Explore section page is known

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Section URL | Link of any Explore section page |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Paste the section URL in a new tab | The section page opens; the sidebar state follows the design, and the **Explore** icon is highlighted |
| 2 | Reload the section page | The page reloads; no chat is selected and the sidebar doesn't switch state unexpectedly |
| 3 | Click **Explore**, point to a section, right-click it and choose **Open link in new tab**, then return to the original tab | The section opens in a new tab; the original tab's page and sidebar state are unchanged |
| 4 | In the new tab, check the sidebar | The section page is shown and **Explore** is highlighted |
| 5 | Use the browser Back and Forward buttons between two section pages | The correct page opens each time; no chat is selected |

## Expected Final State

Opening sections by link, reload or browser history keeps a consistent sidebar.

## Pass/Fail Criteria

**Pass:**
- Section pages open by URL, reload and Back/Forward with Explore highlighted and no chat selected
- A new tab doesn't change the original tab's sidebar

**Fail:**
- The wrong page opens, a chat is selected, or the original tab's sidebar changes
