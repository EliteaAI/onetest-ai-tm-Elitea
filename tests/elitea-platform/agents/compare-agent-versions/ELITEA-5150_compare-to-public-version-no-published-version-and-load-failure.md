---
id: ELITEA-5150
title: "Compare to Public Version — Dialog handles a public agent with no published version and a failed public request"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5150: Compare to Public Version — Dialog handles a public agent with no published version and a failed public request

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify the empty state and the error state of the Public version selector, and that Compare cannot be started without a public version.

**Coverage:**
- The public agent has no published version
- The public versions request fails, then succeeds after a retry

## Preconditions
- **User B** has a fork of `PUB-Main`.
- **User A** can unpublish and republish `PUB-Main`.
- Browser DevTools are available for request blocking.

## Test Data
| Field | Value |
|-------|-------|
| Empty text | `The public agent has no published version.` (`data-testid=compare-public-empty`) |
| Error text | `Failed to load the public versions. Please try again.` (`data-testid=compare-public-error`) |
| Request to block | the `public_application` request for the parent `PUB-Main` ID |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As User A, unpublish every version of `PUB-Main` | `PUB-Main` is not in the public catalog |
| 2 | As User B, reload the fork and open the version menu | Record whether **Compare to public version** is still shown. The fork meta still records the parent, so it is expected to be shown |
| 3 | Open **Compare to public version** | The Public version area shows "The public agent has no published version." |
| 4 | Check the **Compare** button | Disabled |
| 5 | Close the dialog. As User A, republish `PUB-Main` | Published |
| 6 | As User B, block the `public_application` request in DevTools and open the dialog | The Public version area shows "Failed to load the public versions. Please try again." Compare is disabled |
| 7 | Unblock the request, close the dialog and reopen it | The public versions load and the newest one is preselected. Compare is enabled |
| 8 | Click **Compare** | The wizard opens normally |

## Expected Final State
The dialog never gets stuck and never starts a comparison without a public version. It recovers after the request succeeds.

## Teardown
- Make sure `PUB-Main` is published again and request blocking is off

## Pass/Fail Criteria

**Pass:**
- The empty and error messages are shown, Compare is disabled in both states, and the dialog recovers

**Fail:**
- An endless spinner, a crash or blank dialog, or Compare is enabled with no public version
