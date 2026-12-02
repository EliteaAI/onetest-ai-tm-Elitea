---
id: ELITEA-5323
title: "Verify import and export keep disable-model-invocation / user-invocable keys"
priority: high
type: functional
module: skill-invocation-keys
status: draft
execution_type: manual
tags: [feat:skills, r-2.0.9]
requirements: [EliteaAI/elitea_issues#7184]
---

## Preconditions

- User is logged in to `{{base_url}}`
- Two `.md` files prepared locally: `deploy-demo.md` (`disable-model-invocation: true`) and `style-demo.md` (`user-invocable: false`) with unique names (e.g. `deploy-demo-imp`, `style-demo-imp`)

## Test Data

| Field | Value |
|-------|-------|
| Files | `deploy-demo.md`, `style-demo.md` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Skills → Import → select `deploy-demo.md` | Skill imported |
| 2 | Check the import message | `disable-model-invocation` is NOT listed as unused / "Kept but not used by ELITEA" |
| 3 | Open the imported skill's Instructions | Header contains `disable-model-invocation: true` |
| 4 | Repeat steps 1–3 for `style-demo.md` | `user-invocable: false` kept, not listed as unused |
| 5 | Attach both imported skills to an agent; repeat checks from ELITEA-5310, ELITEA-5311 and ELITEA-5314 | Behaviour matches the native skills |
| 6 | Export each imported skill and open the file | Each exported header still contains its key |

## Expected Final State

- Keys survive import and export and are honoured after import

## Pass/Fail Criteria

**Pass:**
- Keys kept on import, not reported as unused, behave correctly, present in export

**Fail:**
- Key dropped, reported as unused, or ignored at runtime
