---
id: ELITEA-5338
title: "Verify platform sync removes failed servers, restores recovered ones, takes over at once and falls back to add-only on a legacy platform"
priority: critical
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7076]
---

## Preconditions

- Needs a DEV build with protocol 2 (a pylon release with EliteaAI/pylon#8, elitea_core#705) for Mode A. Mode B needs a platform without it (or an older build). Until the platform has it, the client uses add-only registration
- ELITEA MCP Client build containing PR EliteaAI/elitea-mcp-client#9 (#7076) on Windows with Python 3.11 or newer; the released client 0.1.36 is available for step 12 (install it in a separate pipx environment)
- A Local MCP and an agent tagged `mcp` in `{{base_url}}/app/`
- Config with healthy `ok-pw` and a server `flip` that can be broken and fixed
- Related cases: folder `local-mcp-pre-flight-validation`: ELITEA-5304 (no wrongly declined servers after a reconnect, against the #7071 ack), ELITEA-5301 (older emit-based client) and ELITEA-4873 (second client declined). They do not check snapshot removal, immediate takeover or the legacy fallback

## Test Data

| Mode | Platform |
|---|---|
| A | protocol 2 |
| B | legacy (add-only) |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Mode A: start the client with `ok-pw` and a working `flip` | Both servers are registered and online on the platform |
| 2 | Break `flip` (wrong command) and click **Restart** | `flip` is removed from the platform; its tools are no longer listed; `ok-pw` stays |
| 3 | Fix `flip` and click **Retry Failed Servers** | `flip` is restored and its tools are listed again |
| 4 | Make `flip` fail while the client runs (kill its process) | The platform shows `flip` offline or removed (record which) until it recovers |
| 5 | Click **Restart** in the tray and open the platform page at once | The client takes back its own servers at once; none is shown as declined |
| 6 | Drop the network for the client for about 10 s (disable the adapter), then enable it | The client reconnects and takes back its servers at once; compare with a legacy platform where it is declined until the old socket times out |
| 7 | Kill the client process without Stop and start it again right away | The new run takes over its servers immediately; no declined row in the **Servers** submenu |
| 8 | Mode B: start the client with `ok-pw` and a broken `flip` | `ok-pw` registers; `flip` is never shown online |
| 9 | Mode B: fix `flip` and retry | `flip` registers (add-only) |
| 10 | Mode B: break `flip` again while running | Record whether the platform still lists `flip`; the client answers a call to it with a named error |
| 11 | Mode B: restart quickly (as in step 5) | Record the result (the old behavior may decline until the old socket times out) |
| 12 | Mode A and B: connect the released client 0.1.36 | It still connects and its servers register and work from chat |

## Expected Final State

On a protocol-2 platform the server list follows the real state; on a legacy platform nothing breaks and a failed server is never shown online.

## Pass/Fail Criteria

**Pass:**
- Failed servers are removed and recovered ones restored in Mode A
- Takeover after a restart or reconnect is immediate
- Mode B never shows a failed server online
- Client 0.1.36 still works

**Fail:**
- A failed server shown online
- Own servers declined after a restart on protocol 2
- The legacy platform breaks the client
- Client 0.1.36 cannot connect
