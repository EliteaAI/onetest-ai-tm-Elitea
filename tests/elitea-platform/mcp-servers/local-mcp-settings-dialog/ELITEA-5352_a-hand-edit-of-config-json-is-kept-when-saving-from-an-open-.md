---
id: ELITEA-5352
title: "Verify a hand edit of config.json is kept when saving from an open Settings window and the change notice does not loop"
priority: medium
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7079]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#15 (#7079) is installed on Windows 11; the tray is running and Connected
- `config.json` has one server named `ok-pw`
- Related cases: ELITEA-5138 (config changes while the tray runs, change notices). This case covers only the Settings window open at the same time
- The config change notice comes from #7080; record its exact text

## Test Data

| Item | Value |
|---|---|
| Hand edit | Add a second server `second-pw` (or change the `ok-pw` timeout) |
| Window change | Project ID changed to another valid number |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open **Settings...** and keep it open | Window open |
| 2 | Edit `config.json` by hand with the hand edit and save the file | The file is valid JSON |
| 3 | Wait 10 seconds and look at the tray | The config change notice appears once; record its text |
| 4 | In the open window, change the project ID and click Save | The save succeeds |
| 5 | Check `config.json` | The hand edit is kept and the new project ID is saved |
| 6 | Wait 30 seconds and watch notifications | The change notice appears at most once more for the save; it does not repeat in a loop |
| 7 | Check the tray log | No repeated reload lines in a loop and no error |
| 8 | Check the Servers menu | It shows the servers from the edited file |

## Expected Final State

`config.json` has the hand edit and the window change. The notice did not loop.

## Pass/Fail Criteria

**Pass:**
- The hand edit survives the save from the window
- The notice does not loop
- The tray state matches the file

**Fail:**
- The hand edit is lost
- The notice repeats in a loop
- The tray shows a state that does not match the file
