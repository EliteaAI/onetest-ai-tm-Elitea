---
id: ELITEA-5709
title: "Verify discovery asks for consent before using another user's toolkit that signs in with the chatting user's account"
priority: high
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748]
---
# ELITEA-5709: Verify discovery asks for consent before using another user's toolkit that signs in with the chatting user's account

**Module:** Discoverability · **Priority:** High · **Type:** Functional

**Objective:** Verify that before discovery uses a toolkit that signs in with the chatting user's own account but was set up by someone else, the chat asks for permission, showing who set it up and which service it will reach. "No" holds for the rest of the conversation, a change to the toolkit's settings asks again, and toolkits in the user's own Private project never ask.

**Coverage:**
- Consent prompt content: owner of the toolkit and target service
- "No" blocks use for the rest of the conversation
- "Yes" lets the toolkit run with the chatting user's account
- A settings change on the toolkit triggers the prompt again
- No prompt for the user's own Private-project toolkits

## Preconditions

- Capability Discovery is ON at platform and project level
- User A created, in team project `Project-A`, the toolkit `team-sharepoint`, which signs in with the chatting user's own account (delegated / user credential), with Auto-discovery ON
- User C is an Editor in `Project-A` and can sign in to the same service
- User C has their own toolkit of the same kind, `my-sharepoint`, in their Private project

## Test Data

| Field | Value |
|-------|-------|
| Prompt for team toolkit | "List the files in the team SharePoint library" |
| Prompt for own toolkit | "List the files in my SharePoint library" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User C, in `Project-A`, start a new chat with nothing attached and send the team toolkit prompt | Before the toolkit is used, a consent prompt appears. It shows that User A set the toolkit up and which service it will reach with User C's account |
| 2 | Answer "No" | The toolkit is not used. The reply says it could not use it. No tool call to the service appears in the steps |
| 3 | In the same chat, send the team toolkit prompt again | No new consent prompt. The toolkit is still not used |
| 4 | Start a new chat, send the team toolkit prompt and answer "Yes" | The toolkit runs with User C's account and the reply lists the files |
| 5 | As User A, change a setting of `team-sharepoint` and save | The change saves |
| 6 | As User C, in the chat from step 4, send the team toolkit prompt again | The consent prompt appears again |
| 7 | As User C, in their Private project, start a new empty chat and send the own toolkit prompt | `my-sharepoint` runs without any consent prompt |

## Expected Final State

Another user's user-credential toolkit is only used after consent. "No" holds for the conversation, a settings change asks again, and the user's own Private toolkits never ask.

## Pass/Fail Criteria

**Pass:**
- The consent prompt appears with the owner's name and the target service
- "No" blocks use for the rest of the conversation
- A settings change triggers the prompt again
- Own Private toolkits run without a prompt

**Fail:**
- The toolkit runs with User C's account without asking
- "No" is ignored, or the prompt reappears on every message after "No"
- The prompt appears for User C's own Private toolkit
