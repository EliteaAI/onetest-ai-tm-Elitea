---
id: ELITEA-5556
title: "An IT security question is not answered from a physical-security policy"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:answering, issue:7363]
requirements: [7363]
---
# ELITEA-5556: An IT security question is not answered from a physical-security policy

**Module:** Questionnaire (Answering) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7363 · **AC:** AC4

**Objective:** Verify the domain decides the documents: "security" in an IT question means information security.

**Coverage:**
- Domain "information security" recorded
- Information-security document cited, not the physical-security one
- A physical-access question may cite physical-security documents (domain "physical security")

## Preconditions

- Logged in to {{base_url}} as a project editor
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-answering/README.md`
- A small uploaded-files source (primary) with about 10 security and HR policy documents (see the test-data README), one of them about patch management; an additional Jira source with issues about deploying Elitea in a Kubernetes playground; the source also holds a physical-security instruction
- Config **QA-Answering**: that primary source, then the additional Jira source; exclusion: the patch management document; Max references 3
- A finished run of `TD-32_answering_security.xlsx` with config QA-Answering (Confirm in review with no change)

## Test Data

| Field | Value |
|-------|-------|
| Questions | A-1 "Is the information security policy protected against unauthorized modification?"; A-2 "How is physical access to the company offices controlled?" |

See `test-data/questionnaire-answering/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open A-1. | Domain information security; reference from an information-security document; no physical-security document. |
| 2 | Open A-2. | Domain physical security; references from physical/corporate security documents. |

## Expected Final State

Logical and physical security are kept apart.

## Pass/Fail Criteria

**Pass:**
- A-1 never cites a physical-security document

**Fail:**
- A-1 cites Physical Security WI
