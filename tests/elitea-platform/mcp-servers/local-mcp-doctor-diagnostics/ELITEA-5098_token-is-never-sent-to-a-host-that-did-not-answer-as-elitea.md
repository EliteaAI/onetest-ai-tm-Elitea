---
id: ELITEA-5098
title: "Verify token is never sent to a host that did not answer as ELITEA"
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
- A local HTTP listener that logs request headers
- A config copy without a token for the missing-token check

## Test Data

| Field | Value |
|-------|-------|
| Variant 1 | local listener returning 404 HTML |
| Variant 2 | host that does not resolve |
| Variant 3 | host returning HTML with 200 |
| Variant 4 | host with an invalid certificate |
| Variant 5 | correct ELITEA URL |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Set `deployment_url` to variant 1 and run `elitea-mcp doctor` | "Platform reachable" is ✗; Token and Project access show "cannot check" |
| 2 | Check the listener log | No request with an `Authorization: Bearer` header was received |
| 3 | Repeat steps 1-2 for variants 2, 3 and 4 | Same result: ✗ for reachability, "cannot check" for Token and Project access, no Bearer header received |
| 4 | Remove the token from config and use the correct URL | A missing token is reported as ✗, not as "cannot check" |
| 5 | Use variant 5 with a valid token | Token and Project access checks run normally and are ✓ |

## Expected Final State

The token is sent only to a host confirmed as ELITEA.

## Pass/Fail Criteria

**Pass:**
- No Bearer header reaches any non-ELITEA host
- Token and Project access show "cannot check" for variants 1-4
- A missing token is ✗ and variant 5 works normally

**Fail:**
- The listener receives the token
- Token or Project access shows ✓ or ✗ for a non-ELITEA host
- Missing token is shown as "cannot check"
