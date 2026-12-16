# Questionnaire extraction test data (#7361)

Used by ELITEA-5504..5515. Every file is synthetic, except the Brind files (client data, not committed: ask the QA team for `TD-01s_brind_short_3sheets.xlsx` and `Brind adatfeltöltő v3.1.xlsx`).

The expected questions (number + text, language, count) of each file are in `EXPECTED.json`. A file passes when at least 95% of its numbers and texts match.

| File | Kind | Questions | Case |
|------|------|-----------|------|
| `TD-02_word_questionnaire_EN.docx` | Word, numbered list, headings, a question in a table, instructions, "Answer: ____" lines | 7 (1.1 … 3.1) | 5504, 5505 |
| `TD-02-HU_word_questionnaire_HU.docx` | The same in Hungarian | 7, language hu | 5506 |
| `TD-03_pdf_text_questionnaire_EN.pdf` | PDF with a text layer | 7 | 5507 |
| `TD-04_scanned_pdf_questionnaire_EN.pdf` | PDF of 2 image pages (no text) → vision model | 7 | 5508 |
| `TD-04b_scanned_pdf_60_pages_over_limit.pdf` | 60 image pages, above the default limit of 50 | run refused | 5510 |
| `TD-05_screenshot_excel_rows.png` | Screenshot of Excel rows: row number, Req. ID, Requirement, Evaluation | 5 (A.5.1, A.5.15, A.5.18, A.8.15, A.7.4) | 5508, 5509 |
| `TD-05b_screenshot_webform.png` | Screenshot of a web form | 3 (Q1, Q2, Q3) | 5508, 5509 |
| `TD-19_duplicates.xlsx` | Sheet Security: instruction row, header, D-1..D-6; sheet General: G-1 | 7 | 5511, 5514 |
| `TD-01s_brind_short_3sheets.xlsx` (not committed) | Help sheet + EPAM 76, AACS 85, CCTV 65; numbers in column D, texts in column E | 226 | 5512 |

## Duplicates in TD-19 (5511)

| Row | Relation | Expected |
|-----|----------|----------|
| D-2 | Same text as D-1 | Exact duplicate of D-1 |
| G-1 | D-1 in lower case, no question mark, other sheet | Exact duplicate of D-1 |
| D-3 | D-1 + "in place" (≥ 90% of the words equal) | Near-duplicate of D-1 |
| D-5 | Hungarian translation of D-4 | Never marked |
| D-4, D-6 | Different questions | Not marked |
