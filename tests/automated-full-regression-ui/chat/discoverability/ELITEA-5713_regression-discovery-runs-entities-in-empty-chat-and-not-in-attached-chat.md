---
id: ELITEA-5713
title: "Regression — Discovery runs a matching agent and toolkit in an empty chat, and is not used when an agent is attached"
priority: critical
type: regression
module: discoverability
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748]
---
# ELITEA-5713: Regression — Discovery runs a matching agent and toolkit in an empty chat, and is not used when an agent is attached

**Module:** Discoverability · **Priority:** Critical · **Type:** Regression

**Objective:** Automatable end-to-end check that a chat with nothing attached finds and runs the matching agent and toolkit through discovery, and that a chat with an agent attached keeps working as before, with no discovery.

Manual source: ELITEA-5704, ELITEA-5706.

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role in a team project
- Capability Discovery is ON at platform level (Admin → Features) and project level (Settings → General)
- The project has 60 or fewer skills, agents, pipelines and toolkits in total
- The project contains the entities from Test Data, each with Auto-discovery ON and the given description

## Test Data

| Entity | Name | Description |
|-------|-------|-------|
| Agent | `weather-reporter` | Returns a short weather summary for a given city |
| Toolkit | Artifact toolkit `qa-notes-bucket` | Reads and lists files in the qa-notes bucket |
| Skill | `code-reviewer` | Reviews a code snippet and lists issues |

| Prompt | Value |
|-------|-------|
| Agent prompt | "What's the weather like in Yerevan?" |
| Toolkit prompt | "List the files in the qa-notes bucket" |
| Other-entity prompt | "Review this code: def f(x): return x+1" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `{{base_url}}/app/` and start a new chat. Do not attach anything | Only the user and the default model are present |
| 2 | Send the Agent prompt | A "Run agent: weather-reporter" step appears. The final reply contains a weather summary |
| 3 | Start a new empty chat and send the Toolkit prompt | A "Load toolkit" step for `qa-notes-bucket` appears, followed by its tool call. The reply lists the bucket files |
| 4 | Open the participants panel in both chats | No entity was added as a participant |
| 5 | Start a new chat and attach the agent `weather-reporter` | The agent shows in the participants panel |
| 6 | Send the Other-entity prompt | `weather-reporter` answers. No "Search capabilities", "Load toolkit" or "Run agent" step for any other entity appears, and `code-reviewer` is not used |
| 7 | Remove `weather-reporter` from the chat so nothing is attached, then send the Agent prompt | Discovery runs: a "Run agent: weather-reporter" step appears |

## Expected Final State

Discovery runs entities only in chats with nothing attached. A chat with an attached agent behaves as before.

## Pass/Fail Criteria

**Pass:**
- In an empty chat the matching agent and toolkit are found and run, with discovery steps visible
- Discovery does not add participants
- With an agent attached, no discovery step appears and no other entity is used
- Removing the participant brings discovery back

**Fail:**
- The agent or toolkit is not found in an empty chat, or the model answers without running it
- A discovery step or another entity runs while an agent is attached

## Notes

**Source functional tests:** ELITEA-5704 (steps 1–2, 4, 6), ELITEA-5706 (steps 1–3, 5)
**Regression rationale:** One journey protects the two core risks of the feature: discovery works in an empty chat, and attached-participant chats are not changed. The pipeline row is left to the manual case to keep the run short. Skill discovery is already in regression as ELITEA-4630.
**Selected checkpoints:** "Run agent" step and output; "Load toolkit" step and tool call; no participant added; no discovery while attached; discovery returns after removal.
**Automation note:** check that the steps appear and the reply is not empty, not exact LLM wording.
