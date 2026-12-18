# Questionnaire translation (#7365)

Test data for ELITEA-5569..5575. Rebuild both files with `python make_td36.py`.

## TD-36_translation_hu.xlsx (Hungarian)

One sheet `Biztonság`, columns `Sorszám` and `Kérdés`, 5 questions.

| No | Topic | Aim |
|---|---|---|
| H-1 | logging and monitoring of security events | covered, answered |
| H-2 | background checks before hiring | covered, answered |
| H-3 | failed logins before account lockout | covered, answered (a number in the answer) |
| H-4 | physical access to offices | covered, answered |
| H-5 | CCTV retention in an office on the Moon | nothing covers it: Not found, the reason is translated |

## TD-37_translation_cs.xlsx (Czech)

One sheet `Bezpečnost`, columns `Číslo` and `Otázka`, 4 questions: C-1 logging, C-2 background checks, C-3 screen lock, C-4 the office on the Moon (Not found).

## Sources and config

- Primary: an uploaded-files source with about 10 English security and HR policy PDFs covering the topics above. Use your own organisation's documents or public sample policies; do not commit them here.
- Config **QA-Translation**: that source, default settings.
- Config **QA-Translation-Glossary** (ELITEA-5574): a copy with the glossary from the case in the guidance.
- Any English questionnaire for the English control run.

The translation is made by a model, so wording differs between runs. The cases check the rules (both texts, names kept, columns, glossary terms), not exact sentences.
