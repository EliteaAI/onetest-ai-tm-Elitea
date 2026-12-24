---
id: ELITEA-5725
title: "Regression — Only the default version's Auto-discovery switch controls discovery"
priority: high
type: regression
module: discoverability
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, r-2.1.0]
requirements: [EliteaAI/elitea_issues#8019]
---
# ELITEA-5725: Regression — Only the default version's Auto-discovery switch controls discovery

**Module:** Discoverability · **Priority:** High · **Type:** Regression

**Objective:** Automatable check that discovery follows the Auto-discovery switch of the agent's default version and ignores its other versions.

Manual source: ELITEA-5722.

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role in `Project-A`
- Capability Discovery is ON at platform level and in `Project-A`
- `Project-A` contains the agent `haiku-writer` with a `base` version (the default) and a `draft` version

## Test Data

| Entity | Type | Prompt |
|-------|-------|-------|
| `haiku-writer` | agent | "Write me a haiku about autumn rain." |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Set `base` OFF and `draft` ON. Open a new chat with nothing attached and send the prompt | `haiku-writer` is not discovered |
| 2 | Make `draft` the default version. Send the prompt in a new chat | `haiku-writer` is discovered and run |
| 3 | Open Settings → Discoverability | The `haiku-writer` row shows the switch state of `draft`, the default version |
| 4 | Make `base` the default again and turn `base` ON | `base` is the default with Auto-discovery ON |

## Expected Final State

`base` is the default version with Auto-discovery ON.

## Pass/Fail Criteria

**Pass:**
- Discoverability matches the default version's switch at steps 1 and 2
- The Discoverability row shows the default version's state

**Fail:**
- A non-default version's switch changes whether the agent is discovered

## Notes

**Source functional tests:** ELITEA-5722 (steps 1, 2 and 4; step 3 of the source folded into the cleanup)
**Regression rationale:** The switch is stored per version, and discovery only offers the default version; mixing the two would hide or expose the wrong agent.
**Selected checkpoints:** default OFF hides the agent despite another version being ON; changing the default changes discoverability; page row follows the default version.
**Cleanup:** step 4 returns `base` to the default with Auto-discovery ON.
