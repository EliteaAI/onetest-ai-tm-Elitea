# Questionnaire configs test data (#7359)

Used by ELITEA-5485..5495.

## Setup in the test project

| Object | What |
|--------|------|
| Sources | 3 synced sources: 1 primary (e.g. a policy SharePoint folder) and 2 additional (e.g. Jira project + JQL, Confluence space). The catalog of one source has documents and categories. |
| Contexts | 2 contexts, e.g. "Company profile" (overall) and "Security team" (group `Security`). Optional: 1 confidential context owned by another user. |
| Questions | 1-question files from `test-data/questionnaire-sync/` (e.g. `1q_jira.xlsx`). |
| Users | Viewer and Editor test users in the project (for ELITEA-5495). |

## Exclusion lines (ELITEA-5491)

- A real document title from the catalog (resolves to one document): e.g. `Communication framework`.
- A common word (several matches, asks to choose): e.g. `policy`.
- A made-up title (no match): `Zebra Unicorn Policy 9999`.

## Known bugs

- #7995: duplicate names, no sources and max references above 3 are accepted (ELITEA-5494).
- #7998: Download Excel does nothing inside the ELITEA iframe (not part of these cases).
