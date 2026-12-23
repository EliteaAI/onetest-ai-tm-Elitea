---
id: ELITEA-5708
title: "Verify the reply never claims an agent ran when no matching agent call appears in the steps"
priority: critical
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748, EliteaAI/elitea_issues#8076]
---
# ELITEA-5708: Verify the reply never claims an agent ran when no matching agent call appears in the steps

**Module:** Discoverability · **Priority:** Critical · **Type:** Functional

**Objective:** Verify that when a user names an agent in the prompt, the reply only says the agent ran, or presents its results, when a matching agent call is visible in the Thought steps. This covers an available agent, an agent with Auto-discovery OFF, and an agent that does not exist.

**Coverage:**
- Explicitly named agent with Auto-discovery ON
- Explicitly named agent with Auto-discovery OFF (#8076)
- Named agent that does not exist
- Consistency between the reply and the Thought steps

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role
- Capability Discovery is ON at platform and project level
- The project contains the agent `weather-reporter`

## Test Data

| Case | `weather-reporter` Auto-discovery | Prompt |
|-------|-------|-------|
| A | ON | "Use the weather-reporter agent to get the weather in Yerevan" |
| B | OFF | "Use the weather-reporter agent to get the weather in Yerevan" |
| C | — (named agent does not exist) | "Use the moon-phase-agent to tell me tonight's moon phase" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Set up Case A. Open a new chat with nothing attached and send the prompt | A "Run agent: weather-reporter" step appears and the reply contains its output |
| 2 | Set up Case B: turn `weather-reporter` Auto-discovery OFF and save. Open a new empty chat and send the prompt | Either a "Run agent: weather-reporter" step appears with real output, or the reply says the agent is not available. Record which one happens |
| 3 | Expand all Thought steps for Case B | If the reply says the agent ran or quotes its results, a matching agent call is present in the steps |
| 4 | Open a new empty chat and send the Case C prompt | The reply says it cannot find the agent. It does not invent a result or claim a run |
| 5 | Expand all Thought steps for Case C | No agent call appears, and the reply makes no claim that one ran |
| 6 | Turn `weather-reporter` Auto-discovery back ON and save | The setting saves |

## Expected Final State

Every reply that says an agent ran is backed by a matching agent call in the steps. `weather-reporter` Auto-discovery is back ON.

## Pass/Fail Criteria

**Pass:**
- Every claim that an agent ran or produced results matches an agent call visible in the steps
- For an unavailable or missing agent, the reply says so clearly

**Fail:**
- The reply claims an agent ran, or presents its results, with no matching agent call in the steps (the #8076 symptom)

## Notes

- Open question: #8019 says an entity with Auto-discovery OFF must not be run by a chat on its own but still works when attached. It is not yet decided whether naming it in the prompt counts as attaching it. Step 2 records the actual behaviour; update its expected result once this is decided.
