---
id: ELITEA-1867
title: "Artifact Toolkit Creation – Existing Bucket Name Is Accepted, Cancel Creates Nothing"
priority: medium
type: functional
module: artifacts
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:artifacts]
requirements: []
---

# ELITEA-1867: Artifact Toolkit Creation – Existing Bucket Name Is Accepted, Cancel Creates Nothing

**Module:** artifacts · **Priority:** medium · **Type:** functional

**Objective:** Verify two paths of Artifact Toolkit creation on v1: saving a toolkit with the name of an existing bucket works without an error and creates no second bucket, and cancelling the creation (Cancel, then Discard in the warning) creates neither a toolkit nor a bucket.

---

## Preconditions

- User is logged in to the Elitea platform.
- A bucket named "new-bucket" already exists in the project.

---

## Test Data

| Field | Value |
|-------|-------|
| Existing bucket name | new-bucket |
| New toolkit name (existing bucket test) | my-duplicate-toolkit |
| Toolkit name (cancel test) | cancelled-toolkit |
| Bucket name (cancel test) | cancelled-bucket |
| Cancel warning | Are you sure you want to cancel creation of this toolkit? |

---

## Steps

### Part 1: Saving With an Existing Bucket Name Is Accepted

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Navigate to the Artifacts section and verify a bucket named "new-bucket" already exists in the bucket list | "new-bucket" is listed |
| 2 | Hover on the Explore section in the left sidebar and click "Toolkits & Indexes" | Toolkits list page loads |
| 3 | Click the "Add" button | "New Toolkit" page opens |
| 4 | Verify the "New Toolkit" page opens with the "Choose the toolkit type" heading | Page title is correct |
| 5 | Type "art" in the search field | Only "Artifact" toolkit shown |
| 6 | Verify only the "Artifact" toolkit is displayed | Filter works correctly |
| 7 | Click on the "Artifact" toolkit card | "New Artifact Toolkit" form opens |
| 8 | Verify the "New Artifact Toolkit" configuration form opens | Form is visible |
| 9 | In the "Toolkit Name *" field enter: "my-duplicate-toolkit" | Name field shows "my-duplicate-toolkit" |
| 10 | In the "Bucket *" field enter: "new-bucket" | Bucket field shows "new-bucket" |
| 11 | Click the "Save" button | Save is accepted |
| 12 | Verify no error notification is displayed | No error appears (no "already exists" message) |
| 13 | Verify the toolkit opens in its detail view | Detail view with the toolkit name and the "Configuration" and "Indexes" tabs is shown; the URL contains the toolkit id |
| 14 | Open the Toolkits & Indexes list | "my-duplicate-toolkit" is in the list |
| 15 | Navigate to the Artifacts section and search for "new-bucket" in the bucket search field | Search is performed |
| 16 | Verify only one "new-bucket" entry exists in the filtered results (no second bucket was created) | Exactly one "new-bucket" entry is present |
| 17 | Delete the "my-duplicate-toolkit" toolkit (clean-up) | The toolkit is removed |

### Part 2: Cancel During Creation Creates Nothing

| # | Action | Expected Result |
|---|--------|-----------------|
| 18 | Hover on the Explore section in the left sidebar and click "Toolkits & Indexes" | Toolkits list page is displayed |
| 19 | Click the "Add" button | "New Toolkit" page opens |
| 20 | Type "art" in the search field and click on the "Artifact" toolkit card | "New Artifact Toolkit" form opens |
| 21 | In the "Toolkit Name *" field enter: "cancelled-toolkit" | Name field shows "cancelled-toolkit" |
| 22 | In the "Bucket *" field enter: "cancelled-bucket" | Bucket field shows "cancelled-bucket" |
| 23 | Verify both "Save" and "Cancel" buttons are visible in the top-right | Both buttons are present |
| 24 | Click the "Cancel" button | A "Warning" dialog asks "Are you sure you want to cancel creation of this toolkit?" with "Cancel" and "Discard" buttons |
| 25 | Click "Discard" | The form closes and the "Choose the toolkit type" page is shown again |
| 26 | Open the Toolkits & Indexes list and verify no toolkit named "cancelled-toolkit" appears | "cancelled-toolkit" is absent |
| 27 | Navigate to the Artifacts section, search for "cancelled" | Bucket list filters |
| 28 | Verify no bucket named "cancelled-bucket" appears in the filtered results | "cancelled-bucket" is absent; no bucket was created |

---

## Expected Final State

Neither path leaves unwanted state: after Part 1 there is exactly one "new-bucket" (and the test toolkit is deleted); after Part 2 there is no "cancelled-toolkit" and no "cancelled-bucket".

---

## Pass/Fail Criteria

**Pass:**
- All steps complete without errors.
- Saving a toolkit with an existing bucket name works without an error and creates no second bucket.
- Cancel shows the warning; Discard closes the form with no toolkit or bucket created.

**Fail:**
- Any step produces an error or unexpected result.
- A second bucket is created, or a toolkit or bucket is created after Discard.

---

## Notes

**Source functional tests:** ELITEA-1867, ELITEA-1868

**Update 2026-12-07 (v1 is the source of truth):** checked on dev.elitea.ai (v1). Saving a toolkit with an existing bucket name does not fail (the earlier text expected "Bucket with name … already exists"), and a saved toolkit does not create its bucket. After Discard the page shows "Choose the toolkit type" (the earlier text expected the Toolkits list). The "Add" button replaces "+ Toolkit".

**Regression rationale:** Both parts belong to the same Artifact Toolkit creation flow; consolidating into one test with two parts avoids duplicated toolkit-creation-form setup, mirroring the consolidation pattern already used for ELITEA-1844's delete-flow negatives.

**Selected checkpoints:**
- Existing bucket name is accepted, no second bucket created (ELITEA-1867, updated to v1)
- Cancel during creation (warning, Discard) creates nothing (ELITEA-1868)
