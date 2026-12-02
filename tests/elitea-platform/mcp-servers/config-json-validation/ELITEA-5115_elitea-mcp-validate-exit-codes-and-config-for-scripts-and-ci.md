---
id: ELITEA-5115
title: "Verify `elitea-mcp validate` exit codes and `--config` for scripts and CI"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7072]
---

## Preconditions

- ELITEA MCP Client build containing #7072 is installed via pipx; `elitea-mcp validate` and the tray are available
- A working `good-config.json` exists (valid deployment URL, token, numeric `project_id`, one local server such as `github`)
- A shell where the exit code can be read (`$LASTEXITCODE` or `echo $?`)

## Test Data

| Input | Expected exit code | Expected message |
|---|---|---|
| Valid file | 0 | Config file is valid |
| Each broken syntax variant | 1 | Error on stderr with line, column, hint |
| Non-existent path | 1 | Config file not found, with the bootstrap hint |
| Directory path | non-zero | Readable error, no traceback |
| File without read permission | non-zero | Readable error, no traceback |
| Schema error (`servers.github.args` as a string) | 1 | Field path and the doctor hint |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `elitea-mcp validate --config good-config.json` and read the exit code | Exit code 0 and "Config file is valid" |
| 2 | Run validate on a file with each broken syntax variant | Exit code 1; the error is written to stderr |
| 3 | Run validate with a non-existent path | Exit code 1 and "Config file not found" with the bootstrap hint |
| 4 | Run validate with a directory path, then with a file the user cannot read | Non-zero exit code and a readable message; no traceback |
| 5 | From another folder run validate with a relative `--config` path | The relative file is found and validated |
| 6 | Run `elitea-mcp validate` without `--config` | The default client config is validated |
| 7 | Run validate on the schema-error config | Exit code 1; the message has the field path and the doctor hint |
| 8 | Redirect stdout and stderr to separate files and rerun a failing and a passing case | Messages are readable and each is in the correct stream |

## Expected Final State

Validate behaves predictably as a script and CI gate for all inputs.

## Pass/Fail Criteria

**Pass:**
- Exit codes match the table
- No traceback in any case
- Messages are in the correct stream

**Fail:**
- Exit code is 0 for an invalid file
- A traceback appears
- Errors go to the wrong stream
