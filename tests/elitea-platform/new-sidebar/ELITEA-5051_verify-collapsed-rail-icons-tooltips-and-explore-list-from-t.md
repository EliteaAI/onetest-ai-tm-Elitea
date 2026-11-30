---
id: ELITEA-5051
title: "Verify collapsed rail icons, tooltips and the Explore list from the rail"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7564, EliteaAI/elitea_issues#7560]
---
# ELITEA-5051: Verify collapsed rail icons, tooltips and the Explore list from the rail

## Preconditions

- User is logged in to `{{base_url}}`
- Any section page opened from Explore, so the sidebar is collapsed

## Test Data

| Rail item (top to bottom) | Icon | Tooltip / action |
|---------------------------|------|------------------|
| Logo | Elitea logo | — |
| Expand button | Chevron pointing right, on the rail edge | Expands the sidebar |
| Project | Project avatar | Opens the project selector |
| New chat | Plus in a circle | "New chat"; always creates a chat, on any page |
| Artifacts | Document icon | "Artifacts"; opens Artifacts |
| Explore | Compass icon | Opens the section list |
| Chats | Chats icon | "Chats"; expands the sidebar |
| Bottom row | Settings gear, Help (?), Support Assistant | Existing actions |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Look at the collapsed rail | The items from the Test Data are shown as icons only, with no names, chat history or folders |
| 2 | Hover each icon | A tooltip with its name is shown |
| 3 | Check the **Explore** icon on the section page | It is highlighted as selected |
| 4 | Hover the **Explore** icon | The section list opens next to the rail, and the current section is highlighted in it |
| 5 | Move the pointer onto the list, then away from both | The list stays open on the list and closes after leaving both |
| 6 | Click the **Explore** icon, then click outside the list | The list opens on click and closes on the outside click |
| 7 | Open the list again and press **Escape** | The list closes |
| 8 | Tab to the **Explore** icon, press Enter, move through the list with the arrow keys and press Enter on a section | The section page opens, the list closes and the sidebar stays collapsed |
| 9 | On the section page, click the **+** icon in the rail (tooltip "New chat") | A new empty chat opens; no entity of the current section is created and no create page opens |
| 10 | Switch the theme and repeat steps 1–4 | The rail and the list are readable in dark and light themes |

## Expected Final State

The collapsed rail gives access to every main action through icons.

## Pass/Fail Criteria

**Pass:**
- All rail icons are shown in order with tooltips and work
- The Explore list opens and closes from the rail by hover, click and keyboard

**Fail:**
- An icon (including Chats) is missing, has no tooltip, or doesn't work
- The Explore list doesn't open from the rail, doesn't close, or can't be used with the keyboard
