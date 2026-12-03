---
id: ELITEA-5388
title: "Microsoft Graph toolkit saves a download to an artifact and uploads it back"
priority: medium
type: integration
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, feat:toolkits, int:oauth]
requirements: [EliteaAI/elitea_issues#7417]
---

# ELITEA-5388: Microsoft Graph toolkit saves a download to an artifact and uploads it back

**Module:** artifacts · **Priority:** medium · **Type:** integration

---

## Preconditions

- Microsoft Graph toolkit configured with a stored login and POST allowed in toolkit settings
- An agent uses the toolkit
- OneDrive file `qa-7417.docx` (under 25 MB) exists
- A file over 25 MB exists in an artifact bucket

---

## Test Data

| Field | Value |
|-------|-------|
| Source file | `qa-7417.docx` |
| Copy name | `qa-7417-copy.docx` |
| Upload limit | 25 MB |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Ask the agent to download `qa-7417.docx` | The agent returns an artifact reference instead of binary content |
| 2 | Open **Artifacts** and find the saved file | The file is present and opens |
| 3 | Ask the agent to upload the file from artifacts to OneDrive as `qa-7417-copy.docx` | The upload succeeds; the copy is in OneDrive with the same content |
| 4 | Ask the agent to upload the over-25 MB file from artifacts | The upload is refused with a clear size-limit message |

---

## Expected Final State

Graph binaries round-trip through artifacts and the size limit is enforced.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- Download saved to artifacts, upload back works, >25 MB refused

**Fail:**
- Any step produces an error or unexpected result
- Binary content is returned inline
- Upload fails or the size limit is not enforced

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC24
