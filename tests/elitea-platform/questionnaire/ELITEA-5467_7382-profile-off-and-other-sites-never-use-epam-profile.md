---
id: ELITEA-5467
title: "Other SharePoint sites never use the EPAM profile; Site Profile off falls back to the generic mode"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:toolkits, int:sharepoint, issue:7382, issue:7705]
requirements: [7382, 7705]
---
# ELITEA-5467: Other SharePoint sites never use the EPAM profile; Site Profile off falls back to the generic mode

**Module:** Questionnaire (SharePoint portal mode) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7382 · **Task:** #7705 AC14, AC15

**Objective:** Verify that the EPAM profile is limited to the policy site and can be switched off.

**Coverage:**
- Another site: no profile metadata
- Site Profile = off on the policy site
- Fallback reported as a warning

## Preconditions

- Logged in to {{base_url}} as a project admin
- A SharePoint toolkit with a **delegated Microsoft (Graph) sign-in**; the toolkit shows "Connected!"
- A SharePoint toolkit pointing to `https://epam.sharepoint.com/sites/policy` (policy.epam.com), with read access
- Portal test site prepared as in `test-data/sharepoint-portal-mode/README.md` (library `QA_Portal`, 4 published pages, site navigation, attached PDF)

## Test Data

| Field | Value |
|-------|-------|
| Index 1 | test site, Include Site Pages on (e.g. qa_pages) |
| Index 2 | policy site, Site Profile = off, Limit Files 20 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open index 1 summary and a document's metadata. | No Areas groups, no `area`, `sub_area`, `country_variant`; no area tree. QA_PolicyE-IN has no country_variant. |
| 2 | Create index 2 on the policy site with Site Profile `off`. | Indexing completes. |
| 3 | Check index 2. | No area metadata, no Areas groups; area tree state `off` or absent. |
| 4 | Check that a profile fallback is never silent: when the portal structure can't be read the summary shows "The portal profile was not used: …". | Warning text with the reason; generic mode used. |

## Expected Final State

The profile applies only to policy.epam.com and only when not switched off.

## Pass/Fail Criteria

**Pass:**
- No profile on other sites
- off works
- Fallback has a warning

**Fail:**
- Area metadata on another site
- off ignored
