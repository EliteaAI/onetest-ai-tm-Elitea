---
id: ELITEA-5072
title: "Verify card order and card indicators on Agents, Skills and Pipelines pages"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7565, EliteaAI/elitea_issues#7560]
---
# ELITEA-5072: Verify card order and card indicators on Agents, Skills and Pipelines pages

## Preconditions

- User is logged in to `{{base_url}}`
- In the selected project, the section being checked has entities created at different times, including:
  - at least two pinned entities and several unpinned ones
  - an entity forked from another entity
  - an entity placed in a folder
  - an entity with one tag and an entity with more tags than fit on the card (usually more than 2–3)
  - a published entity
  - an entity with several authors
- A project with no entities of the section type, to check the empty state
- Card view is selected

## Test Data

**Card order**

| Position | Entities | Order inside the group |
|----------|----------|------------------------|
| Top | Pinned entities | By creation date, newest first |
| Below | Unpinned entities | By creation date, newest first |

**Card indicators**

| Indicator | Place on the card | Shown when | Hover tooltip |
|-----------|-------------------|------------|---------------|
| Author avatars | Bottom left | Always (several avatars for several authors) | — |
| Fork icon | Bottom row, after the avatars | Entity is forked | "Forked from - {original entity}" |
| Folder icon | Bottom row, after the avatars | Entity is in a folder | Folder name |
| Tags | Bottom row, after the icons | Entity has tags | — |
| "+N" | After the last visible tag | More tags than can be visible on the card; usually 2–3 tags are shown, then "+N" | N = number of tags not shown; clicking opens the tag list |
| Published icon | Top right, next to the name | Entity is published | "Published" |
| Pin icon (filled) | Bottom right | Entity is pinned | — |
| Pin icon (outline) and move-to-folder icon | Bottom right | Shown on hover for an unpinned entity | — |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Agents** from **Explore** | Pinned agents are shown first, then unpinned agents; inside each group the newest agent is first |
| 2 | Create a new agent with **+ Add** and go back to the list | The new agent is the first unpinned card, right after the pinned ones |
| 3 | Pin an unpinned agent from its card | The agent moves to the pinned group at the top in the creation-date position; the pin icon is filled |
| 4 | Unpin it | The agent returns to the unpinned group in its creation-date position; the filled pin icon is no longer shown |
| 5 | Find the forked agent and hover the fork icon | The fork icon is shown in the bottom row; the tooltip shows the original agent's name |
| 6 | Find the agent in a folder and hover the folder icon | The folder icon is shown in the bottom row; the tooltip shows the folder name |
| 7 | Find the agent with one tag | The tag name is shown in the bottom row |
| 8 | Find the agent with more tags than can be visible on the card | The first tags that fit (usually 2–3) are shown, followed by "+N", where N is the number of tags not shown |
| 9 | Click "+N" | The tag list opens; the tags not shown on the card are listed, and their number equals N |
| 10 | Find the published agent and hover the published icon | The icon is shown at the top right of the card; the tooltip reads "Published" |
| 11 | Hover an unpinned agent's card | The outline pin icon and the move-to-folder icon appear at the bottom right |
| 12 | Check agents without a fork, folder, tag or publication | Only the icons that apply are shown |
| 13 | Open the section in the project with no entities of that type | The empty state is shown instead of cards |
| 14 | Repeat steps 1–13 for **Skills** and **Pipelines** | The same order, indicators and empty state; Pipelines cards also show the fork and published icons when they apply |

## Expected Final State

Cards are ordered by pinned state and creation date, and each card shows the indicators that apply to it.

## Pass/Fail Criteria

**Pass:**
- Pinned entities are at the top; within each group the newest is first; a new entity appears right after the pinned ones
- Fork, folder, tag, "+N", published and pin indicators appear only when they apply, with the tooltips from the Test Data
- "+N" matches the number of tags not shown
- A section with no entities shows the empty state

**Fail:**
- The order ignores pinned state or creation date
- An indicator is missing, shown for an entity it doesn't apply to, or has the wrong tooltip
- "+N" shows a wrong count, or tags overflow the card instead of being collapsed
- An empty section shows a blank page or an error instead of the empty state
