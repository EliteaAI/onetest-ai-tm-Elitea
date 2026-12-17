# Questionnaire contexts test data (#7358)

The context cases (ELITEA-5544..5552) use one small synthetic file. Cases 5544-5546 and 5550 need no file. Build it again with `python make_td30.py` (needs `openpyxl`).

| File | Rows | Used by |
|---|---|---|
| `TD-30_context_levels.xlsx` | 4 questions in 2 sheets | 5547, 5549, 5551 (any small file for 5552) |
| `TD-31_context_each_level.xlsx` | 9 questions in 2 sheets, column C = file context | 5548 (build with `python make_td31.py`) |

TD-30 questions:

| Sheet | No | Question | Context that should answer it |
|---|---|---|---|
| General | G-1 | What is our company name? | run extra context (beats overall) |
| General | G-2 | Who manages the CCTV cameras? | question context (beats group and overall) |
| General | G-3 | Who manages the CCTV cameras at the Szeged office? | overall context only |
| Security | S-1 | Which team manages the CCTV cameras at the Budapest office? | group context "Security" (beats overall) |

Contexts to create (the texts give different answers, so you can tell which level won):

| Level | Name | Text |
|---|---|---|
| Overall (config) | QA-Ctx-Overall | Our company name is ZEPHYR. Facilities manages all CCTV cameras. |
| Group "Security" (config) | QA-Ctx-Group | For the Security sheet: the Physical Security team manages the CCTV cameras. |
| Question G-2 (review) | QA-Ctx-Question | For this question: the Security Operations team manages the CCTV cameras. |
| Run (New run, extra context) | — | For this run: our company name is ORCHID. |

Use a source that does not mention these names or teams, so each answer can come only from a context (Suggested, `context_only`, no reference).

Note: the extraction may give generated numbers (gen-1 … gen-4) instead of G-1 …; find the rows by their text.

## TD-31 (ELITEA-5548)

One made-up fact per level, and four conflicts. The contexts and the run text are in the case.

| Sheet | No | Question | Expected |
|---|---|---|---|
| General | L-Q | parking app code name | KESTREL (question) |
| General | L-R | visitor Wi-Fi name | MANGO-GUEST (run) |
| General | L-O | visitor badge colour | teal (overall) |
| General | L-F | meeting room booking | 3 days (file, column C) |
| General | C-3 | staff gym name | Core Studio (run beats overall) |
| General | C-4 | fire drill weekday | Monday (overall beats file "Thursday") |
| Facilities | L-G | server room floor | 7 (group) |
| Facilities | C-1 | staff canteen name | Blue Heron (question beats group, run, overall) |
| Facilities | C-2 | bike room name | Spoke Garage (group beats run, overall) |

Note: a fact a source document states beats every context. With TD-30 on Jira Cloud CRM, "What is our company name?" is answered EPAM from CRM-4, which says so.
