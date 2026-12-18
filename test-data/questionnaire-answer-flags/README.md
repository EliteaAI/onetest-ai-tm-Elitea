# Questionnaire answer checks and flags (#7364)

Test data for ELITEA-5561..5568.

## TD-34_answer_flags.xlsx

One sheet `Flags`, columns `No` and `Question`, 7 questions. Rebuild with `python make_td34.py`.

| No | Aim |
|---|---|
| F-1 | Broad question over several policies: the reference limit (Max references 1) |
| F-2 | Asks for the page and section of a topic: page and section of the text vs the reference |
| F-3 | Asks for exceptions: likely "however"/"but" wording, reworded or flagged |
| F-4 | Patching: its best document is excluded in the config |
| F-5 | Only the additional Jira source answers it: additional_source |
| F-6 | Nothing covers it: Not found, no flag |
| F-7 | Asks for a long list: long_answer with Answer length short (2 sentences) |

## Sources and config

- Primary: an uploaded-files source with about 10 security and HR policy PDFs with numbered sections and page numbers (for example logging and monitoring, incident handling, background checks, physical security, vulnerability management, patch management). Use your own organisation's documents or public sample policies; do not commit them here.
- Additional: a Jira source with a few issues about deploying Elitea in a Kubernetes playground.
- Config **QA-Flags**: the primary source, then the additional Jira source; exclusion: the patch management document; Max references 1; Answer length short.

Flags are set by code after the model answers, so a flag may or may not appear on a given run. The cases check the rules: when the condition is met the flag is there, and when it is not, there is no flag.
