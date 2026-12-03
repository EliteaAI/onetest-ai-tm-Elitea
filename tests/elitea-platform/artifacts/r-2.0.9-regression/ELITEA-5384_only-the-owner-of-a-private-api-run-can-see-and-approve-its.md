---
id: ELITEA-5384
title: "Only the owner of a private API run can see and approve its sensitive-tool pause"
priority: critical
type: security
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:api, feat:roles-permissions, nfr:security]
requirements: [EliteaAI/elitea_issues#7808]
---

# ELITEA-5384: Only the owner of a private API run can see and approve its sensitive-tool pause

**Module:** artifacts · **Priority:** critical · **Type:** security

---

## Preconditions

- Team project with an **admin** user and an **editor** user
- Agent `QA-SCH Agent Artifact` with `create_file` set as sensitive

---

## Test Data

| Field | Value |
|-------|-------|
| Admin prompt | `call create_file to create 'qa-7808.txt' with text 'x' in bucket qa-sch, then answer DONE.` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As the admin, send the predict request over REST | The run pauses for `create_file` and a private Run History row is written |
| 2 | As the editor, open the agent's Run History | The admin's private run is not listed |
| 3 | As the editor, `GET` the run's conversation through the REST API | The request is denied |
| 4 | As the editor, try to approve the pending `create_file` call through the API | The approval is rejected |
| 5 | Open bucket `qa-sch` | `qa-7808.txt` was not created |

---

## Expected Final State

Another member could neither see nor approve the private run.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- Editor is denied at every step
- No file is created

**Fail:**
- Any step produces an error or unexpected result
- The editor can see, read or approve the admin's private run

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC18
