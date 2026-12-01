---
id: ELITEA-5147
title: "Compare to Public Version — Tools step pairs tools by name, shows no credentials, and excludes skills"
priority: high
type: functional
module: agents
status: draft
execution_type: manual
tags: [r-2.0.9, feature:7178, "feat: agent-studio", feat:import-forking]
requirements: ["EliteaAI/elitea_issues#7178", "EliteaAI/elitea_issues#7177"]
---

# ELITEA-5147: Compare to Public Version — Tools step pairs tools by name, shows no credentials, and excludes skills

**Module:** agents · **Priority:** high · **Type:** functional

**Objective:** Verify that tools are matched by what the user sees (toolkit type + name, sub-agent or pipeline name), even though the IDs never match between a fork and the public agent. Also verify that public toolkits are shown without credentials and that skills are left out.

**Coverage:**
- The same toolkit on both sides is paired, not shown as removed and added
- A toolkit added or removed in the fork appears only on its own side
- Sub-agents and pipelines attached as tools are paired by name
- The "Attached skills are not compared." note, and no skills listed
- No credential data on the public side

## Preconditions
- `PUB-Main` (published) has the toolkits `GitHub` (named `gh-tk`) and `Jira` (named `jira-tk`), the sub-agent `PUB-Sub-B`, and the pipeline `PUB-Pipe` attached.
- **User B** forked it. In the fork: `jira-tk` was removed, a new toolkit `Confluence` (`conf-tk`) was added, and a skill `My-Skill` was attached. Saved.

## Test Data
| Field | Value |
|-------|-------|
| Paired toolkit | GitHub `gh-tk` |
| Only in public | Jira `jira-tk` |
| Only in fork | Confluence `conf-tk` |
| Paired sub-agent / pipeline | `PUB-Sub-B`, `PUB-Pipe` |
| Skill in fork | `My-Skill` |
| Note text | `Attached skills are not compared.` (`data-testid=compare-tools-right-note`) |

## Steps
| # | Action | Expected Result |
|---|--------|-----------------|
| 1 | Open the fork → **Compare to public version** → newest public version → **Compare** | The wizard opens |
| 2 | Go to the **Tools** step | Both columns list tools |
| 3 | Find `gh-tk` | It is shown on the same row on both sides and is not marked as added or removed |
| 4 | Find `jira-tk` | Shown only on the public (right) side |
| 5 | Find `conf-tk` | Shown only on the fork (left) side |
| 6 | Find `PUB-Sub-B` and `PUB-Pipe` | Each is paired across both sides, and the pipeline is labelled as a pipeline |
| 7 | Look for `My-Skill` | It is not listed on either side |
| 8 | Look under the public column | The note "Attached skills are not compared." is shown |
| 9 | Inspect the public toolkit entries (and the network response, optional) | No credential values, tokens or secret fields are shown |
| 10 | Try to click a public sub-agent entry | It does not navigate to a project entity (there is no local ID for the public copy) |

## Expected Final State
The Tools step shows a meaningful, name-based diff with skills excluded and no secrets.

## Teardown
- Remove `conf-tk` and `My-Skill` from the fork if needed

## Pass/Fail Criteria

**Pass:**
- The pairing, the one-side-only rows, the skills note and the absence of credentials are all as expected

**Fail:**
- Identical tools are shown as removed and added, skills are listed, or credential data is exposed
