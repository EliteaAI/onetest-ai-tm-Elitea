---
id: ELITEA-5170
title: "«+» › Modules: clicking anywhere on a row toggles the module and it takes effect"
priority: critical
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5170: «+» › Modules: clicking anywhere on a row toggles the module and it takes effect

**Module:** chat-interface · **Priority:** critical · **Type:** functional

**Objective:** Verify that a click anywhere on a module row (icon, name, description or switch) toggles the module, and that the change takes effect in the chat.

**Covers checklist items:** 8

---

## Preconditions

- A team-project chat with at least one module that is off and whose effect is visible in a reply.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Click «+» › Modules. | The Modules list opens. |
| 2 | Click the **name** of a module that is off. | Its switch turns on. |
| 3 | Click the **description** of the same row. | The switch turns off. |
| 4 | Click the **icon** of the same row. | The switch turns on. |
| 5 | Click the **switch** itself. | The switch turns off; one click is one toggle (no double toggle). |
| 6 | Turn the module on again, close the menu and send a prompt that needs that module. | The reply shows the module was used. |
| 7 | Turn the module off via its row, then reopen «+» › Modules. | The module shows off; the state is kept. |

---

## Expected Result

The whole row is a toggle, and the module state drives chat behaviour.

## Pass Criteria

- A click on any part of the row toggles once; the module effect is visible in the chat.

## Fail Criteria

- Only the switch is clickable, a click toggles twice, or the state doesn't apply.

## Related

- ELITEA-4655
