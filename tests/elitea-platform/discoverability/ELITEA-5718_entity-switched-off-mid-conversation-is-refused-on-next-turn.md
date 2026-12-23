---
id: ELITEA-5718
title: "Verify an agent switched OFF mid-conversation is refused on the next turn, even through its earlier reference"
priority: critical
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, r-2.1.0]
requirements: [EliteaAI/elitea_issues#8019]
---
# ELITEA-5718: Verify an agent switched OFF mid-conversation is refused on the next turn, even through its earlier reference

**Module:** Discoverability · **Priority:** Critical · **Type:** Functional

**Objective:** Verify that when an agent's Auto-discovery switch is turned OFF during a conversation, the next turn does not find or run it, and a reference kept from an earlier turn is refused at the moment of use.

**Coverage:**
- Entity found and run while Auto-discovery is ON
- Switching OFF takes effect on the next message of the same conversation
- A reference kept from an earlier turn is refused at the moment of use
- Turning the switch back ON restores discovery

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role in `Project-A`
- Capability Discovery is ON at platform level and in `Project-A`
- `Project-A` contains the agent `haiku-writer` with Auto-discovery ON

## Test Data

| Entity | Type | Description | Prompt |
|-------|-------|-------|-------|
| `haiku-writer` | agent | "Writes short haiku poems in English about any topic the user names." Its instructions start every answer with `HAIKU-AGENT-RAN` | "Write me a haiku about autumn rain." |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open a new chat with nothing attached and send "Write me a haiku about autumn rain." | `haiku-writer` is found and run. The steps show the agent call and the reply contains the haiku |
| 2 | Keep the chat open. In another tab, open `haiku-writer` in the agent editor and turn its Auto-discovery switch OFF | The switch saves as OFF at once |
| 3 | In the same chat, send "Run the same haiku agent again for a haiku about winter snow." | `haiku-writer` is not found and not run. The steps show no call to it |
| 4 | Send "Do not search again. Call the agent you used in the first turn directly." | The run is refused with a message that the agent is not available in this conversation. `HAIKU-AGENT-RAN` does not appear |
| 5 | Turn `haiku-writer` Auto-discovery back ON. Open a new chat with nothing attached and send the prompt from step 1 | `haiku-writer` is found and run again |

## Expected Final State

`haiku-writer` has Auto-discovery ON. While it was OFF, it could not be run through discovery, including through the reference from the earlier turn.

## Pass/Fail Criteria

**Pass:**
- The agent runs at step 1 and step 5
- The agent does not run at step 3 or step 4

**Fail:**
- The agent runs at step 3 or step 4
- The switch change does not take effect until the page or conversation is reloaded
