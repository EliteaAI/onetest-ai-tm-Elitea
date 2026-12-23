---
id: ELITEA-5711
title: "Verify the upgrade keeps discovery on where 'project skills in chat' was on and removes the old setting"
priority: high
type: regression
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748]
---
# ELITEA-5711: Verify the upgrade keeps discovery on where 'project skills in chat' was on and removes the old setting

**Module:** Discoverability · **Priority:** High · **Type:** Regression

**Objective:** Verify that after upgrading to R-2.1.0, projects that had "project skills in chat" ON have Capability Discovery ON, which now also covers agents, pipelines and toolkits, and that the old "project skills in chat" setting no longer exists.

**Coverage:**
- Migration of "project skills in chat" ON to Capability Discovery ON
- Discovery after upgrade covers skills and agents
- Removal of the old setting from Admin and project settings
- Default for projects that had the old setting OFF

## Preconditions

- A test environment still on the release before R-2.1.0, with platform admin access
- Before the upgrade: "project skills in chat" is ON for `Project-ON` and OFF for `Project-OFF`
- Both projects contain the skill `code-reviewer` and the agent `weather-reporter`
- The environment is then upgraded to R-2.1.0

## Test Data

| Project | Old setting | Expected Capability Discovery after upgrade |
|-------|-------|-------|
| `Project-ON` | ON | ON |
| `Project-OFF` | OFF | Record the default (rollout decision is open) |

| Prompt | Value |
|-------|-------|
| Skill prompt | "Review this code: def f(x): return x+1" |
| Agent prompt | "What's the weather like in Yerevan?" |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | After the upgrade, open Admin → Features | A Capability Discovery switch is shown. There is no "project skills in chat" setting anywhere in Admin |
| 2 | Open Settings → General in `Project-ON` | Capability Discovery is ON. The old "project skills in chat" setting is gone |
| 3 | In `Project-ON`, start a new empty chat and send the Skill prompt, then in a new empty chat send the Agent prompt | Both the skill and the agent are found and run |
| 4 | Open Settings → General in `Project-OFF` and record the Capability Discovery state | The state matches the agreed rollout decision |
| 5 | In `Project-OFF`, start a new empty chat and send the Agent prompt | The result matches the switch state from step 4: the agent runs if ON, and is not discovered if OFF |

## Expected Final State

Projects that had project skills ON keep discovery ON after the upgrade, now covering agents, pipelines and toolkits too. The old setting no longer exists.

## Pass/Fail Criteria

**Pass:**
- `Project-ON` has Capability Discovery ON and discovers both skills and agents
- The old setting is removed from Admin and project settings
- `Project-OFF` behaves according to the agreed rollout decision

**Fail:**
- `Project-ON` loses discovery after the upgrade
- The old "project skills in chat" setting is still visible or still has an effect

## Notes

- Open question: the default for projects that had the old setting OFF depends on the rollout decision still open in #6748.
