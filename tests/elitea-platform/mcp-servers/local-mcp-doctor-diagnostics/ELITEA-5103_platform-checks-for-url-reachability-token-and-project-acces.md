---
id: ELITEA-5103
title: "Verify platform checks for URL, reachability, token and project access"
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
- Tokens: valid and expired; projects A (accessible) and B (no access)

## Test Data

| Field | Value |
|-------|-------|
| Variants | valid; UI link as URL; expired token; project B; non-numeric project ID; missing project ID; self-signed cert with `ssl_verify` true and false |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Run doctor on the valid setup | URL, reachable (with ms), token and project access are ✓ |
| 2 | Use a UI link (for example `{{base_url}}/app/`) as the deployment URL | URL is normalized to the base host and checks pass |
| 3 | Use an expired token | Token is ✗ |
| 4 | Use project B | Project access is ✗ |
| 5 | Use a non-numeric and a missing project ID | Each is ✗ |
| 6 | Use a self-signed certificate with `ssl_verify` true, then false | Error with true; ⚠ "SSL off" with false |
| 7 | Check all lines | No raw HTTP body or HTML; messages are consistent with ELITEA-4864, 4865, 4866, 4870, 4871 and 4874 |

## Expected Final State

Each platform problem has its own readable result.

## Pass/Fail Criteria

**Pass:**
- Every variant gives the expected ✓/⚠/✗
- No raw response text
- Messages consistent with pre-flight cases

**Fail:**
- Wrong status for a variant
- Raw HTTP body or HTML is shown
- Message differs from pre-flight
