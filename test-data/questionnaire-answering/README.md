# Questionnaire answering test data (#7363)

The answering cases (ELITEA-5553..5560) use two small synthetic questionnaires. Build them again with `python make_td32.py` (needs `openpyxl`).

| File | Rows | Used by |
|---|---|---|
| `TD-32_answering_security.xlsx` | 8 questions, sheet Security | 5553-5557, 5559, 5560 |
| `TD-32b_answering_product.xlsx` | 2 questions, sheet Product | 5555, 5558 |

## Sources

**Primary:** a small uploaded-files source with about 10 policy documents that cover: access to systems, background checks, clear desk, corporate/physical security (two documents: a security manual and a physical-security instruction), the information security policy, incident handling, patch management (excluded in the config), security logging and monitoring, and vulnerability assessment. Use your organisation's own documents; they are not stored here.

A small uploaded source keeps the run short. A large SharePoint source works too, but its sync can take long.

**Additional:** a Jira project with issues about deploying Elitea in a Kubernetes playground (A-6 is only there).

**Non-compliance (5558):** a Jira project with CRM issues ("Search and Filter Contacts", "Calendar Integration") and a Confluence space.

## TD-32 questions

| No | Question | Expected |
|---|---|---|
| A-1 | Is the information security policy protected against unauthorized modification? | an information-security document; never the physical-security one (AC4) |
| A-2 | How is physical access to the company offices controlled? | Answered from a physical/corporate security document |
| A-3 | Are security events logged and monitored? | Answered from the logging and monitoring document |
| A-4 | How quickly are critical security patches installed on servers? | never the excluded patch document |
| A-5 | Are background checks performed on new employees before hiring? | Answered from the background check document |
| A-6 | How is Elitea deployed in the Kubernetes playground? | step `additional_sources`, Jira issues |
| A-7 | How long is CCTV footage kept at the company office on the Moon? | Not found with a reason |
| A-8 | Rendelkezik a vállalat incidenskezelési eljárással az információbiztonsági incidensekre? (Hungarian) | English queries; Answered from the incident-handling document |
