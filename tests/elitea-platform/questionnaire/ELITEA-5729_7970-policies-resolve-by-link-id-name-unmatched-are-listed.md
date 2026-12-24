---
id: ELITEA-5729
title: "Policies are matched by link, then document ID, then exact name, never by similar names, and unmatched entries are listed to pick or ignore"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, feat:mapping, issue:7970]
requirements: [7970]
---
# ELITEA-5729: Policies are matched by link, then document ID, then exact name, never by similar names, and unmatched entries are listed to pick or ignore

**Module:** Questionnaire (Control-area mapping) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7970 · **AC:** AC3

**Objective:** Verify the matching order against the source catalog and that every unmatched or ambiguous entry is listed with its area and can be decided.

**Coverage:**
- Order: link (URL), document ID, exact name (letter case ignored)
- A partial or similar name never matches
- Several documents for one entry give Several matches with candidates
- Entries to decide: Pick, Find a document, Ignore, Check again

## Preconditions

- Logged in to {{base_url}} with the user named in the step
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- For API checks: base `{{base_url}}/app/ui_host/questionnaire/api/<project_id>/`, header `X-Application-Id: <app_id>`, the signed-in browser session
- A project editor
- Synced sources whose documents have known links and names; one document name exists in two sources

## Test Data

| Field | Value |
|-------|-------|
| Entry matched by link | its Link is the link of Backup policy.pdf as the catalog shows it, e.g. https://example.com/policies/backup.pdf; its Policy text is the name of another document |
| Entry matched by document ID | a Document ID that equals the document ID or key of one catalog document, with a Policy text that matches no name |
| Entry matched by name | Incident management procedure.pdf, written in another letter case, no link |
| Entry with a partial name | Acceptable use |
| Entry with a missing link | Retention policy with a link that no document has, e.g. https://example.com/policies/retention.pdf |
| Ambiguous entry | the name of the document that exists in two sources, no link |

Use synthetic test data only.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Upload a mapping file with these entries and create the mapping. | The dialog says how many entries need a decision, split into not found and with several matches. |
| 2 | Read the policy tables of the areas. | The first entry is Matched to the document of its link, not to the document of its text. The ID entry and the name entry are Matched to the right documents. |
| 3 | Read Entries to decide. | The partial name and the missing link are Not found. The ambiguous entry is Several matches and lists both documents. Every row shows its area. Check again leaves the list the same while the catalog is unchanged. |
| 4 | On the ambiguous entry choose Pick on one candidate. | The entry is Matched to that document and leaves the list. |
| 5 | On one Not found entry choose Find a document, select the source, search by name and choose Pick. | The entry is Matched to the picked document and leaves the list. |
| 6 | On the last entry choose Ignore. | The entry is Ignored. The list says Every policy is matched or ignored. |
| 7 | Choose Save new version and reload the page. | v2 keeps the picks and the ignored mark. |

**Note:** The current build matches against the documents of all sources of the app, not only those of one config, and this case follows the build.

## Expected Final State

Every entry is Matched to the document the user expects or deliberately Ignored; nothing is matched by similarity.

## Pass/Fail Criteria

**Pass:**
- Matching follows link, then ID, then exact name
- Unmatched and ambiguous entries are listed with their area and can be decided

**Fail:**
- A partial or similar name is matched
- An unmatched entry is not listed
- A pick or an ignore is lost after the save
