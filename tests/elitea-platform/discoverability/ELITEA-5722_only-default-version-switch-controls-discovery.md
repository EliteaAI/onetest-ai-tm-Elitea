---
id: ELITEA-5722
title: "Verify only the default version's Auto-discovery switch controls discovery of an agent or pipeline"
priority: high
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, r-2.1.0]
requirements: [EliteaAI/elitea_issues#8019]
---
# ELITEA-5722: Verify only the default version's Auto-discovery switch controls discovery of an agent or pipeline

**Module:** Discoverability · **Priority:** High · **Type:** Functional

**Objective:** Verify that the Auto-discovery switch is set per version and that discovery only looks at the default version of an agent or pipeline.

**Coverage:**
- Default version OFF and another version ON: not discovered
- Default version ON and another version OFF: discovered
- Changing the default version changes discoverability
- Discoverability page row shows the default version's state

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role in `Project-A`
- Capability Discovery is ON at platform level and in `Project-A`
- `Project-A` contains the agent `haiku-writer` with a `base` version (the default) and a `draft` version

## Test Data

| Entity | Type | Prompt |
|-------|-------|-------|
| `haiku-writer` | agent | "Write me a haiku about autumn rain." |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Set `base` OFF and `draft` ON. Open a new chat with nothing attached and send the prompt | `haiku-writer` is not discovered |
| 2 | Make `draft` the default version. Send the prompt in a new chat | `haiku-writer` is discovered and runs `draft` |
| 3 | Make `base` the default again, turn `base` ON and `draft` OFF. Send the prompt in a new chat | `haiku-writer` is discovered |
| 4 | Open Settings → Discoverability | The `haiku-writer` row refers to the default version and shows that version's switch state |

## Expected Final State

`base` is the default version with Auto-discovery ON. Discovery followed the default version's switch at every step.

## Pass/Fail Criteria

**Pass:**
- Discoverability always matches the default version's switch

**Fail:**
- A non-default version's switch changes whether the agent is discovered
- The Discoverability row shows the state of a version other than the default
