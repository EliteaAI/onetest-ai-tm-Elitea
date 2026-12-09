---
id: ELITEA-5466
title: "Country versions get country_variant and a link to the global policy; document_type comes from the library folder"
priority: medium
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:toolkits, int:sharepoint, issue:7382, issue:7705]
requirements: [7382, 7705]
---
# ELITEA-5466: Country versions get country_variant and a link to the global policy; document_type comes from the library folder

**Module:** Questionnaire (SharePoint portal mode) · **Priority:** Medium · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7382 · **Task:** #7705 AC13

**Objective:** Verify the country version tagging and the document type.

**Coverage:**
- -XX suffix → country_variant
- global_policy link
- Global file → GLOBAL
- document_type = first library folder

## Preconditions

- Logged in to {{base_url}} as a project admin
- A SharePoint toolkit with a **delegated Microsoft (Graph) sign-in**; the toolkit shows "Connected!"
- A SharePoint toolkit pointing to `https://epam.sharepoint.com/sites/policy` (policy.epam.com), with read access

## Test Data

| Field | Value |
|-------|-------|
| Index name | qa_pol_bcs |
| Path | the Background Check Screening folder of EPAM Regulations |
| Example | EPAM_BackgroundCheckScreening-IN.pdf |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create an index limited to the Background Check Screening folder (Path field). | Indexing completes. |
| 2 | Search and open EPAM_BackgroundCheckScreening-IN.pdf. | `country_variant` = IN, `global_policy` = the global Background Check Screening policy file. |
| 3 | Open the global policy file. | `country_variant` = GLOBAL. |
| 4 | Check `document_type` of a few files. | Equals the first folder under EPAM Regulations (e.g. Corporate Governance Policies, Work Instructions). |

## Expected Final State

Country versions are linked to their global policy.

## Pass/Fail Criteria

**Pass:**
- IN tagged and linked
- Global file is GLOBAL
- document_type correct

**Fail:**
- Country file tagged GLOBAL
- No global_policy link
