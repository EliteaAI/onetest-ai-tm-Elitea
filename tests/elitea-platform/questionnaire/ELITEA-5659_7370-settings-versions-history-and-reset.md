---
id: ELITEA-5659
title: "A saved setting gets a version, new runs record it, and reset restores the shipped value"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:settings, issue:7370]
requirements: [7370]
---
# ELITEA-5659: A saved setting gets a version, new runs record it, and reset restores the shipped value

**Module:** Questionnaire (Settings) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7370 · **AC:** AC2, AC3

**Objective:** Verify versions, the run record and reset to default.

**Coverage:**
- Each save and each reset is a new version with user and time in History
- A run started after the save records the prompt version and models (Versions used); older runs keep their versions
- Reset to default asks first and brings back the shipped prompt or value; the reset is added to History
- Removing a rule line of the shipped prompt shows a warning naming the line, but saving is still possible

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A throwaway config with a small questionnaire
- A finished run R0 started before the change

## Test Data

| Field | Value |
|-------|-------|
| Setting | the topics prompt (add one line) and run retries 3 → 2 |

Use a throwaway config; restore every changed setting with Reset to default.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add a line to the topics prompt and save; set retries to 2 and save. | Both saved; History shows version 1 with your name and time. |
| 2 | Delete one "- " rule line from the answering prompt without saving. | A warning lists the missing line; Save stays enabled. Leave without saving. |
| 3 | Start a run R1 with the throwaway config and open it. | Versions used shows the topics prompt version 1; R0 still shows its old version. |
| 4 | Click Reset to default for both settings and confirm. | The dialog says the shipped text replaces the current one; the shipped values come back; History shows a reset version. |
| 5 | Open R1 again. | It still shows version 1. |

## Expected Final State

Every run can be traced to the prompts it used; the shipped defaults are one click away.

## Pass/Fail Criteria

**Pass:**
- Versions, run record and reset as described

**Fail:**
- A run without the version
- An old run changes its version
- Reset not in History
