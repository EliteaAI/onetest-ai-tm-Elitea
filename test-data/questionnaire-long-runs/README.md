# Questionnaire long runs (#7366)

Test data for ELITEA-5576..5584. Rebuild with `python make_td38.py`.

## TD-38_long_run_30q.xlsx

One sheet `Security`, columns `No` and `Question`, 30 English security questions L-1..L-30. L-30 (CCTV in an office on the Moon) is not covered, so it is Not found.

With the defaults (3 questions per call, 4 parallel calls) the run makes about 10 batches. That leaves time to Pause, Resume or Cancel in the middle of answering. A run takes about 4-5 minutes and costs about USD 0.30.

## Large file (ELITEA-5583)

Use a client-like questionnaire of thousands of questions over several sheets, with ids, section headings and requirement text. It is not committed here.

## Source and config

- An uploaded-files source with about 10 English security and HR policy PDFs. Use your own organisation's documents or public sample policies; do not commit them.
- Config **QA-Long**: that source, default settings.
