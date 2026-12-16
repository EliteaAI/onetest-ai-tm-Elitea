# Questionnaire config check test data (#7360)

Used by ELITEA-5496..5503.

## Source

A synced policy source with a large catalog, e.g. the EPAM policy SharePoint folder (about 400 documents, with categories such as "Data Privacy" and "AI Compliance"). It holds three Statement of Applicability files: `EPAM_StatementOfApplicabilityGlobal.pdf`, `...AIMS.pdf` and `...PIMS.pdf`.

## Exclusion lines and the expected outcome

| Line | Outcome | Case |
|------|---------|------|
| `all Data Privacy documents` | Clear: category Data Privacy with its document count | 5496 |
| A unique title in any case or spacing, e.g. `qa root doc` for `QA_RootDoc.pdf` | Clear | 5496 |
| `Statement of Applicability` | Asked: Global, AIMS, PIMS | 5497 |
| `Antimony Laundring Policy` (typo) | Asked: weak match, Anti Money Laundering policy | 5497 |
| `Acceptable Use of AI Policy` | Asked: AI policy plus close IT-resources policies | 5497, 5501 |
| `Zebra Unicorn Policy 9999` | No match: remove or write again | 5498 |

## Conflict (5499)

- Exclusion: `EPAM_AcceptableUseOfAIPolicy.pdf`
- Guidance: `For AI questions use the Acceptable Use of AI Policy. Answer briefly.`

## Question file

`1q_policy_ai.xlsx`, sheet `Security`: "What are the rules for the acceptable use of AI tools by employees?" With no exclusion, the answer cites the AI policy.
