---
id: ELITEA-5288
title: "Verify connect, disconnect, declined and tray notification events reach the log"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed on two clients (A and B) with the same deployment, token, project and a server named `github`
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`
- Access to the tray notifications and the client log; log level is INFO

## Test Data

| Event | How to trigger |
|-------|----------------|
| Connection failure | wrong deployment URL or stopped network |
| Disconnect and reconnect | disable and enable the network for the client |
| Declined registration | client B registers `github` while client A already has it |
| Tray notification | each notification shown by the tray (error, warning, info) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Trigger each event in Test Data | Each event shows its tray notification where applicable |
| 2 | Find each event in the client log | It is logged once with its cause (reason, server name, project number for declined) |
| 3 | Search the entries for the token, `env` and header values | No secret is present |
| 4 | Check the level of the lines | INFO lines show as `INFO`; no import-time WARNING level substitution; no duplicate records |
| 5 | Compare a tray notification with its log line | Both contain the same cause |

## Expected Final State

All connection, declined and notification events are in the log once, with a cause and no secrets.

## Pass/Fail Criteria

**Pass:**
- Every event in Test Data is in the log with its cause
- INFO is a real level and no record is duplicated
- No secret in any entry

**Fail:**
- An event is missing from the log or appears twice
- The cause is missing or a secret is exposed

Related cases (re-validation): local-mcp-pre-flight-validation ELITEA-4873 (declined cause in the tray; add the log check), ELITEA-4877, ELITEA-4868, ELITEA-4875
