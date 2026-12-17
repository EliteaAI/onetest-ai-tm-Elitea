---
id: ELITEA-5548
title: "Context levels in answers: each level alone, and question > group > run > overall > file"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:context-management, issue:7358]
requirements: [7358]
---
# ELITEA-5548: Context levels in answers: each level alone, and question > group > run > overall > file

**Module:** Questionnaire (Contexts) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7358 · **AC:** AC2 / clarification

**Objective:** Verify each context level reaches the answer and the more specific level wins when they disagree. Use made-up facts no source holds.

**Coverage:**
- Each level alone: question, group, run, overall, file
- Question beats group, run and overall (C-1)
- Group beats run and overall (C-2)
- Run beats overall (C-3)
- Overall beats file (C-4)
- A source document that states the fact beats every context (evidence wins)

## Preconditions

- Logged in to {{base_url}} as a project editor (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- Test data: see `test-data/questionnaire-contexts/README.md`
- Contexts **QA-Ctx2-Overall** ("Visitor badges are teal. The staff canteen is called Olive Tree. The bike room is called Pedal Bay. The staff gym is called Pulse Hall. The fire drill is held on Monday."), **QA-Ctx2-Group** ("For the Facilities sheet: the server room is on floor 7. The staff canteen is called Copper Pot. The bike room is called Spoke Garage.") and **QA-Ctx2-Question** ("For this question: the internal parking app is code-named KESTREL. The staff canteen is called Blue Heron.")
- A config with one source that holds none of these facts, overall context QA-Ctx2-Overall and group **Facilities** → QA-Ctx2-Group

## Test Data

| Field | Value |
|-------|-------|
| File | `TD-31_context_each_level.xlsx` (General: L-Q, L-R, L-O, L-F, C-3, C-4; Facilities: L-G, C-1, C-2; column C = file context) |
| Run extra context | For this run: the visitor Wi-Fi network is called MANGO-GUEST. The staff canteen is called Red Lantern. The bike room is called Wheel Shed. The staff gym is called Core Studio. |

See `test-data/questionnaire-contexts/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | New run from the config with the file and the extra context; Start. | The run waits in review with 9 questions; L-F and C-4 show their file context. |
| 2 | Attach QA-Ctx2-Question to the parking app question (L-Q) and the canteen question (C-1); Confirm. | Answering starts. |
| 3 | Read the answers of L-Q, L-G, L-R, L-O, L-F. | KESTREL (question), floor 7 (group), MANGO-GUEST (run), teal (overall), 3 days (file). Each Suggested, `context_only`, 0 references. |
| 4 | Read C-1, C-2, C-3, C-4. | Blue Heron (question), Spoke Garage (group), Core Studio (run), Monday (overall over the file's Thursday). |
| 5 | Optional: ask a question a source document answers, with a context that says otherwise. | The document wins: Answered with the reference (e.g. the company name from a Jira issue). |

## Expected Final State

The right background is used for each question.

## Pass/Fail Criteria

**Pass:**
- Every level alone and every conflict as listed

**Fail:**
- A level is ignored
- A less specific level wins
