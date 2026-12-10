---
id: ELITEA-5469
title: "SharePoint Sync now opens the Microsoft sign-in when the browser has no token, then syncs"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7356, issue:7685]
requirements: [7356, 7685]
---
# ELITEA-5469: SharePoint Sync now opens the Microsoft sign-in when the browser has no token, then syncs

**Module:** Questionnaire (Sources) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7356 · **Task:** #7685 AC1 (#7907)

**Objective:** Verify the sign-in flow of a SharePoint sync (bug #7907): the app asks ELITEA to open the sign-in instead of failing.

**Coverage:**
- Sync with no browser token → sign-in dialog
- Sync continues after sign-in
- Reuse of a valid token without a dialog
- Clear message when sign-in is cancelled

## Preconditions

- Logged in to {{base_url}} as a project admin
- Questionnaire app opened from ELITEA → Applications (the app runs inside ELITEA, so sign-in dialogs can open)
- A SharePoint source exists (ELITEA-5468)
- A fresh browser profile with no Microsoft token for the credential

## Test Data

| Field | Value |
|-------|-------|
| Source | QA-SP-TestSite |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the app from ELITEA → Applications, go to Sources, click **Sync now** on the SharePoint source. | ELITEA opens the "Configuration OAuth" sign-in dialog (no red error only). |
| 2 | Click **Authorize** and complete the Microsoft sign-in. | The dialog reports success; the sync starts by itself; the row shows Sync running, then OK. |
| 3 | Click **Sync now** again. | No dialog; the sync runs with the saved token. |
| 4 | Repeat step 1 in a new profile and **Cancel** the dialog. | The app shows "sign in to this credential in ELITEA, then sync again"; no sync starts. |
| 5 | Workaround check: open the SharePoint toolkit, Logout → Login, then Sync now in the app. | The sync starts. |

## Expected Final State

A sync never fails silently for lack of sign-in; the user can sign in from the app.

## Pass/Fail Criteria

**Pass:**
- Dialog opens when needed
- Sync continues after sign-in
- Cancel gives a clear message

**Fail:**
- Only a red error with no dialog (known: happens when the credential check passes but the browser holds no token)
- Sync does not continue after sign-in
