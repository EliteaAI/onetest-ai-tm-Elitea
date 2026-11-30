---
id: ELITEA-5072
title: "Pipeline Run Details - Failed Code Node Is Labeled by Node Name With Error Status"
priority: high
type: negative
module: pipelines
status: draft
execution_type: manual
tags: [automated:UI:regression, feat:pipelines, feat:pipeline_nodes, r-2.0.9]
requirements: [EliteaAI/elitea_issues#3513]
---
# ELITEA-5072: Pipeline Run Details - Failed Code Node Is Labeled by Node Name With Error Status

**Module:** Pipelines · **Priority:** High · **Type:** Negative

**Objective:** Regression check that a code node whose code raises an error appears in Run details under its node name, with Error status and the error message.

## Preconditions

- User is logged in with Editor (or higher) role.
- Pipeline `QA3513CodeNames` is created from `test-data/code-node-run-names/qa-3513-code-names.pipeline.md`, with the `Transform_Data` code replaced by `raise ValueError("boom-3513")`, and saved.

## Test Data

| Field | Value |
|-------|-------|
| Failing node | `Transform_Data` |
| Error text | `boom-3513` |
| Message | `Run 3513 fail` |

## Steps

| # | Action | Expected Result |
|---|--------|----------------|
| 1 | Open the Test Pipeline panel and send `Run 3513 fail` | Run ends with an error |
| 2 | Open the Run details for the run | Step labels start with `Prepare`, `Transform_Data`; no label equals `pyodide_sandbox` or `pyodide` |
| 3 | Check statuses | `Prepare` is Completed; `Transform_Data` is Error |
| 4 | Expand `Transform_Data` | Error details contain `boom-3513` |

## Expected Final State

The failed code step is shown by node name, with Error status and the error text.

## Pass/Fail Criteria

**Pass:** `Transform_Data` is labeled by name, Error status, error contains `boom-3513`.

**Fail:** failed step uses the sandbox tool name, shows Completed, or has no error message.
