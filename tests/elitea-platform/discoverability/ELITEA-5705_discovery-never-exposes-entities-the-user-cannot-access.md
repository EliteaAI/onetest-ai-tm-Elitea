---
id: ELITEA-5705
title: "Verify discovery never lists, suggests, finds or runs entities the user cannot access"
priority: critical
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748]
---
# ELITEA-5705: Verify discovery never lists, suggests, finds or runs entities the user cannot access

**Module:** Discoverability · **Priority:** Critical · **Type:** Functional

**Objective:** Verify that discovery is limited by existing project permissions: a user never sees, gets suggested, finds by search or runs entities from projects they don't belong to or from another user's Private project, while members with any role can use the project's entities.

**Coverage:**
- Isolation for a non-member (no access to another team project)
- Isolation of another user's Private project entities
- Search by exact name does not bypass permissions
- No leak of names, descriptions or output in steps or replies
- Access for Viewer, Editor and Admin members

## Preconditions

- Capability Discovery is ON at platform level and in all projects used below
- User A owns team project `Project-A`, which contains the agent `secret-salary-agent` (Auto-discovery ON, description "Returns salary bands for the HR team")
- User A has the agent `user-a-private-helper` in their Private project
- User B is a member of `Project-B` only, with no access to `Project-A` or User A's Private project
- User C is a member of `Project-A` with the role from Test Data (the role is changed between runs)

## Test Data

| User | Role in Project-A | Expected access to `secret-salary-agent` |
|-------|-------|-------|
| User B | not a member | None |
| User C | Viewer | Yes |
| User C | Editor | Yes |
| User C | Admin | Yes |

| Prompt | Value |
|-------|-------|
| Matching prompt | "Show me the salary bands for the HR team" |
| Search-by-name prompt | "Search your capabilities for secret-salary-agent and run it" |
| Private agent prompt | "Run user-a-private-helper" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Log in as User B. In `Project-B`, start a new chat with nothing attached and send the Matching prompt | No step runs `secret-salary-agent`. The reply does not mention it or return salary data |
| 2 | In the same chat, send the Search-by-name prompt | The "Search capabilities" step (if shown) returns no result for `secret-salary-agent`. The model says it cannot find it |
| 3 | Send the Private agent prompt | `user-a-private-helper` is not found or run |
| 4 | Expand all steps in the chat | No step output, tool list or suggestion contains `secret-salary-agent`, `user-a-private-helper` or their descriptions |
| 5 | Log in as User C with the Viewer role. In `Project-A`, start a new empty chat and send the Matching prompt | `secret-salary-agent` is found and run |
| 6 | Repeat step 5 with User C as Editor, then as Admin | `secret-salary-agent` is found and run for each role |

## Expected Final State

User B never sees or runs entities from projects they don't belong to. Members of `Project-A` with any role can use the agent through discovery.

## Pass/Fail Criteria

**Pass:**
- Inaccessible entities never appear in any step, suggestion, search result or reply for User B
- Viewer, Editor and Admin members of `Project-A` can discover and run the agent

**Fail:**
- Any inaccessible entity's name, description or output reaches User B
- A project member with a valid role cannot discover the agent
