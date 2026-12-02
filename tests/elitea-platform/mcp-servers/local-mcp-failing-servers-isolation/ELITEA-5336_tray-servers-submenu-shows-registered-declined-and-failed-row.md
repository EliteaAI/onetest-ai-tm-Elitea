---
id: ELITEA-5336
title: "Verify the tray Servers submenu shows registered, declined and failed rows and opens the error file on click"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#9 (#7076) is installed on Windows with Python 3.11 or newer
- Shipped behavior (source of truth, differs from the issue text): clicking a failed or declined row opens `<server>-error.txt`; no dialog is shown
- Config with a healthy `ok-pw`, a failed `bad-exit` (writes `GITHUB=ghp_FAKE123456789` to stderr and exits) and a server `dup-name` that is declined by the platform because a second client already registered the same name
- Fake secrets only: `GITHUB=ghp_FAKE123456789`, URL `https://u:p@host/mcp?api_key=QSECRET`
- Related cases: ELITEA-5296 (step 4 checks healthy rows only) and the folder `local-mcp-pre-flight-validation` (ELITEA-4873, declined cause in the tray). Linux and macOS click behavior is not specified: record the actual result there

## Test Data

| Row | Symbol | Click |
|---|---|---|
| `ok-pw` | ✓ registered | no error file |
| `dup-name` | ⚠ declined | opens `dup-name-error.txt` |
| `bad-exit` | ✗ failed | opens `bad-exit-error.txt` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the client with the 3-server config; open the tray **Servers** submenu | Three rows: ✓ `ok-pw`, ⚠ `dup-name`, ✗ `bad-exit`, each with its short state text |
| 2 | Click the ✗ `bad-exit` row | `bad-exit-error.txt` opens in the default text editor; no dialog appears |
| 3 | Read the file | It holds the reason, a hint and the last output; `ghp_FAKE123456789` is shown as `****` |
| 4 | Click the ⚠ `dup-name` row | `dup-name-error.txt` opens and holds the decline reason and a hint |
| 5 | Click the ✓ `ok-pw` row | No error file opens; record what the click does |
| 6 | Search the submenu text and both files for `QSECRET`, `u:p@` and `ghp_FAKE123456789` | No match |
| 7 | Fix `bad-exit` and click **Retry Failed Servers** | The row changes to ✓ and the click on it no longer opens an error file; record whether the old `bad-exit-error.txt` is removed or kept |
| 8 | Delete `bad-exit-error.txt` by hand while the row is still ✗ and click it | No crash; record the actual result |
| 9 | Stop the client and open the **Servers** submenu | Rows are cleared or shown as not running; record the actual result |
| 10 | Linux or macOS if available: repeat steps 1 to 4 | Record the actual result |

## Expected Final State

Each server has a row with the correct symbol and every failed or declined row leads to a masked error file.

## Pass/Fail Criteria

**Pass:**
- ✓, ⚠ and ✗ rows are correct
- A click on ✗ or ⚠ opens the matching `<server>-error.txt`
- No secret in the menu or the files

**Fail:**
- A dialog opens instead of the file
- A wrong symbol
- A secret in the menu or files
- A crash after a click
