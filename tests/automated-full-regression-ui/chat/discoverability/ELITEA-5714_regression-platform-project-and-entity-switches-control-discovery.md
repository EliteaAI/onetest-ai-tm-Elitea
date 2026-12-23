---
id: ELITEA-5714
title: "Regression — Platform, project and entity Auto-discovery switches control discovery"
priority: critical
type: regression
module: discoverability
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748, EliteaAI/elitea_issues#8019]
---
# ELITEA-5714: Regression — Platform, project and entity Auto-discovery switches control discovery

**Module:** Discoverability · **Priority:** Critical · **Type:** Regression

**Objective:** Automatable check that an entity is discovered only when the platform, project and entity switches all allow it, and that an entity with Auto-discovery OFF still works when attached by hand.

Manual source: ELITEA-5707.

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
| 2 | As platform admin, turn Capability Discovery OFF in Admin → Features and save. Repeat step 1 in new chats | No agent is discovered in either project. No discovery steps appear |
| 3 | Turn the platform switch back ON. Turn Capability Discovery OFF in `Project-A` Settings → General and save. Repeat step 1 in new chats | `Project-A`: no discovery. `Project-B`: `weather-reporter-b` is still found and run |
| 4 | Turn the `Project-A` switch back ON. In the agent editor, turn `weather-reporter` Auto-discovery OFF and save | The switch saves as OFF. On the Discoverability page the agent is still listed with its switch OFF |
| 5 | In `Project-A`, open a new empty chat and send the prompt, then send "Search your capabilities for weather-reporter" | The agent is not listed, suggested, found by search or run |
| 6 | Start a new chat, attach `weather-reporter` by hand and send the prompt | The attached agent runs and returns a weather summary |
| 7 | Turn `weather-reporter` Auto-discovery back ON, save, and repeat step 1 in `Project-A` | The agent is found and run again |

## Expected Final State

All switches are back ON. Discovery works only when every switch allows it, and an entity with discovery OFF still works when attached.

## Pass/Fail Criteria

**Pass:**
- Platform OFF stops discovery everywhere
- Project OFF stops discovery in that project only
- Entity OFF hides only that entity from discovery, it stays listed on the Discoverability page, and it still works when attached

**Fail:**
- Any entity is discovered while a switch above it is OFF
- Turning one project OFF affects another project
- An entity with Auto-discovery OFF cannot be used when attached by hand

## Notes

**Source functional tests:** ELITEA-5707 (all steps; steps 2–3 and 4–5 of the source merged into single steps)
**Regression rationale:** The switches are the main way admins and editors limit discovery; a broken switch either exposes entities that should be hidden or turns the feature off.
**Selected checkpoints:** platform OFF; project OFF isolated to one project; entity OFF hidden from discovery and search; still listed on Discoverability page; works when attached; restored when ON.
**Cleanup:** step 7 and the switch resets in steps 3–4 return all switches to ON.
