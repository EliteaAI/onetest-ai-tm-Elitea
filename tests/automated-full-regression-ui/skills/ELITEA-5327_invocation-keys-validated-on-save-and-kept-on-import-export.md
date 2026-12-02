---
id: ELITEA-5327
title: "Skills – Invocation Keys Are Validated on Save and Kept on Import and Export"
priority: high
type: functional
module: skills
status: draft
execution_type: manual
tags: [manual:UI:regression, feat:skills, r-2.0.9, issue:7184]
requirements: [EliteaAI/elitea_issues#7184]
---

# ELITEA-5327: Skills – Invocation Keys Are Validated on Save and Kept on Import and Export

**Module:** skills · **Priority:** high · **Type:** functional

**Objective:** Verify that a non-boolean value for `disable-model-invocation` / `user-invocable` is refused on save, and that both keys survive `.md` import and export without being reported as unused.

**Source manual cases:** ELITEA-5321, ELITEA-5323

---

## Preconditions

- An editable (not published) skill exists.
- A local file `deploy-demo-imp.md` with header `disable-model-invocation: true`.
- A local file `style-demo-imp.md` with header `user-invocable: false`.

---

## Steps

| # | Action | Expected result |
|---|---|---|
| 1 | In the skill's Instructions editor set `disable-model-invocation: "yes"` and Save. | Save is refused with an error naming `disable-model-invocation`. |
| 2 | Change it to `user-invocable: "no"` and Save. | Save is refused with an error naming `user-invocable`. |
| 3 | Skills → Import `deploy-demo-imp.md`. | Imported; the import message does not list `disable-model-invocation` as unused; the header keeps the key. |
| 4 | Skills → Import `style-demo-imp.md`. | Imported; `user-invocable` is not listed as unused; the header keeps the key. |
| 5 | Export both imported skills and open the files. | Each exported header still contains its key. |

---

## Pass/Fail Criteria

**Pass:** invalid values refused with the key named; keys kept through import and export.

**Fail:** an invalid value saves, or a key is dropped or reported as unused.
