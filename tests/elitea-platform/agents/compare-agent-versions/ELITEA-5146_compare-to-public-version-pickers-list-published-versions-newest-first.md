---
id: ELITEA-5146
title: "Compare to Public Version — Pickers list only published public versions and all fork versions, newest first"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5146: Compare to Public Version — Pickers list only published public versions and all fork versions, newest first

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify which versions both pickers offer, and that a non-default pair can be compared. This also covers the issue's question about more than one published version.

**Coverage:**
- The Public version picker shows only versions with the Published status, newest first
- Unpublished versions, and the embedded versions of sub-agent copies, are excluded
- The Your version picker shows every version of the fork, newest first
- A chosen pair is reflected in the column headers

## Preconditions
- **User A** has published `PUB-Main` as `v1`, `v2` and `v3`, then unpublished `v2`.
- **User B** has a fork of `PUB-Main` with the local versions `base`, `v-local-1` and `v-local-2`.

## Test Data
| Field | Value |
|-------|-------|
| Public versions | `v1` (Published), `v2` (Unpublished), `v3` (Published) |
| Fork versions | `base`, `v-local-1`, `v-local-2` |
| Pair to compare | Your = `v-local-1`, Public = `v1` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the fork → ⋮ → **Compare to public version** | The dialog opens. Public version defaults to `v3` |
| 2 | Expand **Public version** | The options are `v3`, then `v1`. `v2` is not listed, and no version of a sub-agent copy (`PUB-Sub-B`, `PUB-Sub-C`) is listed |
| 3 | Expand **Your version** | The options are `v-local-2`, `v-local-1`, `base` (newest first), each showing its author and date |
| 4 | Select Your = `v-local-1` and Public = `v1`, then click **Compare** | The wizard opens |
| 5 | Check the column headers on **Instructions** | The left header is `v-local-1`, and the right header is `v1` with the suffix "public" |
| 6 | Check that the content matches the chosen versions | The left shows `v-local-1`'s instructions, and the right shows `v1`'s |

## Expected Final State
The pickers offer the right versions in newest-first order, and the comparison uses the selected pair.

## Teardown
- Optionally, republish `v2`

## Pass/Fail Criteria

**Pass:**
- Only published public versions are offered, the ordering is correct, and the selected pair is compared

**Fail:**
- An unpublished or embedded version is offered, the order is wrong, or the wizard compares versions other than the selected ones
