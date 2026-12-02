---
id: ELITEA-5360
title: "Verify About shows the real installed version on pipx, pip and uv installs before and after an update"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7069]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#6 (#7069) is installed on Windows 11 with Python 3.11 or newer; the tray is connected to a DEV platform
- Older installed version and newer published version: install the older release for each method, one after another: `pipx install elitea-mcp==<older version>`, a pip virtual environment with `pip install elitea-mcp==<older version>`, and `uv tool install elitea-mcp==<older version>`. A newer release must be available on the package index (or in a local wheel folder)
- Related cases: ELITEA-5111 (client information lines and install method detection) and ELITEA-5298 (update badge). Neither checks the version in **About**

## Test Data

| Item | Value |
|---|---|
| Wrong value | `0.1.16` (must never be shown) |
| Version sources | **About**, `elitea-mcp --version`, package metadata (`pipx runpip elitea-mcp show elitea-mcp`, `pip show elitea-mcp` or `uv tool list`) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Pipx install of the older version: start the tray and open **About** | **About** shows the installed version |
| 2 | Run `elitea-mcp --version` and the package metadata command | Both show the same version as **About**; it is not `0.1.16` |
| 3 | Click **Update to x and Restart** and wait for the tray | The tray returns on the new version |
| 4 | Open **About** and run `elitea-mcp --version` and the metadata command again | All three show the new version; it is not `0.1.16` |
| 5 | Pip venv install of the older version: repeat steps 1 and 2 | **About**, `elitea-mcp --version` and metadata show the same version, not `0.1.16` |
| 6 | Update the pip install from the tray and repeat step 4 | All three show the new version |
| 7 | Uv tool install of the older version: repeat steps 1 and 2 | **About**, `elitea-mcp --version` and metadata show the same version, not `0.1.16` |
| 8 | Update the uv install from the tray and repeat step 4 | All three show the new version |
| 9 | Optional: repeat on macOS or Linux if a machine is available | Record the results; do not block on them |

## Expected Final State

On every install, **About** shows the same version as `elitea-mcp --version` and the package metadata, before and after an update.

## Pass/Fail Criteria

**Pass:**
- **About** equals `elitea-mcp --version` and the package metadata on all installs
- The version changes after the update
- `0.1.16` is never shown

**Fail:**
- **About** shows `0.1.16` or any version that differs from the metadata
- **About** keeps the old version after an update
