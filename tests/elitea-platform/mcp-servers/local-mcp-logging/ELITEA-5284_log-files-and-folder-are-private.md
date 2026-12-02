---
id: ELITEA-5284
title: "Verify log files and the logs folder are private"
priority: high
type: functional
module: local-mcp
status: draft
execution_type: manual
tags: [r-2.0.9, feat:mcp-local]
requirements: [EliteaAI/elitea_issues#7075]
---

## Preconditions

- ELITEA MCP Client build containing PR #11 (#7075) is installed on Linux or macOS and on Windows
- Shipped behavior (source of truth): the logs folder is `0700`; the log, servers log, `.out` and `config.json` backup files are `0600`
- `config.json` has a valid deployment URL (for example `{{base_url}}`), a valid token and a numeric `project_id`
- A permissive `umask` (for example `umask 000`) in the shell that starts the daemon
- A second OS user (Windows: another local account) for the access check

## Test Data

| Object | Expected Linux or macOS mode |
|--------|------------------------------|
| Default logs folder | `0700` |
| `elitea-mcp-<mode>.log` | `0600` |
| `elitea-mcp-<mode>-servers.log` | `0600` |
| `elitea-mcp-<mode>.out` (daemon) | `0600` |
| `config.json` backup | `0600` |
| Folder passed with `--log-file` | unchanged |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | On Linux or macOS start the tray or `serve --daemon` with `umask 000` and run `ls -ld` and `ls -l` on the logs folder | Folder and files have the modes from Test Data |
| 2 | Save a config change from the tray (for example Enable Debug Logging) and check the backup file | The backup is `0600` |
| 3 | Start `serve --log-file <existing folder with mode 0755>/x.log` | The existing folder keeps `0755` |
| 4 | On Windows find the logs folder path (`elitea-mcp doctor` shows `Logs: <folder>`) | Record the path; the PR defines the modes only for Linux and macOS |
| 5 | On Windows, from the second user try to open the log files | Record whether access is denied; Windows privacy is not defined by the PR, so raise it with the developer if the files are readable |

## Expected Final State

Logs are readable only by the owner and a loose `umask` does not weaken them.

## Pass/Fail Criteria

**Pass:**
- All modes match Test Data
- A folder passed with `--log-file` is not modified
- On Windows the path and the access result are recorded

**Fail:**
- Any file or the default folder is group or world readable
- A daemon creates files with a loose `umask`
