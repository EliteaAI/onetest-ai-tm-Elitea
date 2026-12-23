---
id: ELITEA-5706
title: "Verify a chat with an attached agent, pipeline or toolkit behaves as before and does not use discovery"
priority: critical
type: regression
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748]
---
# ELITEA-5706: Verify a chat with an attached agent, pipeline or toolkit behaves as before and does not use discovery

**Module:** Discoverability · **Priority:** Critical · **Type:** Regression

**Objective:** Verify that discovery only works in chats with nothing attached. A chat with an agent, pipeline or toolkit attached must behave as before: only the attached participant and its own tools are used, with no discovery steps.

**Coverage:**
- No discovery when an agent is attached
- No discovery when a pipeline is attached
- No discovery when a toolkit is attached
- Discovery returns after the participant is removed

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role
- Capability Discovery is ON at platform level and in the project
- The project contains `weather-reporter` (agent), `text-reverser-pipeline` (pipeline), `qa-notes-bucket` (artifact toolkit) and `code-reviewer` (skill), each with Auto-discovery ON

## Test Data

| Attached participant | Prompt (matches a different, unattached entity) |
|-------|-------|
| Agent `weather-reporter` | "Review this code: def f(x): return x+1" |
| Pipeline `text-reverser-pipeline` | "What's the weather like in Yerevan?" |
| Toolkit `qa-notes-bucket` | "Reverse the text: discovery works" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a new chat and attach the first participant from Test Data | The participant shows in the participants panel |
| 2 | Send that row's prompt | The attached participant answers. No "Search capabilities", "Load toolkit" or "Run agent" step for any other entity appears |
| 3 | Expand all steps | Only the attached participant and its own tools were used |
| 4 | Repeat steps 1–3 for each remaining row in Test Data | Same result for each attached participant |
| 5 | In the last chat, remove the attached participant so nothing is attached, then send "What's the weather like in Yerevan?" | Discovery runs: `weather-reporter` is found and run |

## Expected Final State

Chats with an attached participant work as before. Discovery starts only once nothing is attached.

## Pass/Fail Criteria

**Pass:**
- With a participant attached, no discovery steps appear and no other entity is run
- Removing the participant brings discovery back

**Fail:**
- Any discovery step or unattached entity runs while a participant is attached
- Attached participants answer differently than before the feature
