---
id: ELITEA-5151
title: "Compare to Public Version — Available on every local version of a fork and defaults to the open version"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5151: Compare to Public Version — Available on every local version of a fork and defaults to the open version

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify that the public parent is still found when the open version is a later local version (not the one the fork created), and that Your version follows the open version.

**Coverage:**
- The menu item is available on the base, on new local versions, and on the latest version
- Your version defaults to the open version
- An older local version can be compared with the newest public version

## Preconditions
- **User B** has a fork of `PUB-Main` and saved 2 new versions with local changes: `v-local-1` (instructions + `L1`) and `v-local-2` (instructions + `L2`).

## Test Data
| Field | Value |
|-------|-------|
| Fork versions | `base` (from the fork), `v-local-1`, `v-local-2` |
| Markers | `L1`, `L2` in the instructions |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the fork with `base` selected and open the version menu | **Compare to public version** is shown |
| 2 | Switch to `v-local-1` and open the version menu | The item is shown |
| 3 | Switch to `v-local-2` and open the version menu | The item is shown |
| 4 | With `v-local-2` open, click **Compare to public version** | Your version = `v-local-2` |
| 5 | Change Your version to `v-local-1` and click **Compare** | The left Instructions column contains `L1` and does not contain `L2` |
| 6 | Close the dialog. Check the editor | `v-local-2` is still the open version, and the editor content is unchanged |

## Expected Final State
The feature works from any version of the fork, and the open version in the editor is not affected.

## Teardown
- None

## Pass/Fail Criteria

**Pass:**
- The item is visible on all versions, the default matches the open version, and the selected older version is compared

**Fail:**
- The item disappears on new local versions, or a wrong default or wrong content is compared
