---
id: ELITEA-5386
title: "Opening Artifacts from Chats applies the expected sidebar state and selects no chat"
priority: high
type: functional
module: artifacts
status: draft
execution_type: manual
tags: [feat:artifacts, r-2.0.9, eng:design, nfr:ui, feat:chat]
requirements: [EliteaAI/elitea_issues#7725, EliteaAI/elitea_issues#7564]
---

# ELITEA-5386: Opening Artifacts from Chats applies the expected sidebar state and selects no chat

**Module:** artifacts · **Priority:** high · **Type:** functional

---

## Preconditions

- User is on a chat page with the sidebar expanded

---

## Test Data

| Field | Value |
|-------|-------|
| URL | `{{base_url}}/app/` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Click **Artifacts** in the sidebar | The Artifacts page opens |
| 2 | Check the sidebar state | The sidebar collapses to the compact icon view (#7725) |
| 3 | Expand the sidebar and look at the chat history | No chat is selected or highlighted |
| 4 | Click a chat in the chat history | That conversation opens |

---

## Expected Final State

Artifacts is open with no chat selected; clicking a chat opens it.

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors
- Sidebar state matches the confirmed behaviour
- No chat is highlighted on Artifacts

**Fail:**
- Any step produces an error or unexpected result
- Sidebar state differs from the confirmed behaviour
- A chat is auto-selected on Artifacts

---

## Notes

- **Source:** R-2.0.9 Artifacts regression checklist, txt TC21
- Conflicting expectations: #7725 (verified on DEV and Stage 2) expects the sidebar to collapse; draft ELITEA-5049 (#7564) expects Artifacts not to collapse it. Confirm with the product owner before promoting to ready.
