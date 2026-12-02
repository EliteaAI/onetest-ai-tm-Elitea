---
id: ELITEA-5118
title: "Verify syntax error excerpt never exposes secrets"
priority: high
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
- Config file location: `%LOCALAPPDATA%\elitea-mcp-client\config.json` (Windows) or `~/.config/elitea-mcp-client/config.json` (Linux)
- A text editor that can save with and without a UTF-8 BOM and as UTF-16 or Windows-1252
- Access to the console, the tray log and `%TEMP%\elitea-mcp\`

## Test Data

| Secret location | Key | Expected |
|---|---|---|
| Top level | `auth_token` | Value shown as `****` |
| Server `env` | `GITHUB_TOKEN` | Value shown as `****` |
| Server `headers` | `Authorization` | Value shown as `****` |
| Unknown key with secret-like value | any | Value masked |
| Harmless values | `deployment_url`, `port`, `project_id`, `type` | Stay visible |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Put a syntax error (for example a missing comma) on the line next to the first secret from the table | File is saved with the error |
| 2 | Run `elitea-mcp validate` and check the console output | Secret value is `****`; key names, quotes and caret position remain readable |
| 3 | Click **Validate Config** in the tray; check the notification and the tray log | Secret value is `****` in both |
| 4 | Repeat steps 1-3 for every secret location in the table | No secret value appears anywhere |
| 5 | Put a syntax error next to harmless values | Harmless values stay visible |
| 6 | Run `elitea-mcp doctor` and `elitea-mcp support-bundle` on the same broken config; search output and zip for the secret strings | No secret is found |

## Expected Final State

No secret value leaks through any syntax error output channel.

## Pass/Fail Criteria

**Pass:**
- All secret values are masked in console, notification and log
- Positions and keys remain readable
- doctor and support-bundle contain no secrets

**Fail:**
- Any token, env or header value is visible
- Masking hides harmless values or breaks the caret position
