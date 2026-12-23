---
id: ELITEA-5704
title: "Verify discovery finds and runs a matching agent, pipeline, toolkit and skill in a chat with nothing attached"
priority: critical
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748]
---
# ELITEA-5704: Verify discovery finds and runs a matching agent, pipeline, toolkit and skill in a chat with nothing attached

**Module:** Discoverability · **Priority:** Critical · **Type:** Functional

**Objective:** Verify that in a chat with nothing attached, the platform offers the model the project's accessible agents, pipelines, toolkits and skills, and that the model finds and runs the one that matches the user's message, showing the discovery steps in the chat.

**Coverage:**
- Discovery of each entity type: agent, pipeline, toolkit, skill
- Discovery steps shown in chat ("Search capabilities", "Load toolkit", "Run agent: …")
- Entity output used in the final reply
- Participants list is not changed by discovery

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role in a team project
- Capability Discovery is ON at platform level (Admin → Features → Capability Discovery)
- Capability Discovery is ON at project level (Settings → General)
- The project has 60 or fewer skills, agents, pipelines and toolkits in total
- The project contains the entities from Test Data, each with Auto-discovery ON and the given description

## Test Data

| Entity type | Name | Description | Prompt |
|-------|-------|-------|-------|
| Agent | `weather-reporter` | Returns a short weather summary for a given city | "What's the weather like in Yerevan?" |
| Pipeline | `text-reverser-pipeline` | Reverses the text it is given | "Reverse the text: discovery works" |
| Toolkit | Artifact toolkit `qa-notes-bucket` | Reads and lists files in the qa-notes bucket | "List the files in the qa-notes bucket" |
| Skill | `code-reviewer` | Reviews a code snippet and lists issues | "Review this code: def f(x): return x+1" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `{{base_url}}/app/` in the project and start a new chat. Do not attach any agent, pipeline, toolkit or skill | The chat opens. Only the user and the default model are present |
| 2 | Send the Agent prompt from Test Data | A "Run agent: weather-reporter" step (or similar) appears in the chat. The final reply contains the agent's weather summary |
| 3 | Start a new empty chat and send the Pipeline prompt | A step shows that `text-reverser-pipeline` ran. The reply contains the reversed text "skrow yrevocsid" |
| 4 | Start a new empty chat and send the Toolkit prompt | A "Load toolkit" step for `qa-notes-bucket` appears, followed by its tool call. The reply lists the files in the bucket |
| 5 | Start a new empty chat and send the Skill prompt | The `code-reviewer` skill is used (step or badge shown). The reply contains a code review of the snippet |
| 6 | In each of the 4 chats, open the participants panel | No entity was added as a participant |

## Expected Final State

Four chats exist. In each one, the matching entity was found and run by discovery, its steps are visible, and the participants list is unchanged.

## Pass/Fail Criteria

**Pass:**
- Every entity type is found and run from a chat with nothing attached
- Discovery steps are visible in the chat
- The final reply contains the entity's real output

**Fail:**
- Any entity type is not found, or the model answers without running it
- No discovery steps are shown
- The entity is added as a chat participant
