---
id: ELITEA-5344
title: "Verify Test connection refuses bad input before any request and the window stays responsive"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local, nfr:validation]
requirements: [EliteaAI/elitea_issues#7079]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#15 (#7079) is installed on Windows 11; the tray is running and the Settings window is open
- Valid DEV URL, token and project ID are known
- A way to see outgoing requests (platform request log, or a proxy such as Fiddler set as the client proxy) to confirm that no request is sent
- Fake secrets only
- Related cases: folder `local-mcp-pre-flight-validation` (the case "Settings Test connection results match Start" covers the five result lines for valid values, bad host, bad token, no access and empty project ID). This case covers only the input refusals, the unexpected-error line, responsiveness and double click
- Open question for the developer: token length limit and trimming of leading or trailing spaces. Record the actual result

## Test Data

| Case | Field | Value |
|---|---|---|
| Port too high | URL | `https://host.example:99999` |
| Port zero | URL | `https://host.example:0` |
| Credentials in URL | URL | `https://user:FAKEPASS@host.example` |
| Space in token | Token | `FAKE-TOKEN ABCDEF` |
| Line break in token | Token | `FAKE-TOKEN` + line break + `ABCDEF` (paste) |
| Zero-width in token | Token | `FAKE-TOKEN` + U+200B + `ABCDEF` (paste) |
| Project ID zero | Project ID | `0` |
| Project ID negative | Project ID | `-5` |
| Project ID text | Project ID | `abc` |
| Padded token | Token | leading and trailing spaces around `FAKE-TOKEN-ABCDEF123456` |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Enter each URL case from Test Data (other fields valid) and click **Test connection** | The URL line fails with its own message naming the problem; no request is sent; `FAKEPASS` is not displayed |
| 2 | Enter each token case (other fields valid) and click **Test connection** | The token line fails with a message about hidden or invalid characters; no request is sent |
| 3 | Enter each project ID case and click **Test connection** | The project ID line fails with a message that it must be a positive number; no request is sent |
| 4 | Enter the padded token and click **Test connection** | Record the actual result (trimmed and accepted, or refused) |
| 5 | Enter fully valid values and click **Test connection**; while it runs move the window, click in other fields and switch to the tray | The window stays responsive and the tray menu opens |
| 6 | Enter valid values and double-click **Test connection** quickly | Only one check runs: the five result lines are shown once and the request log shows one set of requests |
| 7 | Block the platform with a firewall rule during a check, or use a proxy that returns a malformed response | One failed line with a readable message; the window does not crash or close |
| 8 | Check the tray log and notifications for the typed values | No token and no URL password in any of them |

## Expected Final State

No request was sent for any refused input. The window is still open and usable after every case.

## Pass/Fail Criteria

**Pass:**
- Every bad input is refused with a specific message before any request
- The window stays responsive and a double click runs one check
- An unexpected error gives one failed line, not a crash
- No secret in the window, log or notifications

**Fail:**
- A request is sent for a refused input
- Two checks run on a double click
- The window freezes or crashes
- A secret is shown
