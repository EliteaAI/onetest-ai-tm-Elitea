---
id: ELITEA-5389
title: "SharePoint check_for_changes and list_library_categories work in an agent and in a pipeline"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
tags: [feat:toolkits, feat:indexer, int:sharepoint, feat:pipelines, issue:7684, issue:7352, p1]
requirements: ["EliteaAI/elitea_issues#7684", "EliteaAI/elitea_issues#7352"]
---

# ELITEA-5389: SharePoint check_for_changes and list_library_categories work in an agent and in a pipeline

**Module:** agents · **Priority:** High (P1) · **Type:** Functional

**Objective:** Verify that both new tools can be used outside the Questionnaire app. An agent uses them from chat, and a pipeline branches on the report `status`.

---

## Preconditions

- Site **T**, toolkit **ST**, library **Lib7352** and index `chg7684` from ELITEA-5384. `check_for_changes`, `list_library_categories`, `index_data` and `search_index` are selected in ST.

---

## Test Data

**Agent `SP Keeper 7684`** — toolkit ST. Instructions:

```
Before answering from index "chg7684", run check_for_changes.
- up_to_date: answer with search_index.
- add_only: run index_data with the same settings, then answer.
- needs_clean_reindex: tell the user what changed (counts and file names) and ask before
  running index_data with clean_index=true.
- incomplete: show the warnings and do not say the index is up to date.
```

**Pipeline `SP Change Check 7684`:**
1. Toolkit node: ST → `check_for_changes(index_name="chg7684")`, output to the variable `report`.
2. Router on `report.status`: `up_to_date` → End; `add_only` → toolkit node `index_data` (same settings); `needs_clean_reindex` → toolkit node `index_data` with `clean_index=true`; `incomplete` → LLM node "Summarise these warnings: {report.warnings}".

---

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | In chat with `SP Keeper 7684`, ask "Which categories are in the Lib7352 library? Map Document Area as the category." | The agent calls `list_library_categories` with `["*", "area=category"]` and lists the values with counts. |
| 2 | With no changes in `Chg/`, ask "What does a.pdf say?". | The agent calls `check_for_changes` (`up_to_date`) and then `search_index`, and answers from the file. |
| 3 | Upload a new file to `Chg/` and ask the same question. | The agent reports `add_only`, runs `index_data`, then answers. |
| 4 | Delete a file in `Chg/` and ask again. | The agent says 1 file was removed, names it, and asks before running with Clean index. After you confirm, it runs `index_data` with `clean_index=true`. |
| 5 | Run the pipeline with no changes. | The `check_for_changes` node returns the report, and the run ends on the `up_to_date` branch. |
| 6 | Upload a file and run the pipeline. | The `add_only` branch runs `index_data`. A second run ends on `up_to_date`. |
| 7 | Edit a file and run the pipeline. | The `needs_clean_reindex` branch runs `index_data` with Clean index. |
| 8 | Optional: schedule the pipeline (Schedules) to run every hour, make a change, and wait for the next run. | The scheduled run picks the right branch. |

---

## Expected Final State

The agent and the pipeline keep `chg7684` in line with the folder.

---

## Pass/Fail Criteria

**Pass:**
- The agent calls the tools and follows each status.
- The pipeline reads `status` from the tool output and takes the right branch.

**Fail:**
- A tool is missing from the agent or the pipeline node, or the report can't be read in the router.

---

## Notes

- The report keys and status values are fixed by `schema_version: 1`, so a router can compare them as strings.
- Check what form the toolkit node output takes (a JSON object or a JSON string). If it is a string, the router needs a parse step. Record which.
