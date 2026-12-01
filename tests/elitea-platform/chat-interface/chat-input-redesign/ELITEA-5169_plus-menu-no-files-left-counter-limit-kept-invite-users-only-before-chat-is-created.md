---
id: ELITEA-5169
title: "«+» menu: no «10 left», file limit kept, Invite Users only before the chat is created"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5169: «+» menu: no «10 left», file limit kept, Invite Users only before the chat is created

**Module:** chat-interface · **Priority:** critical · **Type:** functional

**Objective:** Verify that Attach Files shows no «10 left» counter while the file limit and its message stay, and that Invite Users can appear in «+» only in a new, not-yet-created team-project chat and never in a private project.

**Covers checklist items:** 7

---

## Preconditions

- A team project and the user's private project.
- 11 small non-image files.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | In the team project, click **New chat**, then «+». | Menu: Attach Files (no «10 left»), Modules, Agents, Pipelines, Skills, Toolkits, MCPs; **Invite Users is visible** (the chat is not created yet). |
| 2 | Close the menu, send any message so the chat is created, then click «+» again. | The same menu **without Invite Users**. |
| 3 | Open another existing team-project chat and click «+». | No Invite Users. |
| 4 | Switch to the private project, click **New chat**, then «+». | No Invite Users. |
| 5 | In a team chat, attach 10 files via «+» › Attach Files. | All 10 are attached; no counter text after Attach Files. |
| 6 | Try to attach an 11th file. | The 11th file is refused with the same limit message as on dev. |
| 7 | Hover Attach Files while at the limit. | The «not available» tooltip is shown as on dev. |

---

## Expected Result

«10 left» is gone but the limit still applies; Invite Users shows only before a team chat is created.

## Pass Criteria

- No «10 left»; the 11th file is refused with today's message.
- Invite Users is visible only in a new, not-yet-created team-project chat.

## Fail Criteria

- «10 left» is shown, the limit isn't enforced, or Invite Users is visible after the chat is created or in a private project.

## Related

- ELITEA-0504
- ELITEA-4794
- ELITEA-2167
