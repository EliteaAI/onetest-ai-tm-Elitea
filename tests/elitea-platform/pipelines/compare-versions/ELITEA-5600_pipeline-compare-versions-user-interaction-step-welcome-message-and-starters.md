---
id: ELITEA-5600
title: "Compare Versions — User Interaction step compares, edits and saves the welcome message and chat starters"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5600: Compare Versions — User Interaction step compares, edits and saves the welcome message and chat starters

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify the User Interaction step of the pipeline compare.

## Preconditions

- User is logged in to `{{base_url}}` with the Admin or Editor role in a team project
- A pipeline with two versions whose welcome message and chat starters differ (set in Configuration of each version)
- A second user with the Editor role who isn't the pipeline owner

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Open version | a welcome message and 2+ starters | `Hello! I can summarize or translate your text.`; starters `Summarize this text`, `Translate to French` |
| Compared version | a different welcome message; one equal and one different starter, plus one extra | `Hello! I can summarize or review your text.`; starters `Summarize this text`, `Send for review`, `Show my history` |
| Edit | new texts | welcome `Hello from compare.` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Compare the two versions → **Next** | Step 2 User Interaction |
| 2 | Read Welcome message | Both texts side by side; the changed words are highlighted (e.g. translate / review) |
| 3 | Read Chat starters | Equal starters match; changed and one-side-only starters are marked |
| 4 | Change the open version's welcome message → **Save** | Toast "Version '<name>' has been updated" |
| 5 | Change one starter's text → **Save starters** | Saved |
| 6 | Look for a way to add or delete a starter | None: starters can only be edited |
| 7 | Close; open that version's Configuration | The new welcome message and starter are there |
| 8 | As the second user (non-owner Editor), edit and save in this step | Saved |
| 9 | Compare two versions that both have no welcome message or starters | "No differences in this section." |

## Expected Final State

Welcome message and starters are compared and can be saved from compare.

## Teardown

- Delete the pipelines, versions, schedules and tools created for this case

## Pass/Fail Criteria

**Pass:**
- Differences are highlighted
- Edits save to the right version
- A non-owner Editor can save

**Fail:**
- Wrong highlight
- An edit isn't saved
- A starter can be added or deleted
