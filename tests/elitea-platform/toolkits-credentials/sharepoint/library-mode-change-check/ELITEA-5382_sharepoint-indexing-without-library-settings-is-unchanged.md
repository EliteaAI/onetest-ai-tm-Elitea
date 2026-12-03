---
id: ELITEA-5382
title: "SharePoint indexing without the library settings is unchanged, and the settings are kept per index"
priority: high
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7352, r-2.0.9, p1]
requirements: ["EliteaAI/elitea_issues#7352"]
---

# ELITEA-5382: SharePoint indexing without the library settings is unchanged, and the settings are kept per index

**Module:** indexing · **Priority:** High (P1) · **Type:** Functional

**Objective:** Verify AC5 and AC6 of #7352. Users who don't set the new options see no change. Two indexes on one toolkit keep their own library settings. It works with the default OAuth app and with a custom app.

---

## Preconditions

- Site **T** and library **Lib7352** from ELITEA-5379.
- Toolkit **ST** with the default SharePoint OAuth app credential (#6823).
- Toolkit **SC** for the same site with a **custom app** delegated credential (your own client id and secret).
- A SharePoint toolkit **SO** created before #7352, with a saved tool selection.

---

## Test Data

| Index | Toolkit | Settings |
|---|---|---|
| `plain7352` | ST | `form_name="Lib7352"` only |
| `lm7352` | ST | `form_name="Lib7352"`, `library_lists=["Lib7352"]`, `metadata_fields=["*", "area=category"]` |
| `cust7352` | SC | same as `lm7352` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create `plain7352` and open a chunk's metadata. | The metadata is as before #7352: `id`, `Name`, `Path`, `updated_on`, ... There is no `metadata_status`, `web_url`, `file_name`, `library_*` or list fields. |
| 2 | Create `lm7352` in the same toolkit. | Its chunks have the list fields, as in ELITEA-5378. |
| 3 | Re-run `plain7352` (no clean). | It still has no list fields, so `lm7352`'s settings did not leak. |
| 4 | Open the toolkit's index list and check each index's saved configuration. | `plain7352` shows empty Library lists, Metadata fields and Categories. `lm7352` shows its own values. |
| 5 | Create `cust7352` in SC. | It completes with the same list fields as `lm7352`. |
| 6 | Open toolkit SO and check its tools. | `list_library_categories` and `check_for_changes` are **not** selected until you select them. The existing tools still work. |
| 7 | In SO, select `list_library_categories`, save, and run it. | It works. |

---

## Expected Final State

The plain index behaves as before. The library settings are kept per index, and both credential types work.

---

## Pass/Fail Criteria

**Pass:**
- `plain7352` has no new metadata keys.
- Each index keeps its own settings, and the custom app credential works.

**Fail:**
- The new keys appear on an index without the settings, or the settings of one index change another.
- The custom app credential fails in library mode.

---

## Notes

- Library mode needs delegated Microsoft Graph access. With an app-only or REST-only credential, record what happens: an error or empty metadata.
