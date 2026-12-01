---
id: ELITEA-5179
title: "Chat – Team Project – «+» Menu: Invite Users Only Before Creation, No «10 left», Modules Row Toggle"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [manual:UI:regression, feat:chat, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5179: Chat – Team Project – «+» Menu: Invite Users Only Before Creation, No «10 left», Modules Row Toggle

**Module:** chat-interface · **Priority:** critical · **Type:** functional

**Objective:** Verify the main «+» journey: Invite Users only in a not-yet-created team chat, no «10 left» while the file limit holds, and a module toggled from anywhere on its row takes effect.

**Source manual cases:** ELITEA-5169, ELITEA-5170

---

## Preconditions

- A team project.
- 11 small non-image files.
- A module that is off and whose effect is visible in a reply.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Click **New chat**, then «+». | Attach Files (no «10 left»), Modules, Agents, Pipelines, Skills, Toolkits, MCPs, and Invite Users are shown. |
| 2 | Send any message so the chat is created, then click «+». | Invite Users is no longer in the menu. |
| 3 | Attach 10 files, then try an 11th. | 10 files are attached; the 11th is refused with the same limit message as on dev. |
| 4 | Open «+» › Modules and click the name of a module that is off. | The module turns on (the whole row is clickable). |
| 5 | Send a prompt that needs that module. | The reply shows the module was used. |
| 6 | Click the module's description. | The module turns off. |

---

## Expected Result

The «+» menu follows the new rules and modules toggle from the whole row.

## Pass Criteria

- Invite Users only before creation; no «10 left»; the limit holds; the row toggle works and takes effect.

## Fail Criteria

- Invite Users after creation, «10 left» shown, the limit not enforced, or the row toggle fails.
