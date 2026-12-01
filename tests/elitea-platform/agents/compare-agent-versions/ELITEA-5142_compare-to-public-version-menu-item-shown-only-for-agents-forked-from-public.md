---
id: ELITEA-5142
title: "Compare to Public Version — Menu item is shown only for agents forked from a public agent"
priority: critical
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5142: Compare to Public Version — Menu item is shown only for agents forked from a public agent

**Module:** agents · **Priority:** critical · **Type:** functional

**Objective:** Verify that the version menu offers **Compare to public version** only for a classic agent that was forked from a public agent, and only in the project view.

**Coverage:**
- The item is shown for a fork of a public agent, next to **Compare versions**
- The item is hidden for a local (non-fork) agent, for any pipeline (including one forked from public), and in the public catalog view
- The behavior on a forked sub-agent is recorded

## Preconditions
- Logged in to `{{base_url}}` as **User B** with edit rights in a private project.
- **User A** has published `PUB-Main` (classic agent) with the sub-agents `PUB-Sub-B` and `PUB-Sub-C`, and a public pipeline `PUB-Pipe`.
- User B has forked `PUB-Main` and `PUB-Pipe` from the public catalog into their project.
- The project has a local agent `LOCAL-Parent` that is not a fork.
- Deviation from the issue text: #7178 describes "Save Version from Public". The implementation (EliteaUI PR #1553) ships a read-only **Compare to public version** instead. This case follows the implementation.

## Test Data
| Field | Value |
|-------|-------|
| Agents page | `{{base_url}}/app/agents` |
| Pipelines page | `{{base_url}}/app/pipelines` |
| Forked agent | `PUB-Main` (fork in User B's project) |
| Forked sub-agent | `PUB-Sub-B` (created by the fork) |
| Non-fork agent | `LOCAL-Parent` |
| Forked pipeline | `PUB-Pipe` (fork) |
| Menu item label | `Compare to public version` |
| Visibility rule (code) | classic agent, not public view, saved, and the version meta has `parent_entity_id` with `parent_project_id` = the public project |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the forked `PUB-Main` and click the version menu (⋮) in the agent header | The menu opens |
| 2 | Look at the version management items | **Compare to public version** is listed with the compare icon, next to **Compare versions** |
| 3 | Close the menu. Open `LOCAL-Parent` and open its version menu | **Compare versions** is listed (if it has 2+ versions). **Compare to public version** is not listed |
| 4 | Open the forked pipeline `PUB-Pipe` and open its version menu | **Compare to public version** is not listed |
| 5 | Open `PUB-Main` from the public catalog (Agents → public view) and open its menu | **Compare to public version** is not listed |
| 6 | Open the forked sub-agent `PUB-Sub-B` and open its version menu | Record whether the item is shown. Its version meta also records a public parent, so the item is expected to be shown |
| 7 | Back on the forked `PUB-Main`, click **Compare to public version** | The "Compare with public version" dialog opens |

## Expected Final State
**Compare to public version** is offered only on agents in the project view whose versions record a public parent, and it opens the public compare dialog.

## Teardown
- None (keep the fork for the related cases)

## Pass/Fail Criteria

**Pass:**
- The item is present on the forked agent and opens the dialog
- The item is absent on the non-fork agent, the pipeline, and in the public view

**Fail:**
- The item is missing on the fork, or is shown on a non-fork agent, a pipeline, or in the public view
