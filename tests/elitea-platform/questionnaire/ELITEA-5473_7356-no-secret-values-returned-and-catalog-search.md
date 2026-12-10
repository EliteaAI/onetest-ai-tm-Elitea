---
id: ELITEA-5473
title: "No credential secret is ever returned; the catalog can be searched by name and category"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7356, issue:7688]
requirements: [7356, 7688]
---
# ELITEA-5473: No credential secret is ever returned; the catalog can be searched by name and category

**Module:** Questionnaire (Sources) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7356 · **Task:** #7688 AC5, AC7

**Objective:** Verify that source responses hold only credential references, and the catalog search.

**Coverage:**
- Source list and detail responses
- Credential picker response
- Catalog name search (case-insensitive)
- Category filter
- Paging

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (the app runs inside ELITEA, so sign-in dialogs can open)
- Sources of every type exist (ELITEA-5468, 5471, 5472)

## Test Data

| Field | Value |
|-------|-------|
| Search | `backgroundcheck` on the policy source |
| Category | e.g. Security |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open DevTools → Network. Open Sources, then each source detail. | Responses of `sources` and `sources/<id>` hold `credential: {elitea_title, label}` and settings only; no token, password, secret or API key values. |
| 2 | Open Add source → credential picker. | `sources/credentials` lists title, label, uuid only. |
| 3 | Policy source → Items → search `backgroundcheck`. | All Background Check Screening files (62 on 2026-12-10); search is case-insensitive. |
| 4 | Pick a Category. | Only items of that category; the result answers in under 1 s. |
| 5 | Page through the list. | Paging works (e.g. 379 items · page 1 of 8). |

## Expected Final State

No secret leaves the server; the catalog is searchable.

## Pass/Fail Criteria

**Pass:**
- No secret values
- Name and category search work

**Fail:**
- Any secret value in a response
- Search misses items or ignores the category
