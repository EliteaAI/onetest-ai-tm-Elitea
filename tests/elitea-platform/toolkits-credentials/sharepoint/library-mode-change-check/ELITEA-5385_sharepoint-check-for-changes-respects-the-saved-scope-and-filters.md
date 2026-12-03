---
id: ELITEA-5385
title: "SharePoint check_for_changes respects the saved scope and filters of the index"
priority: high
type: functional
module: indexing
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:questionnaire, issue:7684, p1]
requirements: ["EliteaAI/elitea_issues#7684"]
---

# ELITEA-5385: SharePoint check_for_changes respects the saved scope and filters of the index

**Module:** indexing · **Priority:** High (P1) · **Type:** Functional

**Objective:** Verify AC5 of #7684. The check lists the source with the index's own saved settings (path, form name, include and skip extensions, categories), so an item outside them is never counted as added.

---

## Preconditions

- Site **T**, toolkit **ST** and library **Lib7352**, with the categories from ELITEA-5380.
- Folder `Lib7352/Scope/` with `s1.pdf` (Area `Security`) and `s2.pdf` (Area `Security`).

---

## Test Data

| Index | Settings |
|---|---|
| `scp7684pdf` | `form_name="Lib7352"`, `path="Scope"`, `include_extensions=["*.pdf"]` |
| `scp7684png` | `form_name="Lib7352"`, `path="Scope"`, `skip_extensions=["*.png"]` |
| `scp7684cat` | `form_name="Lib7352"`, `path="Scope"`, `library_lists=["Lib7352"]`, `metadata_fields=["*", "area=category"]`, `categories=["Security"]` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Create the three indexes and run `check_for_changes` on each. | All three are `up_to_date`. |
| 2 | Upload `s3.docx` (Area `Security`) to `Scope/`, then check `scp7684pdf`. | `up_to_date`: the DOCX is outside `*.pdf`. |
| 3 | Upload `s4.png` to `Scope/`, then check `scp7684png`. | `added` holds `s3.docx` only, not `s4.png`. |
| 4 | Upload `out.pdf` to `Lib7352/` (outside `Scope/`), then check `scp7684pdf`. | `up_to_date`: the file is outside the path. |
| 5 | Upload `s5.pdf` with Area `Finance` to `Scope/`, then check `scp7684cat`. | `s5.pdf` is not in `added`. Only `s3.docx` (Security) is. |
| 6 | Change the Area of `s2.pdf` from `Security` to `Finance`, then check `scp7684cat`. | `s2.pdf` is reported as **removed**: it left the selected category. |
| 7 | Edit the settings of `scp7684pdf` to `include_extensions=["*.pdf","*.docx"]` (save only, do not run), then check it, if the UI allows saving without a run. | The check uses the saved configuration. If it differs from the last run, the reason or the warnings say that removed items can't be cleaned until a run with the same scope. |

---

## Expected Final State

Each index reports only items inside its own scope.

---

## Pass/Fail Criteria

**Pass:**
- Files outside the path, the extension filters or the categories are never in `added`.
- A file that leaves a selected category is reported as removed.

**Fail:**
- An out-of-scope file is counted as added, or the check ignores the index's saved settings.

---

## Notes

- The scope is read from `index_configuration` in the index meta row. The check takes no scope input.
