---
id: ELITEA-5145
title: "Compare to Public Version — Comparison is read-only and changes neither the fork nor the public agent"
priority: critical
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177", "EliteaAI/elitea_issues#7816"]
---

# ELITEA-5145: Compare to Public Version — Comparison is read-only and changes neither the fork nor the public agent

**Module:** agents · **Priority:** critical · **Type:** functional

**Objective:** Verify that the public compare mode offers no editing or saving, and that opening it writes nothing to the fork or the public agent.

**Coverage:**
- Every step of the public mode is read-only on both sides
- No new version, and no change to the fork or the public agent

## Preconditions
- Current behavior (EliteaUI PR #1553): both sides are read-only. Enhancement EliteaAI/elitea_issues#7816 proposes making your side editable. Update this case when it ships.
- The setup from ELITEA-5144: a fork of `PUB-Main` with a local edit, and `PUB-Main` `v2` published.
- Note down the fork's version list and its current field values before starting.

## Test Data
| Field | Value |
|-------|-------|
| Fork | `PUB-Main` (User B's project) |
| Public agent | `PUB-Main` (public catalog, User A) |
| API check (optional) | `GET {{base_url}}/api/v2/elitea_core/application/prompt_lib/<project_id>/<fork_id>`, then compare `versions` and `version_details` before and after |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open ⋮ → **Compare to public version**, pick a public version that differs, and click **Compare** | The wizard opens |
| 2 | On **Instructions**, try to type into the left and right text areas | Neither side is editable, and no Save button is shown on either side |
| 3 | On **User Interaction**, try to edit the welcome message and starters on both sides | Not editable, and there are no Save buttons |
| 4 | On **Tools** and **Sub-agents**, look for edit or save controls | None. Sub-agent rows only expand and collapse |
| 5 | Close the dialog with the X button | It closes without an unsaved-changes warning |
| 6 | Reload the fork and open its version list | The version list is unchanged, and no new version was created |
| 7 | Check the fork's instructions, welcome message, starters and tools | They are identical to the values noted before |
| 8 | As User A, open `PUB-Main` in the public catalog and in the author's project | No new version, and the content is unchanged |

## Expected Final State
The comparison was view-only. Both the fork and the public agent are exactly as they were before.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- No editable field or Save action is in public mode, and nothing changes after closing

**Fail:**
- Any field can be edited or saved, a version is created, or data changes on either agent
