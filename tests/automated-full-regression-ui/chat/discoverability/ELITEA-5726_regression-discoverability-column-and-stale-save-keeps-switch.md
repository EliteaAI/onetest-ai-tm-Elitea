---
id: ELITEA-5726
title: "Regression — Discoverability page Auto-discovery column, and a stale form save keeps the switch"
priority: high
type: regression
module: discoverability
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:chat, r-2.1.0]
requirements: [EliteaAI/elitea_issues#8019]
---
# ELITEA-5726: Regression — Discoverability page Auto-discovery column, and a stale form save keeps the switch

**Module:** Discoverability · **Priority:** High · **Type:** Regression

**Objective:** Automatable check that the Discoverability page and the editors show the same Auto-discovery state, that the switch saves without making the form dirty, and that a save from a stale form does not turn discovery back on.

Manual source: ELITEA-5723.

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role in `Project-A`
- Capability Discovery is ON at platform level and in `Project-A`
- `Project-A` contains the agent `haiku-writer` and the pipeline `weather-stub`, both with Auto-discovery ON

## Test Data

| Entity | Type |
|-------|-------|
| `haiku-writer` | agent |
| `weather-stub` | pipeline |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In the pipeline editor, turn `weather-stub` OFF. Open Settings → Discoverability | `weather-stub` is listed with the Auto-discovery switch OFF |
| 2 | Turn `weather-stub` ON from the Discoverability page, then open it in the pipeline editor | The editor shows Auto-discovery ON |
| 3 | Open `haiku-writer` in two tabs. In tab A, turn the switch OFF | The change saves at once. The Save button in tab A does not become active |
| 4 | In tab B, which still shows ON, edit the description and click Save. Reload tab B | The save succeeds. After the reload the switch is still OFF |
| 5 | Turn `haiku-writer` back ON and restore its description | Both entities are back to Auto-discovery ON |

## Expected Final State

Both entities have Auto-discovery ON and their original descriptions.

## Pass/Fail Criteria

**Pass:**
- The page and the editor show the same state at steps 1 and 2
- The switch does not dirty the form, and the stale save keeps it OFF

**Fail:**
- An entity with Auto-discovery OFF is missing from the Discoverability page
- The stale save at step 4 turns the switch back ON

## Notes

**Source functional tests:** ELITEA-5723 (steps 1 to 4; toolkit repeat in step 5 of the source dropped, the agent covers the same save path)
**Regression rationale:** Editors send the whole meta object on save; if the stored value is not pinned, any stale form or old client silently turns discovery back on for an entity held back on purpose.
**Selected checkpoints:** page column state; page → editor sync; switch does not dirty the form; stale save keeps the stored value.
**Cleanup:** step 5 restores both entities.
