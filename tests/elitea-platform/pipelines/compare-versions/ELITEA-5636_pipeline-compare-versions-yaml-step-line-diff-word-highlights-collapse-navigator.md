---
id: ELITEA-5636
title: "Compare Versions — Pipeline YAML step shows the line diff, word highlights, collapsed unchanged blocks, change navigator and copy"
priority: critical
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5636: Compare Versions — Pipeline YAML step shows the line diff, word highlights, collapsed unchanged blocks, change navigator and copy

**Module:** pipelines · **Priority:** critical · **Type:** functional

**Objective:** Verify how the Pipeline YAML step shows the differences between two versions' YAML.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role in a team project
- A pipeline with at least two versions whose YAML differs (nodes added, removed and changed). Example: create a pipeline, paste [qa-cv-compare.base.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.base.yaml) as version `base`, then **Save as version** `v2` and paste [qa-cv-compare.v2.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-compare.v2.yaml)
- Know the expected differences of your data before testing (count them with any line-diff tool)

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Expected counts | the +added / −removed lines and number of changes of your two versions | base vs v2: +14 −12 lines, 10 changes |
| Changed words | a few lines where only some words changed | Classify system "exactly one word"; Classify task "translate" → "review"; Route `Translate` → `Review`; Done "version 1" → "version 2" |
| Unchanged blocks | at least one unchanged block longer than 6 lines and one of 6 or fewer | blocks of 7–18 lines collapse; blocks of 1–3 lines stay open |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Compare the two versions | Step 1: two editors side by side, aligned line by line |
| 2 | Look at the colours | Lines only in the open version are red; lines only in the compared version are green |
| 3 | Look at lines where only some words changed | The changed words are highlighted inside the line (e.g. `Translate` → `Review` in Route) |
| 4 | Read the toolbar counts | +N −M and the number of changes match the expected counts (e.g. +14 −12, 10 changes) |
| 5 | Look at unchanged parts | Blocks longer than 6 lines show "Show N unchanged lines"; blocks of 6 lines or fewer stay open. Clicking expands the block on both sides |
| 6 | Use next / previous in the change navigator | It jumps to each change in order ("Change X of N"); both editors scroll together |
| 7 | Click **Copy** above each editor | That side's YAML is copied (confirmation shown) |
| 8 | Click in an editor and press **Ctrl+F**, search a node id inside a collapsed block (e.g. `id: Review`) | A search box opens and finds it |
| 9 | Optional: compare two large versions (≈3,000+ lines) | It opens within a few seconds; scrolling stays smooth; counts are correct |

## Expected Final State

The YAML step shows correct, readable differences.

## Teardown

- Delete the pipelines, versions, schedules and tools created for this case

## Pass/Fail Criteria

**Pass:**
- Colours, word highlights, counts and collapsing are correct
- Navigator, copy and search work

**Fail:**
- Wrong counts or colours
- Unchanged lines shown as changed
- Navigator, copy or search don't work

## Notes

- Step 8 fails until EliteaAI/elitea_issues#7662 (no search in the compare editors) is fixed
- The editor may reorder YAML keys on save; a difference of 1–2 lines from the expected count is OK
