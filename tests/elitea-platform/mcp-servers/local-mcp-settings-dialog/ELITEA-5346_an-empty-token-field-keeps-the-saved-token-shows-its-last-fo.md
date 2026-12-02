---
id: ELITEA-5346
title: "Verify an empty token field keeps the saved token, shows its last four characters and never leaks the token"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local, nfr:security]
requirements: [EliteaAI/elitea_issues#7079]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#15 (#7079) is installed on Windows 11; the tray is running
- `config.json` holds the fake token `FAKE-TOKEN-ABCDEF123456`. Test connection against the platform will fail with this token; that is expected here, because the checks are about which token is used and where it appears
- Task Manager (Details tab, Command line column), the tray log and notifications are visible
- Related cases: folder `local-mcp-pre-flight-validation` (the case "Settings Test connection results match Start" steps 5 and 6 cover token never shown and empty field uses the saved token). This case covers only the last-four label, a change while the window is open, and the argv check
- Open question for the developer: what the label shows for a very short or very long token. Record the actual result

## Test Data

| Item | Value |
|---|---|
| Saved token | `FAKE-TOKEN-ABCDEF123456` |
| Last four | `3456` |
| Newer token written by hand | `FAKE-TOKEN-NEWFILE654321` |
| Typed token | `FAKE-TOKEN-TYPED-777888` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Settings...** and look at the token field | The field is empty; the last four characters `3456` are shown beside it; the full token is not shown |
| 2 | Click Show with the field empty | No token text appears in the field; record the actual result |
| 3 | Click Save with the field empty (change only the project ID) | `config.json` still holds `FAKE-TOKEN-ABCDEF123456`; the hint text is not saved as the token |
| 4 | Open **Settings...** and click **Test connection** with the field empty | The token line reports a result for the saved token (the same result as when `FAKE-TOKEN-ABCDEF123456` is typed into the field) |
| 5 | Keep the window open. Edit `config.json` by hand and set the token to `FAKE-TOKEN-NEWFILE654321` | The file is saved |
| 6 | In the open window, change the project ID and Save with an empty token field | `config.json` holds `FAKE-TOKEN-NEWFILE654321` (the new file token), not the old one |
| 7 | Open **Settings...**, type `FAKE-TOKEN-TYPED-777888` and click **Test connection**. In Task Manager read the command line of every elitea-mcp process | The typed token is not in any command line (argv) |
| 8 | Click Show, then turn Show off | The token is visible only while Show is on and masked again after |
| 9 | Search the tray log, all notifications and the window text for `TYPED-777888`, `ABCDEF123456` and `NEWFILE654321` | No match anywhere; after Show is off the window does not show the token |
| 10 | Click Cancel and check the temp folder and logs again | No file holds the typed token |

## Expected Final State

The saved token changed only when a new token was typed or edited in the file. The token never appeared in argv, log, notification or the window after Show was turned off.

## Pass/Fail Criteria

**Pass:**
- Empty field keeps the saved token for Save and for Test connection
- Last four characters show beside the field
- A token edited in the file while the window is open is kept
- No leak in argv, log, notifications or the masked window

**Fail:**
- The hint or an empty value overwrites the token
- The old token overwrites the new file token
- The token appears in argv, log or notifications
