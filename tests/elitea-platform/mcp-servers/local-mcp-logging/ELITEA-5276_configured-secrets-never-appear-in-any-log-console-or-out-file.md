---
id: ELITEA-5276
title: "Verify configured secrets never appear in any log file, console or .out file at INFO and DEBUG"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed (Windows primary)
- Shipped behavior (source of truth, differs from the issue text): masking is by value, not by name; the token, every `env` and `headers` value of 4 or more characters, every URL query value and `user:password@` are masked
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`
- Planted fake secrets: `env` `GITHUB=ghp_FAKE123456789`, `DATABASE_URL=postgres://u:p@host/db`, a header value `Bearer FAKE-HDR-98765`, and a URL `https://mcp.example.com/mcp?api_key=QSECRET`
- Local servers: a stateless stdio one, a stateful one (`stateful: true`) that writes the token and an `env` value to stderr, and one that fails at start
- A search tool (`Select-String` or `grep`) for the logs folder, console output and `.out` files

## Test Data

| Mode | Command | Levels |
|------|---------|--------|
| Tray | tray started from the shortcut | INFO, then DEBUG |
| serve | `elitea-mcp serve` | INFO, then DEBUG |
| daemon | `elitea-mcp serve --daemon` | INFO, then DEBUG |
| run | `elitea-mcp run` (stdio; console and IDE MCP log) | INFO, then DEBUG |

| Secret | Forms to search |
|--------|-----------------|
| Token, `env` values, header values, `QSECRET`, `u:p@` | plain, JSON-escaped, URL-encoded, `repr` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the first mode from Test Data at INFO and let all servers start | Servers start and log files are created |
| 2 | Trigger a failed connect (wrong URL), a 401 (wrong token) and an exception with a stack trace (the failing server) | Each failure is reported |
| 3 | Search every file in the logs folder (client log, servers log, `<server>-error.txt`, daemon `.out`) and the console for each secret in all forms | No secret is found; values appear masked as `****` |
| 4 | Look for a `Config: {config}` line | The full config is not logged |
| 5 | Repeat steps 1-4 at DEBUG | Same result: no secret in any file or console |
| 6 | Repeat steps 1-5 for the other modes from Test Data | Same result in every mode |

## Expected Final State

No configured secret is present in any log file, console output or `.out` file, in any mode or level.

## Pass/Fail Criteria

**Pass:**
- Token, `env`, `headers`, `QSECRET` and `u:p@` are masked in all forms
- The config object is never logged
- The result is the same at INFO and DEBUG, in all four modes

**Fail:**
- Any planted secret appears in clear text in a file, the console or an `.out` file
- Errors, stack traces or stderr output expose a secret

Related cases (re-validation): local-mcp-pre-flight-validation ELITEA-4874 (step 5), ELITEA-5118, ELITEA-5137, ELITEA-5097
