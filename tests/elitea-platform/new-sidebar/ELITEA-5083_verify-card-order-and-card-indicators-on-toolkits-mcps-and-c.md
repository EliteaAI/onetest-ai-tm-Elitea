---
id: ELITEA-5083
title: "Verify card order and card indicators on Toolkits & Indexes, MCPs and Credentials pages"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7569, EliteaAI/elitea_issues#7560]
---
# ELITEA-5083: Verify card order and card indicators on Toolkits & Indexes, MCPs and Credentials pages

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has resources created at different times on each page; where possible, some are pinned, some are in a folder and some are not
- At least one toolkit with indexes and one toolkit without indexes
- Card view is selected

## Test Data

**Card order**

| Position | Resources | Order inside the group |
|----------|-----------|------------------------|
| Top | Pinned resources | By creation date, newest first |
| Below | Unpinned resources | By creation date, newest first |

**Card indicators**

| Indicator | Toolkits & Indexes | MCPs | Credentials | Shown when |
|-----------|--------------------|------|-------------|------------|
| Author avatar | Bottom left | Bottom left | Bottom left | Always |
| Type label | Toolkit type, e.g. Jira, Confluence, Artifact, GitHub | **Remote** or **Local** | Credential type, e.g. GitHub, Ado, Tavily | Always |
| Indexes count | "Indexes: N" under the name; "Indexes: 0" when there are no indexes | — | — | Always, on toolkits that support indexes |
| Folder icon | Bottom row, after the avatar | Bottom row, after the avatar | Bottom row, after the avatar | Only if the resource is in a folder; tooltip shows the folder name |
| Pin icon (filled) | Bottom right | Bottom right | Bottom right | Only if the resource is pinned |
| Pin icon (outline) and move-to-folder icon | Bottom right on hover | Bottom right on hover | Bottom right on hover | Unpinned resource |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Toolkits & Indexes** from **Explore** | Pinned toolkits are shown first, then unpinned ones; inside each group the newest is first |
| 2 | Look at the cards | Each card shows the author avatar and the toolkit type label |
| 3 | Check a toolkit with indexes and a toolkit without indexes | The first shows "Indexes: N" with the number of its indexes; the second shows "Indexes: 0" |
| 4 | Find a toolkit in a folder, if any, and hover the folder icon | The folder icon is shown only on toolkits in a folder; the tooltip shows the folder name |
| 5 | Find a pinned toolkit, if any | The filled pin icon is shown only on pinned toolkits |
| 6 | Pin an unpinned toolkit, then unpin it | It moves to the pinned group at the top, then back to its creation-date position |
| 7 | Create a toolkit with **+ Add** and go back to the list | The new toolkit is the first unpinned card |
| 8 | Open **MCPs** and repeat steps 1, 2 and 4–7 | The type label is **Remote** or **Local** on every card; the same order, folder and pin rules apply |
| 9 | Open **Credentials** and repeat steps 1, 2 and 4–7 | Each card shows the author and the credential type; the same order, folder and pin rules apply |
| 10 | Check resources that are not in a folder and not pinned | No folder icon and no filled pin icon are shown |

## Expected Final State

Cards are ordered by pinned state and creation date and show only the indicators that apply.

## Pass/Fail Criteria

**Pass:**
- Pinned resources are at the top; within each group the newest is first
- The type label matches the resource type (Remote / Local for MCPs)
- Toolkits show "Indexes: N", including "Indexes: 0"
- Folder and pin icons appear only when the resource is in a folder or pinned, on all three pages

**Fail:**
- The order ignores pinned state or creation date
- A card has no type label, or a wrong one
- The indexes count is missing or wrong, or is hidden when it is 0
- A folder or pin icon is shown on a resource that is not in a folder or not pinned
