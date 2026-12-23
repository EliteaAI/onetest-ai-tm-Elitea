---
id: ELITEA-5707
title: "Verify the platform, project and entity Auto-discovery switches all control discovery"
priority: critical
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748, EliteaAI/elitea_issues#8019]
---
# ELITEA-5707: Verify the platform, project and entity Auto-discovery switches all control discovery

**Module:** Discoverability · **Priority:** Critical · **Type:** Functional

**Objective:** Verify that an entity is discovered only when the platform switch, the project switch and the entity's own Auto-discovery switch all allow it, and that an entity with Auto-discovery OFF still works when attached to a chat by hand.

**Coverage:**
- Platform switch OFF stops discovery in every project
- Project switch OFF stops discovery in that project only
- Entity switch OFF hides only that entity from listing, suggestions, search and runs
- Entity with Auto-discovery OFF stays listed on the Discoverability page
- Entity with Auto-discovery OFF still works when attached by hand
- Turning switches back ON restores discovery

## Preconditions

- A platform admin account
- A user with the Editor role in `Project-A` and `Project-B`
- `Project-A` contains the agent `weather-reporter` and `Project-B` contains the agent `weather-reporter-b`, both with Auto-discovery ON and a clear description
- All switches start ON: Admin → Features → Capability Discovery, and Settings → General → Capability Discovery in both projects

## Test Data

| Project | Agent | Prompt |
|-------|-------|-------|
| `Project-A` | `weather-reporter` | "What's the weather like in Yerevan?" |
| `Project-B` | `weather-reporter-b` | "What's the weather like in Gyumri?" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In each project, open a new chat with nothing attached and send its prompt | Each agent is found and run (baseline) |
| 2 | As platform admin, turn Capability Discovery OFF in Admin → Features and save | The setting saves as OFF |
| 3 | Repeat step 1 in new chats | No agent is discovered in either project. No discovery steps appear |
| 4 | Turn the platform switch back ON. In `Project-A` Settings → General, turn Capability Discovery OFF and save | The setting saves as OFF |
| 5 | Repeat step 1 in new chats | `Project-A`: no discovery. `Project-B`: `weather-reporter-b` is still found and run |
| 6 | Turn the `Project-A` switch back ON. Open `weather-reporter` in the agent editor, turn its Auto-discovery switch OFF and save | The switch saves as OFF. On the Discoverability page the agent is still listed with its switch OFF |
| 7 | In `Project-A`, open a new empty chat and send the prompt. Then send "Search your capabilities for weather-reporter" | The agent is not listed, suggested, found by search or run |
| 8 | Start a new chat, attach `weather-reporter` by hand and send the prompt | The attached agent runs normally and returns the weather summary |
| 9 | Turn `weather-reporter` Auto-discovery back ON, save, and repeat step 1 in `Project-A` | The agent is found and run again |

## Expected Final State

All switches are back ON. Discovery works only when the platform, project and entity switches all allow it, and an entity with discovery OFF still works when attached by hand.

## Pass/Fail Criteria

**Pass:**
- Platform OFF stops discovery everywhere
- Project OFF stops discovery in that project only
- Entity OFF hides only that entity from discovery, and it still works when attached

**Fail:**
- Any entity is discovered while a switch above it is OFF
- Turning one project OFF affects another project
- An entity with Auto-discovery OFF disappears from the Discoverability page
- An entity with Auto-discovery OFF cannot be used when attached by hand
