---
id: ELITEA-5057
title: "Verify New chat and + Add create the right item on section pages and Explore stays highlighted"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7564, EliteaAI/elitea_issues#7560]
---
# ELITEA-5057: Verify New chat and + Add create the right item on section pages and Explore stays highlighted

## Preconditions

- User is logged in to `{{base_url}}`
- The selected project has at least one existing item in the section being checked
- The sidebar is expanded

## Test Data

**Controls**

| Control | Place | Action |
|---------|-------|--------|
| **+** (tooltip "New chat") | Left sidebar / rail, below the project avatar | Always creates a new chat, on any page |
| **+ Add** (tooltip "Add {entity}") | Top right of the section page, right of the search field | Creates an entity of the current section only |

**+ Add per section**

| Section | + Add type | Tooltip | Options |
|---------|------------|---------|---------|
| Agents | With dropdown arrow | Add agent | New, Import from file, Build with AI |
| Skills | With dropdown arrow | Add skill | New, Import from file, Build with AI |
| Pipelines | With dropdown arrow | Add pipeline | New, Import from file, Build with AI |
| Toolkits & Indexes | Direct button, no arrow | Names the entity | Opens the create flow directly |
| MCPs | Direct button, no arrow | Add MCP | Opens the create flow directly |
| Applications | Direct button, no arrow | Names the entity | Opens the create flow directly |
| Credentials | Direct button, no arrow | Add credential | Opens the create flow directly |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a section from **Explore** | The section page opens, the sidebar collapses and the **Explore** icon is highlighted |
| 2 | Look at the top right of the page | The view switch, the search field with the filter icon and **+ Add** are shown in this order; **+ Add** has a dropdown arrow or not, as in the Test Data |
| 3 | Hover **+ Add** | The tooltip names the current section's entity, as in the Test Data |
| 4 | Click **+ Add** | For a section with a dropdown, the options from the Test Data are shown; for a direct button, the create flow opens right away |
| 5 | For a section with a dropdown, select the first option | The create page of that section's entity opens; the sidebar stays collapsed and **Explore** stays highlighted |
| 6 | Leave the create page without saving and open an existing item from the list | The item's page opens; the sidebar stays collapsed and **Explore** stays highlighted |
| 7 | Hover **Explore** | The list opens with the current section highlighted |
| 8 | Click the **+** icon in the rail (tooltip "New chat") | A new empty chat opens; no entity of the section is created and no create page opens |
| 9 | Repeat steps 1–8 for every section in the Test Data | Each section behaves as in its row |
| 10 | Open a section again and expand the sidebar with the expand button | No chat is highlighted in the history |

## Expected Final State

The sidebar **+** always creates a chat, **+ Add** creates the section's entity, and Explore is highlighted on every page inside a section.

## Pass/Fail Criteria

**Pass:**
- The sidebar **+** creates only a chat on every page
- **+ Add** has the dropdown or direct type, tooltip and options from the Test Data, and opens the create flow of the current section's entity
- Explore and the current section stay highlighted on item and create pages; the sidebar doesn't change state by itself

**Fail:**
- The sidebar **+** opens an entity create flow, or **+ Add** creates the wrong entity type
- A direct-button section shows a dropdown arrow, Import or Build with AI, or a dropdown section is missing an option
- Explore stops being highlighted, the wrong section is highlighted, or a chat is selected automatically
