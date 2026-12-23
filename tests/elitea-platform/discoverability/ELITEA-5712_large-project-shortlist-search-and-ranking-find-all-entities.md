---
id: ELITEA-5712
title: "Verify discovery in a project with more than 60 entities finds items through the shortlist and search, with Keywords and Embeddings ranking"
priority: high
type: functional
module: discoverability
status: draft
execution_type: manual
tags: [feat:chat, feat:indexer, feat:roles-permissions, r-2.1.0]
requirements: [EliteaAI/elitea_issues#6748]
---
# ELITEA-5712: Verify discovery in a project with more than 60 entities finds items through the shortlist and search, with Keywords and Embeddings ranking

**Module:** Discoverability · **Priority:** High · **Type:** Functional

**Objective:** Verify that in a project above the 60-item limit, where the model sees only a shortlist, every entity can still be reached through the shortlist or through search, with both Discovery Ranking modes, and that switching to Embeddings never hides an item while the project is being processed.

**Coverage:**
- Shortlist and search in a project with more than 60 entities
- Keywords ranking (default)
- Embeddings ranking: match by meaning
- Keyword fallback while Embeddings processing is running
- Edited description is picked up

## Preconditions

- Platform admin access (Admin → Features) and the Editor role in `Project-Large`
- Capability Discovery is ON at platform and project level
- `Project-Large` has more than 60 skills, agents, pipelines and toolkits in total (e.g. 70 generic agents created by import), all with Auto-discovery ON
- `Project-Large` also contains the 2 target agents from Test Data
- Discovery Ranking is set to Keywords

## Test Data

| Agent | Description | Keyword prompt | Meaning-only prompt |
|-------|-------|-------|-------|
| `weekly-issue-digest` | "Weekly issue digest for the QA board" | "Give me the weekly issue digest" | "Summarise last week's tickets" |
| `invoice-checker` | "Checks invoices for missing VAT numbers" | "Check this invoice for a VAT number" | — |

## Steps

| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | With Ranking = Keywords, start a new empty chat and send the keyword prompt for `weekly-issue-digest` | The agent is found (from the shortlist or via a "Search capabilities" step) and run |
| 2 | In a new empty chat, send the keyword prompt for `invoice-checker` | The agent is found and run |
| 3 | In a new empty chat, send "Search your capabilities for invoice-checker and run it" | A "Search capabilities" step finds it and it runs |
| 4 | In Admin → Features, set Discovery Ranking to Embeddings and save. Immediately start a new empty chat and send the keyword prompt for `weekly-issue-digest` | The agent is still found (keyword fallback while items are processed). Nothing is hidden |
| 5 | Wait about 1–2 minutes, then in a new empty chat send the meaning-only prompt | `weekly-issue-digest` is found and run, even though the prompt shares no keywords with its description |
| 6 | Change `invoice-checker`'s description to "Validates bills for missing tax IDs" and save. In a new empty chat send "Validate this bill for a tax ID" | The agent is found using its new description |
| 7 | Set Discovery Ranking back to Keywords and save | The setting saves |

## Expected Final State

In a project above the 60 limit every entity can still be reached: through the shortlist, through search, and with both ranking modes. Ranking is back to Keywords.

## Pass/Fail Criteria

**Pass:**
- Target agents are found with Keywords ranking in a project with more than 60 entities
- Search finds entities that are not on the shortlist
- Right after switching to Embeddings, keyword matching still finds the agent
- After processing, Embeddings finds the agent by meaning and picks up an edited description

**Fail:**
- A target agent cannot be found by the shortlist or by search
- Entities disappear from discovery while Embeddings processing is running
- An edited description is not picked up
