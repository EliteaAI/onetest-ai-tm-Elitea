---
id: ELITEA-5464
title: "EPAM policy portal profile switches on by itself and builds the area tree"
priority: critical
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:toolkits, int:sharepoint, issue:7382, issue:7705]
requirements: [7382, 7705]
---
# ELITEA-5464: EPAM policy portal profile switches on by itself and builds the area tree

**Module:** Questionnaire (SharePoint portal mode) · **Priority:** Critical · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7382 · **Task:** #7705 AC9, AC12

**Objective:** Verify that a normal SharePoint index of policy.epam.com turns the EPAM profile on with no extra setting, and that the areas are reported and filterable.

**Coverage:**
- Profile auto-detected by site URL
- Whole-site page walk forced
- Areas found / Documents with an area / Unassigned
- Area tree saved with built_at
- Search filter by area

## Preconditions

- Logged in to {{base_url}} as a project admin
- A SharePoint toolkit with a **delegated Microsoft (Graph) sign-in**; the toolkit shows "Connected!"
- A SharePoint toolkit pointing to `https://epam.sharepoint.com/sites/policy` (policy.epam.com), with read access

## Test Data

| Field | Value |
|-------|-------|
| Index name | qa_pol_areas |
| Form Name | EPAM Regulations |
| Include Extensions | [".pdf"] |
| Limit Files | 60 (smoke) or empty (full) |
| Site Pages Limit | 2000 |
| Other fields | defaults; Include Site Pages left off |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create the index with the data above. Do not tick Include Site Pages and leave Site Profile `auto`. | Indexing completes. |
| 2 | Open the summary. | Groups **Areas found**, **Documents with an area**, **Unassigned documents**. No warning "The portal profile was not used". |
| 3 | Check Areas found. | The portal areas, e.g. AI Compliance, Business Continuity, Data Privacy, … Security (14 on 2026-12-09). |
| 4 | Check the index meta (API: GET /api/v2/elitea_core/index_meta/prompt_lib/<project>/<toolkit>) → site_profile_tree of the last run. | profile `epam_policy`, state `ok`, `built_at` set, areas with document counts, `unassigned` = report count. |
| 5 | Search Index with filter {"area": {"$like": "%Security%"}}. | Every hit has Security in `area`. |

## Expected Final State

The profile is on with no setting; the area tree is saved and searchable.

## Pass/Fail Criteria

**Pass:**
- Profile on without settings
- Areas reported and in the tree
- Area filter works

**Fail:**
- Fallback warning on the policy site
- Area tree empty or without built_at
