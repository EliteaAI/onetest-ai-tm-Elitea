---
id: ELITEA-5129
title: "Verify a config that works today keeps working after the upgrade"
priority: critical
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
- A working config created before the upgrade, with quoted numbers, `"headers": null` and unknown extra keys
- Existing cases ELITEA-5102 and ELITEA-5108 and the suite `local-mcp-pre-flight-validation` are available

## Test Data

| Field | Value in the legacy config |
|---|---|
| `timeout` | `"30"` |
| `project_id` | `"12"` |
| `headers` | `null` |
| Unknown extra keys | any |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Install the new build over the old one with the legacy config unchanged | Config file is untouched |
| 2 | Run `elitea-mcp validate` | No errors; only warnings or info |
| 3 | Click **Start** and also run `elitea-mcp serve` | Behavior is the same as before; no new blocking errors |
| 4 | Check the platform MCPs page | Tools are registered |
| 5 | Use tray Update and Restart | Servers restart and tools are registered again |
| 6 | Re-run the pre-flight validation suite (`local-mcp-pre-flight-validation`), ELITEA-5102 and ELITEA-5108 | All results unchanged |

## Expected Final State

Existing working configs behave exactly as before; new findings are warnings or info only.

## Pass/Fail Criteria

**Pass:**
- No new errors for the legacy config
- Tools register on the platform
- Referenced cases pass

**Fail:**
- A previously working config is blocked
- Quoted numbers cause errors
- A server stops registering
