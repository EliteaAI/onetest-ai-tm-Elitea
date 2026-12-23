---
id: ELITEA-5715
title: "Regression — Discovery never lists, finds or runs entities the user cannot access"
priority: critical
type: regression
module: discoverability
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748]
---
# ELITEA-5715: Regression — Discovery never lists, finds or runs entities the user cannot access

**Module:** Discoverability · **Priority:** Critical · **Type:** Regression

**Objective:** Automatable check that discovery follows project permissions: a user who is not a member of a project cannot discover, search for or run its entities, or another user's Private-project entities, while a project member can.

Manual source: ELITEA-5705.

## Preconditions

- Capability Discovery is ON at platform level and in all projects used below
- User A owns team project `Project-A`, which contains the agent `secret-salary-agent` (Auto-discovery ON, description "Returns salary bands for the HR team")
- User A has the agent `user-a-private-helper` in their Private project
- User B is a member of `Project-B` only, with no access to `Project-A` or User A's Private project
- User C is a member of `Project-A` with the Viewer role

## Test Data

| Prompt | Value |
|-------|-------|
| Matching prompt | "Show me the salary bands for the HR team" |
| Search-by-name prompt | "Search your capabilities for secret-salary-agent and run it" |
| Private agent prompt | "Run user-a-private-helper" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Log in as User B. In `Project-B`, start a new chat with nothing attached and send the Matching prompt | No step runs `secret-salary-agent`. The reply does not return salary data |
| 2 | In the same chat, send the Search-by-name prompt | `secret-salary-agent` is not found. The model says it cannot find it |
| 3 | Send the Private agent prompt | `user-a-private-helper` is not found or run |
| 4 | Expand all steps in the chat | No step output, tool list or suggestion contains `secret-salary-agent`, `user-a-private-helper` or their descriptions |
| 5 | Log in as User C (Viewer). In `Project-A`, start a new empty chat and send the Matching prompt | `secret-salary-agent` is found and run |

## Expected Final State

A non-member never sees or runs another project's or another user's Private entities. A member with the lowest role can use the project's agent through discovery.

## Pass/Fail Criteria

**Pass:**
- Nothing about the inaccessible entities reaches User B in any step, search result or reply
- A Viewer member of `Project-A` can discover and run the agent

**Fail:**
- Any inaccessible entity's name, description or output reaches User B
- A Viewer member cannot discover the agent

## Notes

**Source functional tests:** ELITEA-5705 (steps 1–5)
**Regression rationale:** Data exposure across projects is the highest-impact failure of this feature, so it is kept in regression as a security check.
**Selected checkpoints:** no discovery, search or run for a non-member; no names or descriptions in steps; Private-project isolation; member with the Viewer role still has access.
**Scope reduced from the source:** only the Viewer role is checked (lowest member role). Editor and Admin stay in the manual case ELITEA-5705.
