---
id: ELITEA-5345
title: "Verify Save from Settings writes only the changed field and keeps servers, schema and custom keys"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7079]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#15 (#7079) is installed on Windows 11; the tray is running
- Config file: `%LOCALAPPDATA%\elitea-mcp-client\config.json`
- `config.json` holds one healthy stdio server, a `$schema` key and an extra custom key `my_note` with the value `keep-me`
- A copy of the original file saved outside the config folder, and a file compare tool
- Related cases: ELITEA-5116 (save path, `.bak`, read-only folder, two saves at once), ELITEA-5119 (broken file), ELITEA-5120 (repeated key). This case covers only the "changed field only" check and the guarded writer in the Settings window

## Test Data

| Item | Value |
|---|---|
| Changed field | Project ID changed to another valid number |
| Broken file | `config.json` with a missing closing brace |
| Repeated key | `config.json` with `"project_id"` written twice |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Settings...**, change only the project ID and click Save | The window closes with no error |
| 2 | Compare `config.json` with the saved copy | Only the project ID differs; servers, `$schema` and `my_note` are the same as before |
| 3 | Open `config.json.bak` | It holds the version from before step 1 |
| 4 | Open **Settings...**, change nothing and click Save | `config.json` content is unchanged; record whether the file modified time changes |
| 5 | Open **Settings...**, change the deployment URL only and Save | Only the URL differs from step 2; the project ID from step 1 is kept |
| 6 | Replace the file with the broken file and click **Settings...** | The window does not open, or a save is refused with a readable error; the file is byte-for-byte unchanged (compare hashes) |
| 7 | Replace the file with the repeated-key file and try to save from Settings | The save is refused with a message about the repeated key; the file is byte-for-byte unchanged (compare hashes) |
| 8 | Restore a valid file, make the config folder read-only and save from Settings | A readable error is shown; `config.json` is unchanged and no `*.tmp` file is left |
| 9 | Restore folder rights and check the folder | No partial or temporary file remains |

## Expected Final State

`config.json` is valid, holds the last intended values and still has servers, `$schema` and `my_note`. Refused saves left the file unchanged.

## Pass/Fail Criteria

**Pass:**
- Only the edited field changes in the file
- `$schema`, servers and custom keys are kept
- `config.json.bak` holds the previous version
- Broken, repeated-key and read-only cases leave the file unchanged with a readable message

**Fail:**
- Any unrelated field, server or key is lost or rewritten
- A broken or repeated-key file is overwritten
- A partial or temporary file is left behind
