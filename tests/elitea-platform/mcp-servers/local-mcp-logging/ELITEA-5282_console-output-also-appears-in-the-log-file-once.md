---
id: ELITEA-5282
title: "Verify every line shown on the console also appears in the log file once"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed
- Shipped behavior (source of truth): `run` writes no log file
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`
- Servers: two healthy, one failing at start
- A way to capture the console output to a file

## Test Data

| Mode | Command | Expected |
|------|---------|----------|
| serve | `elitea-mcp serve` | each console line is in the client log once |
| daemon | `elitea-mcp serve --daemon` | each line in the client log once, no double write |
| run | `elitea-mcp run` | no log file; no extra lines on stdio |
| doctor | `elitea-mcp doctor` | report without log lines |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `serve` and capture the console | Server table, hints, declined notices and errors are printed |
| 2 | Compare each printed line with the client log | Each is in the log exactly once |
| 3 | Run `serve --daemon`, wait for the start, then read the log | Same lines; no record is written twice |
| 4 | Connect an MCP client over `elitea-mcp run`, list tools and call one | The protocol works; stdout carries only MCP messages |
| 5 | Check the logs folder after the `run` session | `run` created no log file |
| 6 | Run `elitea-mcp doctor` | The report contains no log lines |

## Expected Final State

Console and file logs agree in `serve` and daemon mode, and `run` and `doctor` output stay clean.

## Pass/Fail Criteria

**Pass:**
- Every printed line is in the file once
- `run` keeps the MCP protocol working with no extra stdout lines
- `doctor` output is not polluted

**Fail:**
- A printed line is missing from the log, or a record appears twice
- Log lines break the MCP stdio protocol or the doctor report
