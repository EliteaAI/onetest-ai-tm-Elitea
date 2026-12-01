---
id: ELITEA-5111
title: "Verify client information lines and install method detection"
priority: medium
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
- Installs available: pipx, pip in a venv, editable install; an older build

## Test Data

| Field | Value |
|-------|-------|
| Install methods | pipx, pip in venv, editable |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run doctor and compare the client line with `elitea-mcp --version` and `pipx list` | Version matches; Python and OS are correct |
| 2 | Run doctor from each install method | Install method is detected correctly |
| 3 | Run an older version | ⚠ "update available" with the latest version |
| 4 | Use self-update from the tray | Self-update still works |

## Expected Final State

Client information is correct and self-update is not broken by the shared detection.

## Pass/Fail Criteria

**Pass:**
- Version, Python, OS and install method are correct
- Update ⚠ shows the latest version
- Tray self-update works

**Fail:**
- Wrong version or install method
- No update warning for an old build
- Self-update fails
