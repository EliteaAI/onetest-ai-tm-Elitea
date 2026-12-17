# Questionnaire review test data (#7362)

The review cases (ELITEA-5524..5543) reuse two files of `../questionnaire-extraction/`:

| File | Rows | Used by |
|---|---|---|
| `TD-21_evidence_requests.xlsx` | 8 evidence requests EVD0001001 … EVD0001008, one sheet | 5524-5538, 5540-5543 |
| `TD-27_large_1200q_3sheets.xlsx` | 1,200 questions R1-0001 … R3-0300 in 3 sheets (Organisation, Technology, Operations) | 5539 (AC6) |

Both are synthetic. Build them again with `../questionnaire-extraction/make_td20_26.py` and `make_td27_large.py`.

Lock case 5535 needs two editor accounts. Viewer case 5536 needs a viewer account.
