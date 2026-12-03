---
id: ELITEA-5376
title: "Skill files, conversation export and chat restore still work after the bucket-check change"
priority: high
type: integration
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:backend, feat:skills, feat:backup-restore]
requirements: [EliteaAI/elitea_issues#7862]
---

# ELITEA-5376: Skill files, conversation export and chat restore still work after the bucket-check change

**Module:** artifacts · **Priority:** high · **Type:** integration

---

## Preconditions

- User has a project with a skill that has reference files
- A chat in the project has a file attachment

---

## Test Data

| Field | Value |
|-------|-------|
| Skill reference file | `qa-7862-ref.md` |
| Chat attachment | any existing attachment |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the skill, add the reference file `qa-7862-ref.md` and save | The skill saves without error |
| 2 | Reopen the skill and open `qa-7862-ref.md` | The file opens with its content |
| 3 | Open the chat with the attachment and export it **With attachments** | The export downloads; it contains the attachment with its original name and format |
| 4 | Create a project backup, then restore the chat from the backup into a test project | The restore completes |
| 5 | Open the restored chat and its attachment | The attachment is shown and opens |

---

## Expected Final State

Skill files, export and restore all read and write storage correctly.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- Every storage-backed flow completes with intact files

**Fail:**
- Any step produces an error or unexpected result
- A skill file, exported attachment or restored attachment is missing or fails to open

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC7
