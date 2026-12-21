---
id: ELITEA-5642
title: "Compare Versions — Run settings & Schedules step compares the step limit and pairs schedules by name"
priority: high
type: functional
module: pipelines
status: draft
execution_type: manual
tags: [feat:pipelines, r-2.0.9, epic:7323]
requirements: [EliteaAI/elitea_issues#7324]
---

# ELITEA-5642: Compare Versions — Run settings & Schedules step compares the step limit and pairs schedules by name

**Module:** pipelines · **Priority:** high · **Type:** functional

**Objective:** Verify the Run settings & Schedules step: step limit, schedule pairing, labels, the empty state and the non-admin view.

## Preconditions

- User is logged in to `{{base_url}}` with the **Admin** role in a team project
- A second user with the Editor role who owns no schedules on the pipeline
- A pipeline with two versions and no Printer or HITL node (schedules need that). Example: [qa-cv-schedule.yaml](../../../../test-data/pipeline-compare-versions/qa-cv-schedule.yaml) as `base`, then Save as version `v2`
- The two versions have different step limits (Configuration → Advanced) and these schedules (pipeline → Schedules → + Add):

## Test Data

Any data that meets the Preconditions works. The values in *Example* come from the linked test-data files and are the ones used in the step examples.

| Field | Requirement | Example |
|-------|-------------|---------|
| Step limits | different per version | `base` 25, `v2` 50 |
| Same-name pair | one schedule name on both versions with a different time and approval | `S-Same`: base 09:00 Run without asking; v2 18:00 Pause and ask me |
| Paused | a paused schedule | `S-Paused` on base |
| One-side-only | a schedule only on each version | `S-BaseOnly` on base, `S-V2Only` on v2 |
| Duplicate name | two schedules with the same name on one version | two `S-Dup` on v2 (08:00, 20:00) |
| Prompt run | a schedule with Starting input = Prompt | `S-Prompt` on v2, text `hello` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Compare the two versions → go to step 4 | Run settings & Schedules |
| 2 | Read Run settings | The step limits are shown and highlighted as changed (e.g. 25 vs 50). No Project context row |
| 3 | Read Schedules | The same-name pair is in one row with the differing fields highlighted; one-side-only schedules are on their own side; both duplicate-name schedules are shown (not merged); the paused one shows as paused |
| 4 | Read each schedule's labels | Approval "Run without asking" / "Pause and ask me" and Runs "Entrypoint" / "Prompt", matching each schedule form |
| 5 | Click **Open schedule** on a schedule | That schedule's page opens |
| 6 | As the second user (Editor), open the same compare at step 4 | Only that user's schedules are listed (here none) and the note "Only your schedules are shown." is shown |
| 7 | Compare two versions of a pipeline without schedules | "No schedules run this version." on both sides |

## Expected Final State

Run settings and schedules are compared correctly per version.

## Teardown

- Delete the pipelines, versions, schedules and tools created for this case

## Pass/Fail Criteria

**Pass:**
- Step limit diff, pairing, labels and the empty state are correct
- A non-admin sees only their own schedules

**Fail:**
- Schedules mispaired or merged
- Wrong labels
- Other users' schedules shown to a non-admin

## Notes

- Step 2 "No Project context row" fails until EliteaAI/elitea_issues#7669 is fixed
- The schedule Run mode is the **Starting input** toggle (Entrypoint / Prompt) in the schedule form
- The "Schedules" heading currently appears only in the left column (minor, listed in #7669)
