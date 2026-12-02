---
id: ELITEA-5240
title: "Schedules — Toolkit Index: the owner's rights and credentials — editor limits, no access to a toolkit, a private credential of another user"
priority: high
type: functional
module: schedules
status: ready
execution_type: manual
tags: [feat:schedules, feat:indexer, feat:roles-permissions, nfr:security, issue:7442, r-2.0.9]
requirements: ["EliteaAI/elitea_issues#7442"]
---

# ELITEA-5240: Schedules — Toolkit Index: the owner's rights and credentials — editor limits, no access to a toolkit, a private credential of another user

**Module:** schedules · **Priority:** High · **Type:** Functional

**Objective:** Verify rule 4 (the run uses the toolkit's credentials resolved as the **owner**), rule 9 (the creator owns it; an admin manages all), rule 2 and AC 26 (access to the toolkit). Verified by API on stage2 (project 126) on 2026-12-02. With `schedules.admin` removed from the editor role: editor list = own only; GET / PUT / run / pause / delete on the admin's = 404, change owner = 403. Toolkit with the admin's private Confluence credential: admin-owned run Success, editor-owned run Failed (also when the admin clicks Run now).

---

## Preconditions

- Team project **P** with a pgvector connection; admin **ADM**, editor **ED** (no `schedules.admin` permission), viewer **VW**.
- Toolkit **TK1** (for example Confluence, **project** credential) with index **IX1**, run at least once (Indexed). A second index **IX2** on TK1 (or another toolkit) without a schedule.
- Toolkit **TK0** with no index (for example Jira).
- Admin Portal → Configuration → Schedules → **Index Schedules**: Toolkit Index Scheduling Enabled = on; Toolkit Index Schedules Minimum Interval = **1440** (default).
- Toolkit **TKP** (Confluence) uses ADM's **private** credential (from ADM's personal project), with index **IXP**. ED has no Confluence credential of their own.
- Toolkit **TKH** (for example GitHub) that ED cannot open (private folder / no access), with an index.

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | As ED, open + Schedule → Toolkit Index → Toolkit. | TKH is not listed. By API a schedule on TKH → 404. |
| 2 | As ED, create a schedule **SE** on TKP / IXP. | Saved; the owner is ED; the row menu has no Change owner. |
| 3 | As ED, open Settings → Schedules. | Only ED's own schedules. ADM's S1 is not listed; by API GET / PUT / run / pause / delete on S1 → 404, change owner → 403. |
| 4 | As ED, click **Run now** on SE. | The run **fails** (ED has no access to ADM's private credential). **Record** the reason: expected to name the credential, e.g. "private credential … not found". |
| 5 | As ADM, open SE and click **Run now**. | The run still runs as ED and fails the same way (it does not borrow ADM's credential). |
| 6 | As ADM, **Change owner** of SE to ADM. Run now. | Success (ADM's private credential is used). ED gets a notice about the change. |
| 7 | As ADM, change the owner back to ED and edit SE's description. | Saved. ED gets a notice that an admin edited the schedule. |
| 8 | As VW, open Settings → Schedules. | No + Schedule; no create / run (API 403). |

---

## Expected Final State

SE owned by ED; S1 owned by ADM.

---

## Pass/Fail Criteria

**Pass:**
- The run always uses the owner's credentials, ED manages only own schedules, and toolkits ED can't open are never offered.

**Fail:**
- ED sees or changes ADM's schedule, a run borrows the clicker's credential, or TKH is offered to ED.

---

## Notes

Stage2 2026-12-02: the editor-owned run fails with the generic reason "the run could not start" instead of naming the private credential (possible bug, not filed yet).
