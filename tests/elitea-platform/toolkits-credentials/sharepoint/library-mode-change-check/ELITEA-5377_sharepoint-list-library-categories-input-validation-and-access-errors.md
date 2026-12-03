---
id: ELITEA-5377
title: "SharePoint list_library_categories: input validation and access errors are readable"
priority: medium
type: negative
module: toolkits
status: draft
execution_type: manual
tags: [feat:toolkits, int:sharepoint, feat:questionnaire, issue:7352, r-2.0.9, p2]
requirements: ["EliteaAI/elitea_issues#7352"]
---

# ELITEA-5377: SharePoint list_library_categories: input validation and access errors are readable

**Module:** toolkits · **Priority:** Medium (P2) · **Type:** Negative

**Objective:** Verify that wrong input or a refused sign-in gives a clear error message and no stack trace, and that no list name ever turns into a request path.

---

## Preconditions

- The toolkit **S** from ELITEA-5376 (delegated Graph sign-in to a site with library `EPAM Regulations`).
- For step 9: a second SharePoint toolkit **S2** whose site URL has no site path (`https://<tenant>.sharepoint.com`).

---

## Test Data

| Input | Value |
|---|---|
| 11 list names | `["L1", "L2", ..., "L11"]` |
| Long name | a string of 256 characters |
| Special names | `R&D Docs`, `Документы`, `a/b`, `../Shared Documents` |

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `list_library_categories` with `library_lists=[]`. | Error: "Pass the names of the library lists to read (library_lists)." |
| 2 | Run it with `library_lists=["   "]`. | The same error. A blank name is dropped. |
| 3 | Run it with `library_lists=["No Such Library 7352"]`. | Error: "Library list 'No Such Library 7352' was not found on the site." |
| 4 | Run it with the 11 names. | Error: "At most 10 library list names can be set; 11 were given." |
| 5 | Run it with the 256-character name. | Error: "A library list name is longer than 255 characters." |
| 6 | Run it with each special name. | Each gives "Library list '<name>' was not found on the site." (or the list, if one exists with that name). There is no HTTP 400 or 404 from a broken URL, and `a/b` or `../` never opens another path. |
| 7 | Run it with `library_lists=["EPAM Regulations"]` and `metadata_fields=["=category"]`, then with `["area="]`. | "A metadata field entry has no source field name.", then "A metadata field entry maps to an empty name." |
| 8 | Log out of the SharePoint sign-in (or revoke the token), then run it with a valid list. | The toolkit asks you to sign in again, or shows "SharePoint refused the credential (HTTP 401). Sign in again." |
| 9 | In S2, run it with any list name. | Error: "Library mode needs an https SharePoint site URL with a site path." |

---

## Expected Final State

No request is sent with an unchecked list name, and nothing is changed.

---

## Pass/Fail Criteria

**Pass:**
- Every step returns the readable message above.
- The chat or the test panel stays usable after each error.

**Fail:**
- A stack trace, a generic "Something went wrong", or an HTTP error caused by a list name in the URL.
- The tool returns data for an invalid input.

---

## Notes

- Lists are found by comparing names with the site's list catalogue, and only Graph ids are used in URLs. Step 6 checks this from the outside.
- Duplicate list names on one site give "Several lists on the site are called '<name>'." This is hard to set up, so it is not a step.
