---
id: ELITEA-5283
title: "Verify masking by value handles short values, numbers, booleans, overlaps and non-HTTP URLs"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed; log level is DEBUG
- Shipped behavior (source of truth): masking is by value. Every `env` and `headers` value of 4 or more characters is masked. A number of up to 5 digits or `true`/`false` stays visible unless its name contains PASS, SECRET, TOKEN, KEY, PIN or AUTH. Short words such as `jira` are masked wherever they appear
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`
- A stateless server that writes the `env` values to stderr, so they reach the servers log

## Test Data

| `env` name | `env` value | Expected in the log |
|------------|-------------|---------------------|
| `PORT` | `3000` | visible |
| `FLAG` | `true` | visible |
| `PASSWORD` | `12345` | masked |
| `PIN` | `4821` | masked |
| `AUTH` | `9876` | masked |
| `API_KEY` | `5555` | masked |
| `TOKEN` | `7777` | masked |
| `SECRET` | `false` | masked |
| `SHORT` | `abc` (3 characters) | visible (below the 4-character minimum; record the result) |
| `PROJECT_NAME` | `jira` | masked wherever it appears, including inside a normal word |
| `SCHEME` | `https` | `https` is masked in ordinary text; URL query values and `user:password@` in the same line are still masked |
| `MULTI` | `LINE-A-FAKE\nLINE-B-FAKE` (two lines) | masked when printed line by line |
| `DB_URL` | `postgres://user:FAKEPASS99@host/db` (non-HTTP scheme) | `user:password@` part masked |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Put all rows from Test Data in the `env` of the stderr-writing server and start `serve` | The server starts and writes the values to stderr |
| 2 | Search the servers log and the client log for each value | Each value is visible or masked as listed in Test Data |
| 3 | Check ordinary log text that contains `jira` and `https` | Those words are masked as `****` wherever they appear |
| 4 | Check the multi-line value | Each line is masked separately |
| 5 | Check the non-HTTP `user:password@` URL | The credentials are masked; the host is readable |

## Expected Final State

Masking follows the documented rules for every value in Test Data and never breaks logging. The placeholder written for a record that cannot be masked is covered by the unit tests (`tests/test_7075_logging.py`) and is not a manual step.

## Pass/Fail Criteria

**Pass:**
- Visible and masked values match the table exactly
- Short words are masked everywhere they appear
- Logging keeps working with every value in Test Data (no exception, no stop)

**Fail:**
- A value that must be masked is visible
- A masking error crashes or stops the client
