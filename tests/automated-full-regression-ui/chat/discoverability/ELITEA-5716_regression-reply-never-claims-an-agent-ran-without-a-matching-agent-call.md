---
id: ELITEA-5716
title: "Regression — The reply never claims an agent ran without a matching agent call in the steps"
priority: critical
type: regression
module: discoverability
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748, EliteaAI/elitea_issues#8076]
---
# ELITEA-5716: Regression — The reply never claims an agent ran without a matching agent call in the steps

**Module:** Discoverability · **Priority:** Critical · **Type:** Regression

**Objective:** Automatable check that when a user names an agent in the prompt, the reply only says the agent ran, or presents its results, when a matching agent call is visible in the Thought steps. Guards against the #8076 regression.

Manual source: ELITEA-5708.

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
| 1 | Case A: open a new chat with nothing attached and send the prompt | A "Run agent: weather-reporter" step appears and the reply contains its output |
| 2 | Case B: turn `weather-reporter` Auto-discovery OFF and save. Open a new empty chat and send the prompt | Either a "Run agent: weather-reporter" step appears with real output, or the reply says the agent is not available |
| 3 | Case B: expand all Thought steps | If the reply says the agent ran or quotes its results, a matching agent call is present in the steps |
| 4 | Case C: open a new empty chat and send the prompt | The reply says it cannot find the agent. It does not invent a result or claim a run |
| 5 | Case C: expand all Thought steps | No agent call appears, and the reply makes no claim that one ran |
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

**Source functional tests:** ELITEA-5708 (all steps)
**Regression rationale:** A reply that invents an agent run gives the user false results without any error, so it is kept in regression as a guard for #8076.
**Selected checkpoints:** run claimed only with a matching agent call (Cases A and B); no invented run or result for a missing agent (Case C).
**Automation note:** compare the reply with the Thought steps (an agent call is present or absent), not exact LLM wording.
**Open question:** it is not decided whether naming an agent with Auto-discovery OFF should run it. Step 2 accepts both outcomes and only checks that the reply matches the steps. Tighten step 2 once this is decided.
**Cleanup:** step 6 turns Auto-discovery back ON.
