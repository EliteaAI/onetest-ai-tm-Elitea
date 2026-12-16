# Questionnaire sync test data (#7357, ELITEA-5475..5484)

Each questions file has one question, so a run ends after one answer. Build an `.xlsx` with one sheet `Questions`, header `#` | `Question`, and one row:

| File | Question | Source it targets |
|---|---|---|
| `1q_jira.xlsx` | Which badge do QA contractors receive on day one? | Jira issue with "QA contractors receive the <CODE> badge on day one." |
| `1q_confluence.xlsx` | What code locks QA laptops after hours? | Confluence page with "QA laptops lock after hours with the code <CODE>." |
| `1q_sharepoint.xlsx` | What is the QA retention code word for archived records? | PDF with "The QA retention code word for archived records is <CODE>." |

Use a new unique code for each add or edit (two words and a number, e.g. `ORCHID-BADGE-64`), so the answer shows which version was used.
Mark test items with "QA" and "(questionnaire #7357)" in the title, and delete them after the test.
