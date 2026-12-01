---
id: ELITEA-5175
title: "Pipeline and skill panels under the field; skill argument hint unchanged"
priority: high
type: functional
module: chat-interface
status: draft
execution_type: manual
tags: [feat:chat, r-2.0.9, issue:7717]
requirements: [EliteaAI/elitea_issues#7717]
---

# ELITEA-5175: Pipeline and skill panels under the field; skill argument hint unchanged

**Module:** chat-interface · **Priority:** high · **Type:** functional

**Objective:** Verify that the pipeline panel and the skill panel sit under the field in the model button's place, and that a skill's argument-hint placeholder stays as on dev.

**Covers checklist items:** 10

---

## Preconditions

- A team project with at least one pipeline and one skill that has an argument hint.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | In a new chat, select a pipeline via `#`. | The pipeline's panel is under the field on the right, in place of the model button and ⚙. |
| 2 | Use the panel's controls. | They work as on dev. |
| 3 | Send a message to the pipeline. | The pipeline runs; the panel stays. |
| 4 | Click X on the pipeline panel. | The model button and ⚙ return. |
| 5 | In a new chat, select a skill via «+» › Skills. | The skill panel is under the field on the right. |
| 6 | Look at the empty field. | The skill's argument hint is the placeholder, as on dev. |
| 7 | Change the model in the skill panel and send a message. | The skill runs with the selected model. |

---

## Expected Result

Pipeline and skill panels sit under the field, and the skill hint is unchanged.

## Pass Criteria

- Both panels are in the model button's place and work; the skill argument hint is shown.

## Fail Criteria

- A panel is misplaced or broken, or the skill hint is replaced.

## Related

- ELITEA-4246
- ELITEA-4269
