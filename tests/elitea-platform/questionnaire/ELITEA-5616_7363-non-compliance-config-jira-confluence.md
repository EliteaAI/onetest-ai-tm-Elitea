---
id: ELITEA-5616
title: "The same engine answers a non-compliance questionnaire from Jira and Confluence"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answering, issue:7363]
requirements: [7363]
---
# ELITEA-5616: The same engine answers a non-compliance questionnaire from Jira and Confluence

**Module:** Questionnaire (Answering) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7363 · **AC:** AC6

**Objective:** Verify no code change is needed for a product questionnaire with Jira and Confluence as primary sources.

**Coverage:**
- Config with only a Jira and a Confluence source
- Domain from the question (e.g. CRM contact management)
- Jira references: key, summary, link
- Statuses follow the evidence (Suggested on stub issues)

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-answering/README.md`
- Config **QA-Answering-NC**: a Jira project with product issues and a Confluence space, both primary

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-32b_answering_product.xlsx` (P-1 contact search, P-2 calendar) |

See `test-data/questionnaire-answering/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New run with the config and the file; Confirm in review. | Finished. |
| 2 | Open P-1 and P-2. | Answered or Suggested from the matching issues, with key, summary and link. |

## Expected Final State

Any questionnaire type works with the same engine.

## Pass/Fail Criteria

**Pass:**
- Both answered from Jira/Confluence with references

**Fail:**
- Not found while the issues exist
- Error for a non-policy source
