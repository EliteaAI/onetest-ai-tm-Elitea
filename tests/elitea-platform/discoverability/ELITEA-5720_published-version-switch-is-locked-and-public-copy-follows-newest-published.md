---
id: ELITEA-5720
title: "Verify a published version's Auto-discovery switch is locked and the public copy follows the newest published version"
priority: high
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, r-2.1.0]
requirements: [EliteaAI/elitea_issues#8019]
---
# ELITEA-5720: Verify a published version's Auto-discovery switch is locked and the public copy follows the newest published version

**Module:** Discoverability · **Priority:** High · **Type:** Functional

**Objective:** Verify that the Auto-discovery switch of a published version can't be changed, that unpublishing makes it editable again without a page reload, and that the public copy follows the switch of the newest published version.

**Coverage:**
- Switch disabled on a published version in the editor
- API refuses to change a published version's switch
- Unpublishing makes the switch editable without a reload
- Public copy follows the newest published version, also after an unpublish

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role in `Project-A` and permission to publish
- Capability Discovery is ON at platform level and in `Project-A`
- `Project-A` contains the agent `haiku-writer` with versions `v1` and `v2`, both ready to publish

## Test Data

| Entity | Type | Prompt |
|-------|-------|-------|
| `haiku-writer` | agent | "Write me a haiku about autumn rain." |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Publish `v1` with Auto-discovery ON. Open `v1` in the agent editor | The switch is disabled. Reading the version switch through the API returns `frozen: true` |
| 2 | Send `PUT /api/v2/elitea_core/version_discovery_switch/prompt_lib/{project_id}/{application_id}/{v1_id}` with `{"off": true}` | 400 "Version … is published and can not be changed". The switch is unchanged |
| 3 | Unpublish `v1` and stay on the page | The switch becomes editable without a page reload |
| 4 | Turn `v1` OFF and publish it. Then publish `v2` with Auto-discovery ON | The public copy is discoverable, because it follows `v2` |
| 5 | Unpublish `v2` | The public copy is held back from discovery again, because it now follows `v1`, which is OFF |

## Expected Final State

Published versions keep the switch value they were published with, and the public copy follows the newest published version.

## Pass/Fail Criteria

**Pass:**
- The switch of a published version cannot be changed in the UI or through the API
- After unpublishing, the switch is editable without a reload
- The public copy's discoverability matches the newest published version at steps 4 and 5

**Fail:**
- A published version's switch can be changed
- The switch stays disabled after unpublishing until the page is reloaded
- The public copy stays discoverable after step 5
