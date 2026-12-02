---
id: ELITEA-5254
title: "AI-assist structured output — Build / Edit with AI UI flow, limits and suggestions work as before"
priority: medium
type: regression
module: agents
status: draft
execution_type: manual
size: M
tags: [r-2.0.9, enhancement:7679, eng:ai, eng:backend, feat:agents, enhancement, feat:ai-providers]
requirements: ["EliteaAI/elitea_issues#7679"]
---

# ELITEA-5254: AI-assist structured output — Build / Edit with AI UI flow, limits and suggestions work as before

**Module:** agents · **Priority:** medium · **Type:** regression

**Objective:** Verify the end-to-end UI flow (generate, review, approve, save) and that agent draft rules are unchanged: name length, conversation-starter limit, and suggestions limited to existing, not-yet-attached resources (AC-11).

**Coverage:**
- Agent Build with AI → create; Edit with AI → apply → save
- Name 32 characters or fewer, starters within the limit, real and non-attached suggestions

## Preconditions
- Logged in to `{{base_url}}` as a user with the **Editor** role
- The project has at least 2 toolkits, 1 skill and 1 other agent
- Draft model: Claude Sonnet 5.5

## Test Data
| Field | Value |
|-------|-------|
| Create prompt (pushes limits) | `An agent with a very long descriptive name about enterprise procurement and vendor compliance, with 10 conversation starters, that uses our Jira and GitHub toolkits` |
| Edit prompt | `update role to Business value calculator agent` |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Go to **Agents → + Create → Build with AI**, enter the create prompt and click **Generate** | The review step opens on the first click |
| 2 | Check the name and the starters in the review | Name is 32 characters or fewer; at most 4 starters (or the configured limit) |
| 3 | Check the suggested toolkits, skills and agents | Only resources that exist in the project are suggested |
| 4 | Untick 1 suggestion and click **Approve** | The agent is created with only the ticked resources attached |
| 5 | On the new agent, click **Edit with AI**, enter the edit prompt and click **Generate** | The review opens; the toolkits already attached are not suggested again |
| 6 | Apply the draft and click **Save**, then reload the page | The saved instructions show the Business value calculator role |

## Expected Final State
A new agent exists with the applied edit; all draft rules are the same as before.

## Teardown
- Delete the created agent

## Pass/Fail Criteria

**Pass:**
- Every Generate works on the first click; limits are kept; suggestions are real and not duplicated

**Fail:**
- The generic failure message; over-limit name or starters; a suggestion for a missing or already attached item
