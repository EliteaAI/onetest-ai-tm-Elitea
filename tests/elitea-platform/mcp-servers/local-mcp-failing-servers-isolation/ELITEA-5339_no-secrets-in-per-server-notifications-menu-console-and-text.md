---
id: ELITEA-5339
title: "Verify no secrets appear in per-server notifications, menu, console, error files and platform-bound texts"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#9 (#7076) is installed on Windows with Python 3.11 or newer
- The platform text checks (steps 8 and 9) can be run on any DEV build; the protocol-2 behavior is not needed for them
- Fake secrets only: `env` `GITHUB=ghp_FAKE123456789`, URL `https://u:p@127.0.0.1:9/mcp?api_key=QSECRET#frag=FRAGSECRET`, header `Authorization: Bearer FAKE-HDR-98765`
- Servers that fail with these values: `sec-url` (http, the URL above, unreachable), `sec-exit` (stdio, `env` above, prints its `env` to stderr and exits), `sec-auth` (http, header above, server answers 401 and echoes the header)
- A search tool (`Select-String`) for the logs folder
- Related cases: ELITEA-5276, ELITEA-5283 and ELITEA-5286 already check logs, `<server>-error.txt`, `.out` files and the console for masking by value. This case adds the notification, the Servers menu and the platform-bound text

## Test Data

| Secret | Where it must not appear |
|---|---|
| `ghp_FAKE123456789` | anywhere |
| `QSECRET`, `FRAGSECRET` | anywhere (shown as `****`) |
| `u:p@` (URL userinfo) | anywhere (dropped) |
| `FAKE-HDR-98765` | anywhere |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Start the tray with `sec-url`, `sec-exit`, `sec-auth` | Three failures are reported |
| 2 | Read each notification text | No secret from Test Data; the URL shows no `u:p@`, and query and fragment values show `****` |
| 3 | Open the **Servers** submenu and read the rows | No secret from Test Data |
| 4 | Open the three `<server>-error.txt` files | Reason, hint and output are present; secrets are masked |
| 5 | Search the logs folder for each secret | No match |
| 6 | Run `elitea-mcp serve` with the same config and read the console | No match for any secret |
| 7 | Set debug logging on, restart, and search the log again | No match |
| 8 | In chat on the platform, call a tool of a server that broke mid-session using a URL with these values | The error text on the platform contains only the scheme and host of the URL (`http://127.0.0.1`), no path, query, userinfo or fragment |
| 9 | Open the Local MCP page in `{{base_url}}/app/` and read the failure text for `sec-url` (protocol-2 platform) | Only scheme and host of the URL; no secret. Record the actual text |
| 10 | Make a header value of 3 characters or fewer (for example `ab`) | Record the actual result (very short values may not be masked, see ELITEA-5283) |

## Expected Final State

No secret leaves the machine and none is shown in any per-server text.

## Pass/Fail Criteria

**Pass:**
- No secret in notification, menu, console, files, log and platform text
- URL shows scheme and host only on the platform side

**Fail:**
- Any secret value in any place
- A full URL with a path or query on the platform side
