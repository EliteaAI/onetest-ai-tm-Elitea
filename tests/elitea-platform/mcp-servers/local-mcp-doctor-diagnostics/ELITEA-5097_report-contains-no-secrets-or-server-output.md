---
id: ELITEA-5097
title: "Verify report contains no secrets or server output"
priority: critical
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
- Planted secrets: token, `env` values, header values, and a hosted MCP URL `https://mcp.example.com/api/mcp/s/SECRET-KEY-123/mcp?key=QUERY-SECRET`
- One local server writes the token and an `env` value to stderr and then fails

## Test Data

| Field | Value |
|-------|-------|
| Search strings | token, each `env` value, each header value, `SECRET-KEY-123`, `QUERY-SECRET`, account email |
| Variants | `ssl_verify` true, `ssl_verify` false, failing token check |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run `elitea-mcp doctor > report.txt 2>&1` | Report is created |
| 2 | Search `report.txt` for every string in Test Data | None of the strings is found |
| 3 | Check the URL lines | URLs are cut to scheme and host only |
| 4 | Check the token line | It does not show the user or email |
| 5 | Check the line of the failed server | It points to `<server>-error.txt` and has no raw server output |
| 6 | Open `<server>-error.txt` | The token and `env` values are masked |
| 7 | Repeat steps 1-6 for the other variants | No secret appears in any variant |

## Expected Final State

No secret, email or raw server output is present in any doctor report.

## Pass/Fail Criteria

**Pass:**
- No planted secret or email in the report in all variants
- URLs are shortened to scheme and host
- `<server>-error.txt` has masked values

**Fail:**
- Any secret, email or path/query part of a URL appears
- Raw server output appears in the report
- `<server>-error.txt` contains an unmasked secret
