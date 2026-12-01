---
id: ELITEA-5133
title: "Verify misspelled keys are flagged at every level with a suggestion"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7073]
---

## Preconditions

- ELITEA MCP Client build containing PR #8 (#7073) is installed via pipx; `elitea-mcp validate`, `serve`, `run`, `bootstrap` and the tray are available
- Working `good-config.json` with several servers (stdio and http), for example `github` and `jira`
- Config file location: `%LOCALAPPDATA%\elitea-mcp-client\config.json` (Windows) or `~/.config/elitea-mcp-client/config.json` (Linux)
- Shipped behavior (source of truth, differs from the issue text): servers with errors are skipped and the others start; `timeout` as text and `ssl_verify` as text are warnings only; `timeout` <= 0, `servers` not an object, non-numeric `project_id` and bad `deployment_url` block Start
- Access to the console, the tray log and `{{base_url}}/app/` (MCPs > New MCP > Local)

## Test Data

| Key written | Expected suggestion |
|---|---|
| `Servers` | servers |
| `projectId` | project_id |
| `deploymentUrl` | deployment_url |
| `comand` (in a server) | command |
| `ENV` (in a server) | env |
| Key from another client (e.g. `disabled`) | Warning without or with a close suggestion |
| `zzzzzz` | Flagged with no suggestion |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Add the first key from the table to the good config and run `elitea-mcp validate` | Warning says the key is ignored and gives "Did you mean ..." |
| 2 | Repeat for every row | Suggestion is case, dash and underscore insensitive; the unrelated key is flagged without a suggestion |
| 3 | Run validate on the unmodified good config | No false positives |

## Expected Final State

Typos are visible and corrected by the hint; valid configs stay clean.

## Pass/Fail Criteria

**Pass:**
- Suggestions appear for close matches
- No suggestion for unrelated keys
- No false positives

**Fail:**
- A misspelled key is silently ignored
- A valid key is flagged
