---
id: ELITEA-5723
title: "Verify the Auto-discovery column on the Discoverability page and that the switch saves independently of the form"
priority: high
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, r-2.1.0]
requirements: [EliteaAI/elitea_issues#8019]
---
# ELITEA-5723: Verify the Auto-discovery column on the Discoverability page and that the switch saves independently of the form

**Module:** Discoverability · **Priority:** High · **Type:** Functional

**Objective:** Verify that the Discoverability page lists every entity with its Auto-discovery switch, that the page and the editors stay in step, and that the switch saves on its own without being undone by a later form save.

**Coverage:**
- Entities with Auto-discovery OFF stay listed with the switch OFF
- A change on the Discoverability page shows in the editor
- Toggling the switch in the editor saves at once and does not make the form dirty
- Saving a stale form does not revert the switch for agents and toolkits

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role in `Project-A`
- Capability Discovery is ON at platform level and in `Project-A`
- `Project-A` contains the agent `haiku-writer`, the pipeline `weather-stub` and the artifact toolkit `qa-notes`

## Test Data

| Entity | Type |
|-------|-------|
| `haiku-writer` | agent |
| `weather-stub` | pipeline |
| `qa-notes` | artifact toolkit |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Turn `haiku-writer`, `weather-stub` and `qa-notes` OFF. Open Settings → Discoverability | All three are listed with the Auto-discovery switch OFF |
| 2 | Turn `weather-stub` ON from the Discoverability page, then open it in the pipeline editor | The editor shows Auto-discovery ON |
| 3 | In the agent editor, toggle the `haiku-writer` switch | The change saves at once. The Save button does not become active, and leaving the page shows no unsaved-changes warning |
| 4 | Open `haiku-writer` in two tabs. In tab A, turn the switch OFF. In tab B, which still shows ON, edit the description and click Save | The save succeeds. After a reload, the switch is still OFF |
| 5 | Repeat step 4 for the `qa-notes` toolkit | The switch stays OFF after the save in tab B |

## Expected Final State

The switch state on the Discoverability page matches each editor, and a stale form save never turns discovery back on.

## Pass/Fail Criteria

**Pass:**
- The page and the editors always show the same state
- The switch saves on its own and a stale save keeps the stored value

**Fail:**
- An entity with Auto-discovery OFF is missing from the Discoverability page
- Toggling the switch makes the form dirty
- Saving a stale form turns the switch back ON
