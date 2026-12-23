---
id: ELITEA-5721
title: "Verify the Auto-discovery setting is kept by Save As Version, Markdown export and import, and fork"
priority: high
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, r-2.1.0]
requirements: [EliteaAI/elitea_issues#8019]
---
# ELITEA-5721: Verify the Auto-discovery setting is kept by Save As Version, Markdown export and import, and fork

**Module:** Discoverability · **Priority:** High · **Type:** Functional

**Objective:** Verify that an entity with Auto-discovery OFF stays OFF after every way of copying it, and that a new version takes the setting of the version it was saved from.

**Coverage:**
- Save As Version from an OFF version starts OFF
- Save As Version from an ON version starts ON
- Markdown export writes `discovery_off: true` only for OFF versions
- Markdown import keeps each version's setting
- Fork keeps the setting of agents and toolkits

## Preconditions

- User is logged in to `{{base_url}}` with the Editor role in `Project-A` and `Project-B`
- `Project-A` contains the agent `haiku-writer`, whose `base` version has Auto-discovery OFF, and the artifact toolkit `qa-notes` with Auto-discovery OFF

## Test Data

| Entity | Type | Starting state |
|-------|-------|-------|
| `haiku-writer` / `base` | agent version | OFF |
| `qa-notes` | artifact toolkit | OFF |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `haiku-writer` on `base` and use Save As Version to create `copy-1` | `copy-1` has Auto-discovery OFF |
| 2 | Turn `copy-1` ON, then use Save As Version on `copy-1` to create `copy-2` | `copy-2` has Auto-discovery ON |
| 3 | Export `haiku-writer` as Markdown and open the zip | The `.md` file of each OFF version has `discovery_off: true` in its frontmatter. ON versions have no `discovery_off` line |
| 4 | Import the exported `.md` files into `Project-B` | Each imported version keeps its setting: OFF versions are OFF and ON versions are ON |
| 5 | Fork `haiku-writer` and `qa-notes` into `Project-B` | The forked copies have Auto-discovery OFF |

## Expected Final State

Every copy has the same Auto-discovery setting as the version or toolkit it was made from.

## Pass/Fail Criteria

**Pass:**
- Every copy keeps the source's Auto-discovery setting

**Fail:**
- Any copy of an OFF version or toolkit comes out ON
- The export has `discovery_off` on an ON version or misses it on an OFF version
