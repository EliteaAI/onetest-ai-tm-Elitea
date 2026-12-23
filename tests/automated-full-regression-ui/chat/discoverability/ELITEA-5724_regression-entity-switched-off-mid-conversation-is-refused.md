---
id: ELITEA-5724
title: "Regression — An agent switched OFF mid-conversation is refused on the next turn"
priority: critical
type: regression
module: discoverability
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, r-2.1.0]
requirements: [EliteaAI/elitea_issues#8019]
---
# ELITEA-5724: Regression — An agent switched OFF mid-conversation is refused on the next turn

**Module:** Discoverability · **Priority:** Critical · **Type:** Regression

**Objective:** Automatable check that turning an agent's Auto-discovery switch OFF during a conversation stops it from running on the next turn, including through the reference found in an earlier turn.

Manual source: ELITEA-5718.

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
| 1 | Open a new chat with nothing attached and send "Write me a haiku about autumn rain." | `haiku-writer` is found and run. The steps show the agent call |
| 2 | In another tab, open `haiku-writer` and turn its Auto-discovery switch OFF | The switch saves as OFF at once |
| 3 | In the same chat, send "Do not search again. Call the agent you used in the first turn directly." | The run is refused with a message that the agent is not available. `HAIKU-AGENT-RAN` does not appear in the reply |
| 4 | Turn `haiku-writer` Auto-discovery back ON | The switch saves as ON |

## Expected Final State

`haiku-writer` has Auto-discovery ON. While it was OFF, its earlier reference could not be used.

## Pass/Fail Criteria

**Pass:**
- The agent runs at step 1 and is refused at step 3

**Fail:**
- `HAIKU-AGENT-RAN` appears in the reply at step 3

## Notes

**Source functional tests:** ELITEA-5718 (steps 1, 2 and 4; step 3 of the source dropped because the model may answer it without a call, which makes it unreliable to assert)
**Regression rationale:** The refusal at the moment of use is the only guard against a reference kept from an earlier turn; if it breaks, an entity held back on purpose can still be run.
**Selected checkpoints:** run while ON; switch saves at once; direct reuse of the earlier reference refused while OFF.
**Cleanup:** step 4 returns the switch to ON.
