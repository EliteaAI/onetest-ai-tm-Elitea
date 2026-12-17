# Questionnaire extraction test data (#7361)

Used by ELITEA-5504..5523. Every file is synthetic, except the Brind files (client data, not committed: ask the QA team for `TD-01s_brind_short_3sheets.xlsx` and `Brind adatfeltöltő v3.1.xlsx`).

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
| `TD-20_isa_style_multi_tab.xlsx` | ISA-style: Welcome/Cover/Definitions/Results tabs, formula column A, title flag B, number C, question H, requirement columns | 9 (1.1.1 … 9.2.2) | 5516 |
| `TD-21_evidence_requests.xlsx` | Evidence request list: index, EVD id, request, evidence, status (dropdown), comments | 8 (EVD0001001 …) | 5517 |
| `TD-22_nis2_style_two_systems.xlsx` | NIS2-style: help tab, 11 columns, section rows, merged intro, id in D, EN + HU tabs | 12 | 5518 |
| `TD-23_answered_qa.docx` / `.md` | Already answered Q&A: numbered headings, answers, a table | 7 (1.1 … 2.3) | 5519 |
| `TD-24_control_mapping_not_questionnaire.xlsx` | Control-area mapping (not a questionnaire) | 0 | 5520 |
| `TD-25_wide_noise_columns.xlsx` | Title rows, header on row 5, hidden column and sheet, weight/score formulas, reviewer notes | 8 (SEC-01 …) | 5521 |
| `TD-26_two_row_header_merged_groups.xlsx` | Two header rows, merged group cells, "Q-01 text" in one cell, pre-filled answers | 6 (Q-01 …) | 5522 |
| `TD-28_evidence_id_col_a.xlsx` | Evidence request list with the id in column A, an exact (E-07) and a near-duplicate (E-06) | 7 (E-01 …) | 5511, 5514 |
| `TD-28b_evidence_screenshot.png` | The same table as a screenshot (row number + id + request) | 7 | 5508 |
| `TD-29_merged_context_cell.xlsx` | One merged context cell per 5 questions, left (column B) and right (column E) of the questions | 30, each with its block context | 5523 |
| `TD-27_large_1200q_3sheets.xlsx` | 1,200 questions in 3 sheets, section rows, noise columns | 1,200 (R1-0001 …) | 5513 |
| `TD-01s_brind_short_3sheets.xlsx` (not committed) | Help sheet + EPAM 76, AACS 85, CCTV 65; numbers in column D, texts in column E | 226 | 5512 |

## Duplicates in TD-19 (5511)

| Row | Relation | Expected |
|-----|----------|----------|
| D-2 | Same text as D-1 | Exact duplicate of D-1 |
| G-1 | D-1 in lower case, no question mark, other sheet | Exact duplicate of D-1 |
| D-3 | D-1 + "in place" (≥ 90% of the words equal) | Near-duplicate of D-1 |
| D-5 | Hungarian translation of D-4 | Never marked |
| D-4, D-6 | Different questions | Not marked |

## Regenerating

`make_td20_26.py`, `make_td27_large.py`, `make_td28.py` and `make_td29.py` rebuild TD-20..TD-29 in this folder and update `EXPECTED.json` (needs `openpyxl` and `python-docx`). The layouts copy real questionnaires (an automotive ISA workbook, an audit evidence list, a NIS2 workbook, an answered vendor Q&A, a control-area mapping); every text is invented.
