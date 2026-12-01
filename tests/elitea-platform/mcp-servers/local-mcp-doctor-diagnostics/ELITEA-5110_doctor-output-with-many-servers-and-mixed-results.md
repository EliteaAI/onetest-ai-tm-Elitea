---
id: ELITEA-5110
title: "Verify doctor output with many servers and mixed results"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7074]
---

## Preconditions

- ELITEA MCP Client build containing #7074 is installed via pipx; `elitea-mcp doctor` and the tray are available
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id` the token can access
- Access to the console, the tray log and the folder with `elitea-mcp-diagnostics.txt`
- 15 servers with a mix of working, failing, 0-tools and hanging
- A config copy with an empty `servers` object and one with a single server

## Test Data

| Field | Value |
|-------|-------|
| Server count | 15, 1, 0 |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run doctor with 15 mixed servers twice | Each server has exactly one line, in the same order in both runs |
| 2 | Count ✗ and ⚠ lines and compare with the summary | Counts match |
| 3 | Measure the total time | Close to the slowest single check, not the sum |
| 4 | Run with an empty `servers` object | Output is correct, no error for the empty list |
| 5 | Run with a single server | Output is correct |

## Expected Final State

The report scales to many servers and stays accurate.

## Pass/Fail Criteria

**Pass:**
- One line per server in stable order
- Summary matches
- Time close to the slowest check; edge sizes correct

**Fail:**
- Duplicate or missing server lines
- Summary mismatch
- Time equals the sum of all checks
