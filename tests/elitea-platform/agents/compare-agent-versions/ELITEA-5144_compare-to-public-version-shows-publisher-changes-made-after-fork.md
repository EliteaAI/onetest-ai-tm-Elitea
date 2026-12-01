---
id: ELITEA-5144
title: "Compare to Public Version — Shows the publisher's changes made after the fork alongside local edits"
priority: critical
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5144: Compare to Public Version — Shows the publisher's changes made after the fork alongside local edits

**Module:** agents · **Priority:** critical · **Type:** functional

**Objective:** Verify the epic's main use case. A user who forked a public agent and changed it locally can see what the publisher changed in a newer public version.

**Coverage:**
- Instructions, welcome message and chat starter differences between the fork and a newer public version
- Comparing against the version that was forked shows only the local edits

## Preconditions
- **User A** published `PUB-Main` `v1` with the instructions `You are PUB v1.`, the welcome message `Hello v1`, and the starters `Start A` and `Start B`.
- **User B** forked `PUB-Main` (from `v1`) into their project.

## Test Data
| Field | Value |
|-------|-------|
| Local edit (User B) | Instructions get the added line `LOCAL EDIT` |
| Publisher edit (User A, v2) | Instructions `You are PUB v2.`, welcome message `Hello v2`, an added starter `Start C` |
| Public versions | `v1` (forked), `v2` (newer) |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User A, edit `PUB-Main` with the publisher edit and publish it as `v2`. Get it approved if moderation is on | `v2` is Published in the public catalog |
| 2 | As User B, open the fork, add `LOCAL EDIT` to the instructions and click Save | The fork is saved |
| 3 | Choose ⋮ → **Compare to public version** | Your version is the open version, and Public version is `v2` |
| 4 | Click **Compare** and stay on **Instructions** | The left column shows `You are PUB v1.` + `LOCAL EDIT`, and the right shows `You are PUB v2.`. Both differences are highlighted |
| 5 | Go to **User Interaction** | The welcome message `Hello v1` and `Hello v2` are highlighted as different. `Start C` shows only on the public side |
| 6 | Close the dialog, reopen it, and set Public version = `v1` | `v1` can be selected |
| 7 | Click **Compare** and look at **Instructions** | Only the `LOCAL EDIT` line is highlighted |
| 8 | Look at **User Interaction** | "No differences" (or no highlighted rows) for the welcome message and starters |

## Expected Final State
The user can see the publisher's later changes and their own local changes separately, by picking the public version to compare against.

## Teardown
- Keep the data for ELITEA-5145 and ELITEA-5146, or delete the fork

## Pass/Fail Criteria

**Pass:**
- The changes in `v2` and the local edit are both shown, and `v1` shows only the local edit

**Fail:**
- The public side does not reflect the selected public version, or differences are missing or misattributed
