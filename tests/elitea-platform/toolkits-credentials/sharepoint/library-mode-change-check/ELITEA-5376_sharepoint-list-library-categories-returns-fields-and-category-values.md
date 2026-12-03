---
id: ELITEA-5376
title: "SharePoint list_library_categories returns the list fields and the category values with counts"
priority: high
type: functional
module: toolkits
status: draft
execution_type: manual
tags: [feat:toolkits, int:sharepoint, feat:questionnaire, issue:7352, r-2.0.9, p1]
requirements: ["EliteaAI/elitea_issues#7352"]
---

# ELITEA-5376: SharePoint list_library_categories returns the list fields and the category values with counts

**Module:** toolkits · **Priority:** High (P1) · **Type:** Functional

**Objective:** Verify that the new read tool `list_library_categories` reads the library list items (no file content) and returns the metadata field names and the distinct category values with item counts. Without a field stored as `category`, it returns no categories and a mapping hint.

---

## Preconditions

- A user with access to project **P**, logged in to `{{base_url}}`.
- A SharePoint toolkit **S** in P with a **delegated Microsoft Graph** credential (the default SharePoint OAuth app). Its site URL is `https://epam.sharepoint.com/sites/policy`, or another site with a document library that has list columns.
- `list_library_categories` is selected in the toolkit tools (a new toolkit has it by default).

---

## Test Data

| Field | Value |
|---|---|
| Library list | `EPAM Regulations` (443 items on 2026-12-03) |
| List columns | `Document Area` (multi-value), `Location Country` (multi-value), approver, approval date, EPAM Document ID |
| Mapping | `["*", "area=category"]` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In S → **Test settings** (or in chat with S), run `list_library_categories` with `library_lists=["EPAM Regulations"]` and no `metadata_fields`. | The tool succeeds. `lists` = `["EPAM Regulations"]`, and `items` = the number of list items (443). |
| 2 | Check `metadata_fields` in the result. | Readable snake_case names, for example `area`, `country`, `approver`, `approval_date`, `document_id`. No system columns: `created`, `modified`, `author`, `editor`, `file_leaf_ref`, or names that start with `_`. |
| 3 | Check `categories` and `note`. | `categories` is `[]`. `note` = "No field is stored as `category`. Map one in metadata_fields with the name list_library_categories shows, for example [\"*\", \"area=category\"]." |
| 4 | Run it again with `metadata_fields=["*", "area=category"]`. | `categories` holds the Document Area values, each as `{"value": ..., "items": N}`. There are 47 distinct values on 2026-12-03, for example `Information Management` (27) and `Artifact Management` (7). |
| 5 | Check the order and the counts. | The values are sorted by `items`, most used first, then by name. An item with two areas adds 1 to each of them. The same value in different case shows only once. |
| 6 | Check `metadata_fields` in the result of step 4. | `category` is listed and `area` is not (the mapping took it). The other fields are still listed. |
| 7 | Run it with `metadata_fields=["*", "area=category", "DoesNotExist"]`. | It succeeds and also returns `unresolved_metadata_fields: ["DoesNotExist"]`. |
| 8 | Compare the values with the policy site UI (the area filter of the library view). | Every area shown in the SharePoint view is in `categories`. |

---

## Expected Final State

Nothing changes in SharePoint or in any index. The tool only reads list items.

---

## Pass/Fail Criteria

**Pass:**
- Field names are readable, and no system columns appear.
- With no mapping, there are no categories and the hint is shown. With `area=category`, the area values are returned with correct counts, most used first.
- An unknown mapping is reported in `unresolved_metadata_fields`, not as an error.

**Fail:**
- The tool fails or returns raw internal names (`Document_x0020_Area`) or system columns.
- The counts are wrong, or the values are duplicated by case.

---

## Notes

- The default name of `DocumentArea` is `area`, not `category`, although the ticket says "Category = Document Area". Users must map `area=category`. This was raised as an open question to the developers.
- On the policy site, mapping `subarea=category` returns `###` for 380 items. This is source data, not a bug, but an agent or the wizard will show it as a category.
