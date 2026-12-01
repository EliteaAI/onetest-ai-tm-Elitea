---
id: ELITEA-5172
title: "«+» › Modules lists every dev module with icon, name and description"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, feat:modules, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5172: «+» › Modules lists every dev module with icon, name and description

**Module:** chat-interface · **Priority:** high · **Type:** functional

**Objective:** Verify that the Modules list keeps every module available before the release, and each row has an icon, a name, a description (the module's former tooltip text) and a switch.

**Covers checklist items:** 18

---

## Preconditions

- A team-project chat.
- A reference list of modules and their tooltip texts captured on the environment before the release.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | Click «+» › Modules. | The Modules list opens. |
| 2 | Compare the listed modules with the reference list. | Every module from the reference list is present; none is missing. |
| 3 | Inspect every row. | Each row has an icon, a name, a description line and a switch. |
| 4 | Compare each description with the module's reference tooltip text. | The descriptions match; none is empty or cut without «…». |
| 5 | Scroll to the bottom of the list. | The last module is fully visible. |

---

## Expected Result

Every module from before the release is listed with complete row content.

## Pass Criteria

- No module missing; each row has icon, name, description and switch.

## Fail Criteria

- A module is missing, or a row lacks its icon, name or description.

## Related

- ELITEA-3974
- ELITEA-4655
