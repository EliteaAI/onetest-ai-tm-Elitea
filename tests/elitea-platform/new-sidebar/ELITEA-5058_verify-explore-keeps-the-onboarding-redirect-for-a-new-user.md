---
id: ELITEA-5058
title: "Verify Explore keeps the onboarding redirect for a user who has not completed onboarding"
priority: high
type: functional
module: new-sidebar
status: draft
execution_type: manual
tags: [r-2.0.9, eng:design, nfr:ui]
requirements: [EliteaAI/elitea_issues#7564, EliteaAI/elitea_issues#7560]
---
# ELITEA-5058: Verify Explore keeps the onboarding redirect for a user who has not completed onboarding

## Preconditions

- User is logged in to `{{base_url}}`
- The user is new and has not completed onboarding, so has no personal project yet

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |
| User | New user without a personal project |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open `{{base_url}}/app/` | The app opens as before for a new user |
| 2 | Click **Explore** and select any section | The onboarding page opens instead of the section page, as before the change |
| 3 | Check the sidebar | The sidebar is in a correct state and no chat is selected |
| 4 | Click **Explore**, point to a section, right-click it and choose **Open link in new tab** | The new tab follows the same onboarding redirect rule |
| 5 | Complete onboarding, then select a section from **Explore** | The section page opens and the sidebar collapses |

## Expected Final State

A user without a personal project is sent to onboarding; after onboarding, Explore works normally.

## Pass/Fail Criteria

**Pass:**
- Explore keeps the onboarding redirect, and after onboarding every section opens with auto-collapse

**Fail:**
- A section page opens before onboarding, an error appears, or Explore doesn't work after onboarding
