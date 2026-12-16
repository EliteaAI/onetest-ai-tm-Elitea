---
id: ELITEA-5501
title: "A run can't start answering while clarifications are open: status 'Waiting for clarification'"
priority: high
type: functional
module: questionnaire
status: ready
execution_type: manual
tags: [feat:questionnaire, issue:7360, issue:7700]
requirements: [7360, 7700]
---
# ELITEA-5501: A run can't start answering while clarifications are open: status "Waiting for clarification"

**Module:** Questionnaire (Config check) · **Priority:** High · **Type:** Functional · **Story:** EliteaAI/elitea_issues#7360 · **Task:** #7700 AC6

**Objective:** Verify that a run with open check items stops before answering, shows the questions, and continues after they are answered.

**Coverage:**
- Run stops after the source sync with status Waiting for clarification
- Notice with the same questions (answer in the run page)
- Continue disabled / check asked again while open
- Answer → Continue → the run goes on with the new config version
- Cancel from the notice
- Viewer sees the notice but cannot answer

## Preconditions

- Logged in to {{base_url}} as a project editor or admin (unless the case says another role)
- Questionnaire app opened from ELITEA → Applications (e.g. `{{base_url}}/app/apps/all/<app_id>?name=<app>`), never by the ui_host address
- A synced policy source with a large catalog (documents and categories), e.g. the EPAM policy SharePoint folder (about 400 documents, 3 Statement of Applicability files: Global, AIMS, PIMS); see `test-data/questionnaire-config-check/README.md`
- A config with one open line (e.g. `Acceptable Use of AI Policy`, which matches several AI documents)
- 1-question file (`1q_policy_ai.xlsx`)

## Test Data

| Field | Value |
|-------|-------|
| Question | What are the rules for the acceptable use of AI tools by employees? |

See `test-data/questionnaire-config-check/README.md`.

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start a run with the config and the question file. | Sources sync, then the run shows **Waiting for clarification** with the message "1 exclusions of the config need an answer." |
| 2 | Open the run. | Notice **Waiting for clarification** shows the check; **Continue** is disabled while the line is open; **Cancel** is offered. |
| 3 | Answer the line in the notice (pick the AI policy), **Save answers**, then **Continue**. | The run goes on (config check → extraction → review) using the new config version. |
| 4 | Repeat with another run and press **Cancel** in the notice. | Run is cancelled; its sources are free for other runs. |

## Expected Final State

No run answers while the check is open.

## Pass/Fail Criteria

**Pass:**
- Run waits with the right status and message
- Continue only after answering
- Cancel works

**Fail:**
- Run answers with open items
- No way to answer from the run
- Continue allowed while open
