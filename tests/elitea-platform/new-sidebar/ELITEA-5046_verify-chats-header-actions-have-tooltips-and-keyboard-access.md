---
id: ELITEA-5046
title: "Verify Chats header icon actions have tooltips and keyboard access"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7560, EliteaAI/elitea_issues#7563]
---
# ELITEA-5046: Verify Chats header icon actions have tooltips and keyboard access

## Preconditions

- User is logged in to `{{base_url}}`
- Sidebar is expanded

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| Header actions | Search, Create folder, Import chat |
| Themes | Dark and light |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Look at the header next to **Chats** | Three icon-only buttons are shown with no text labels |
| 2 | Hover each icon | A tooltip with the action name is shown for each |
| 3 | Move through the icons with the keyboard (Tab) | Each icon gets a visible focus, and its name is available to a screen reader |
| 4 | Activate each icon with Enter or Space | **Search**, **Create folder** and **Import chat** start as with a click |
| 5 | Switch the theme and repeat steps 1–2 | Icons and tooltips are readable in both dark and light themes |

## Expected Final State

Header actions are discoverable and usable by mouse and keyboard.

## Pass/Fail Criteria

**Pass:**
- Every icon has a tooltip and a visible focus, and works with the keyboard

**Fail:**
- A tooltip or accessible name is missing, focus is not visible, or an action can't be used by keyboard
