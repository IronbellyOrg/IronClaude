# Group 06: Documentation outside `docs/testing/` (Pass 3)

**Status**: Complete
**Files in group**: 199   **Profiled**: 11   **Sampled / directory-assessed**: 46 files read (in full or in the stated line ranges) across 18 folders
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Medium

All paths are relative to `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable`.

## In plain words

Background: this is the cross-folder duplication check of the documentation folders outside `docs/testing/`. It looked for documents that repeat each other, folders with the same purpose, and counts that no longer match the source tree.
What each answer does: No answer needed. Every item below is a recommendation for the orchestrator to merge into the final audit; nothing was changed.
Risks: overlap percentages marked "(estimated by reading)" are my reading of the files, not a measured diff. Several long files were read only in part (listed under "Remaining / Not Audited").

## Directory-level assessments

Counts used for comparison, from Glob of `src/superclaude/commands/*.md` and `src/superclaude/agents/*.md` on 2026-12-25: 46 command files plus `README.md` (48 files with `__init__.py`), and 58 agent files plus `README.md` (60 files with `__init__.py`).

| Folder | Files | Purpose | Health | Cross-folder duplication | Files read |
|---|---|---|---|---|---|
| `docs/user-guide` | 18 | How to use commands, agents, flags, MCP servers, memory | Maintained up to tag v6.5.0, but behind the tree: command count and agent count are stale (see profiles 3 and 4) | MCP server list repeated in 4 documents; codegraph setup repeated in 3; `how-we-work.md` is a correct one-paragraph pointer to `src/superclaude/core/HOW-WE-WORK.md`, not a copy | `commands.md` 1-70, `agents.md` 1-80, `how-we-work.md`, `modes.md` 1-40, `mcp-servers.md` 1-56, `mcp-installation.md` 1-110, `memory-system.md` 1-45, `session-management.md` 1-60; headings of `flags.md`, `codegraph.md`, `cli-groups.md`, `eval-pipeline.md` |
| `docs/developer-guide` | 28 | Maintainer notes per subsystem | Good per page; two index pages carry the same list; one page records agents that no longer match the tree | `README.md` and `documentation-index.md` repeat each other; `testing-debugging.md` repeats `docs/reference/diagnostic-reference.md` | `README.md`, `documentation-index.md`, `testing-debugging.md` 1-112, `session-memory.md` 1-60, `agent-dispositions.md` 1-42, `branch-protection.md` 189-248, `branch-protection-multi-repo.md` 1-32; headings of `contributing-code.md`, `release-pipeline.md`, `release-procedure.md`, `sweep-engine.md`, `sweep-engine-runbook.md` |
| `docs/reference` | 19 | Troubleshooting pages plus research and format records | Mixed: 4 troubleshooting pages overlap; 7 `complexity-*` pages are dated research records, indexed in `README.md` | `common-issues.md` is mostly a subset of `troubleshooting.md` | `README.md`, `common-issues.md`, `troubleshooting.md`, `diagnostic-reference.md` 1-100, `mcp-server-guide.md` 1-56; headings of all others |
| `docs/designs` | 33 | Dated design notes per issue | Historical records. Status lines are unreliable: 2 more say "nothing built" for things that ship (profiles 5 and 6), on top of the 3 already tracked in Pass 2 | No duplication found between designs and user guides (`designs/orchestrator-mode.md` vs `user-guide/orchestrator-mode.md`: computed 9%) | `sc-closeout.md` 1-8; title and status lines of all 31 `.md` files by Grep |
| `docs/memory` | 49 | Three unrelated things in one folder | Poor structure, see profile 9. Per-file problems already tracked in Pass 1/2 (38 files) | None with `KNOWLEDGE.md` (that file holds debugging write-ups; headings read) | `README.md` 1-100 |
| `docs/generated` | 7 | One generated bundle | Already tracked in Pass 2 (all 7 FLAG, decide as one set). Nothing new | Pass 2 already notes overlap with `CLAUDE.md` | none (auto-KEEP) |
| `docs/swarm` | 16 | Swarm CLI documentation | Good and internally linked; the index page omits 5 files (profile 8) | `lens-contribution-policy.md` is a 26-line pointer to `docs/dev/lens-contribution-policy.md` (computed 1%) | `README.md`, `lens-contribution-policy.md`; headings of `runbook.md`, `operator-runbook.md`, `observability-procedure.md`, `monitoring-patterns.md`, `env-readiness.md`, `rollback-procedure.md` |
| `docs/releases` | 7 | Release notes per version | `v6.3.0.md` already tracked in Pass 2. `CHANGELOG.md` has sections for 5.0.0, 6.0.0, 6.1.0, 6.4.0, 6.4.1, 6.5.0, so each release is described twice by design | Not quantified (bodies not read) | `v6.5.0.md` 1-30; `CHANGELOG.md` version headings |
| `docs/guides` | 4 | Two real guides plus an unused template pair | Template pair already tracked in Pass 2. The two guides are live: `reflect-cli-tools-guide.md` (`README.md:118`, `docs/user-guide/commands.md:1737`), `suites-guide.md` (`src/superclaude/agents/eval-docs-loader.md:43`, `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:112`) | Same purpose as `docs/user-guide`, but 8 source files name the `docs/guides/` path, so leave it | headings only |
| `docs/eval` | 5 | Deep references for the eval CLI | Good; linked from `docs/developer-guide/documentation-index.md:82` | `retry.md` and `runtime.md` share one block of about 40 lines | `retry.md` 50-104, `runtime.md` 95-142 |
| `docs/getting-started` | 3 | Install, quick start, upgrade | Good. `quick-start.md` is a 12-line pointer page, not a copy | Not compared with root `README.md` install steps | `quick-start.md`; headings of the other two |
| `docs/dev` | 3 | Leftovers of the MultiModelSwarm release | Overlaps `docs/developer-guide` in purpose. `migration-skill.md` already tracked in Pass 2 | `sync-discipline.md` restates the `CLAUDE.md` sync rule (profile 7) | `sync-discipline.md`, `lens-contribution-policy.md` 1-70 |
| `docs/mcp` | 2 | MCP policy and design note | Both profiled in Pass 2. Answer to the Pass 2 follow-up: `mcp-integration-policy.md` and `docs/reference/mcp-server-guide.md` share only the server list | See profile 10 | `mcp-integration-policy.md` 1-60 |
| `docs/Templates` | 1 | Empty `__init__.py` | Already tracked in Pass 1 (DELETE) | Identical to 60 other empty files (computed table) | none |
| `docs/agents` | 1 | `pm-agent-guide.md` | Already tracked in Pass 2 (FLAG) | none new | none |
| `docs/architecture` | 1 | `SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` | KEEP: linked from `docs/user-guide/orchestrator-mode.md:148` and `docs/designs/issue-watcher-status-pipelines.md:137`. Not a leftover | not read | none |
| `docs/docs-product` | 1 | `ops/jev-litellm-gateway-operational-guide.md` | KEEP: cited by `docs/reference/complexity-evaluator-evaluation.md:28` and `:98`. The folder name is odd but moving it breaks those line citations | not read | none |
| `docs/onboarding` | 1 | `ironclaude-onboarding.html` | Leftover candidate (profile 11) | not read | none |

## Profiles

### 1. `docs/reference/common-issues.md`

| Field | Finding |
|---|---|
| What it does | A 106-line quick-fix page: version check, permission errors, MCP checks, reinstall, per-platform install lines. |
| Nature | User troubleshooting document. |
| References | `docs/reference/README.md:9`, `docs/reference/mcp-server-guide.md:564`, `docs/user-guide/agents.md:647` and `:718`, `docs/user-guide/modes.md:452` and `:531`. |
| Similar files | `docs/reference/troubleshooting.md` (189 lines). About 60% of this page is restated there (estimated by reading both in full): version check (18 vs 10), the pipx reinstall pair (25-26 vs 36-37), the PyPI warning (48-49 vs 40-41), the permission block (40-45 vs 47-51), the `--no-mcp` note (58-59 vs 79-80), the checklist (100-102 vs 25-27). |
| Superseded? | Partly. `troubleshooting.md` opens with its own "Quick Fixes (90% of problems)" section. |
| Currently used? | Yes, 6 inbound links. |
| Recommendation | CONSOLIDATE into `docs/reference/troubleshooting.md` (canonical: it is the longer page and already has a quick-fix section). Merge the unique parts: the `superclaude update` caveat (lines 33-35) and "Platform-Specific Issues" (lines 69-96). Update the 6 links above. |

### 2. `docs/reference/diagnostic-reference.md` and `docs/developer-guide/testing-debugging.md`

| Field | Finding |
|---|---|
| What it does | Both give shell checks that an install is present and valid: version, `superclaude install --list`, core-file loop, the single `@BASH_INSPECTION_POLICY.md` import check, MCP config check, a quick diagnostic script, permission fix, reinstall. |
| Nature | Verification guides, one filed as reference, one as developer guide. |
| References | `diagnostic-reference.md`: `docs/reference/README.md:11`, `docs/reference/mcp-server-guide.md:565`, `docs/user-guide/agents.md:724`, `docs/user-guide/modes.md:543`. `testing-debugging.md`: `docs/developer-guide/README.md:21` and about 30 anchors in `docs/developer-guide/documentation-index.md`. |
| Similar files | Each other: about 60% of the first 100 lines (estimated by reading lines 1-100 and 1-112). Same core-file loop (`diagnostic-reference.md:63-70` vs `testing-debugging.md:78-84`), same import check (76-94 vs 90-93), same count commands (50-60 vs 58-69). Section headings of the rest also match. |
| Superseded? | Neither is marked as replaced. |
| Currently used? | Both linked. |
| Recommendation | FLAG: merge into one page. I did not read either file past line 112, so I do not name the canonical one. A full side-by-side read of lines 100-330 and 112-365 settles it. |

### 3. `docs/developer-guide/README.md` and `docs/developer-guide/documentation-index.md`

| Field | Finding |
|---|---|
| What it does | Both are the index of the developer guide folder. |
| Nature | Index pages. |
| References | The index is linked from `docs/developer-guide/README.md:27` and `:76`. |
| Similar files | Each other. 21 of the 22 "Technical Notes" entries in `README.md:55-76` appear again with near-identical wording in `documentation-index.md:32-50` and `:116-132`. `README.md:33-51` (quick navigation) repeats `documentation-index.md:7-13` and `:330-349`. About 55% of the README is restated in the index (estimated by reading both in full). |
| Superseded? | No. Both were updated for 6.4.1. |
| Currently used? | Yes. |
| Recommendation | CONSOLIDATE: keep `README.md` as the one list (the folder landing page). Move in the unique parts of the index: the `git-standards-protocols.md` status paragraph (lines 46-50) and the eval pipeline section (lines 66-82). The "Skill Level Pathways" and "Quality Standards" sections (lines 236-326) only repeat links. Every new developer note currently has to be added in two places. |

### 4. `docs/developer-guide/agent-dispositions.md`

| Field | Finding |
|---|---|
| What it does | Records keep, refactor or remove for each agent file, with the callers found by search. |
| Nature | Audit record presented as a current table. |
| References | `docs/developer-guide/README.md:68`, `docs/developer-guide/documentation-index.md:126` and `:170`. |
| Similar files | `docs/user-guide/agents.md` (agent counts and lists). |
| Superseded? | By the tree. Line 3 says 46 agent files remain; the tree has 58. Rows 40 and 42 mark `issue-judge-t1` and `issue-judge-t3` "keep", but neither file exists (Glob `src/superclaude/agents/*.md`; `docs/user-guide/agents.md:46` says both were removed in 6.5.0). No row exists for the 10 `decide-seat-*` agents, `decide-collector`, `decide-grader`, `decide-reader` or `issue-allowed-files` (Grep `^\| (decide-\|issue-allowed-files)`: 0 rows). |
| Currently used? | Linked from both indexes as current. |
| Recommendation | FLAG: re-run its two documented `git grep` searches and rebuild the table, or add a top line saying it is the issue 572 record as of its date. |

### 5. `docs/user-guide/commands.md`, `docs/user-guide/agents.md`, `docs/developer-guide/technical-architecture.md` (counts)

| Field | Finding |
|---|---|
| What it does | State how many commands and agents ship. |
| Nature | User and developer reference. |
| References | `commands.md` is linked from `docs/reference/README.md:3`, `docs/getting-started/quick-start.md:11` and many more. |
| Similar files | `docs/getting-started/upgrading.md:134-135` and `:230` hold the same counts per version. |
| Superseded? | The numbers are honest for the tags they name but behind the tree. `commands.md:11` says 44 commands; its own category tables (lines 40-119) list 45 (they include `/sc:release-pipeline`, line 111); the tree has 46. `/sc:decide` (`src/superclaude/commands/decide.md`, skill `sc-decide-protocol`) appears nowhere in `docs/user-guide/` (Grep `sc:decide`: 0). `agents.md:3` and `:46` say 44 agent files; the tree has 58. `technical-architecture.md:48` says "42 slash commands" (pinned to v6.4.0 at its line 24). |
| Currently used? | Yes. |
| Recommendation | FLAG: add `/sc:decide` to `commands.md`, and either refresh the counts at the next release docs update or replace fixed totals with "run `superclaude install --list`", as `docs/reference/diagnostic-reference.md:55-58` already does. |

### 6. `docs/designs/sc-closeout.md` and `docs/designs/sc-issue-command.md`

| Field | Finding |
|---|---|
| What it does | Design notes for `/sc:closeout` and `/sc:issue`. |
| Nature | Dated design records. |
| References | `sc-issue-command.md:452` links `prd-spec-flag.md` (per Pass 1). No other referrer checked. |
| Similar files | Same defect as `docs/designs/spec-panel-review-loop.md`, already tracked in Pass 2. |
| Superseded? | Yes, by the shipped code. `sc-closeout.md:3` says "Nothing is built: no skill, no command, no script and no test exists", but `src/superclaude/commands/closeout.md` and `src/superclaude/skills/sc-closeout-protocol/SKILL.md` exist. `sc-issue-command.md:3` says "Design only (nothing implemented)", but `src/superclaude/commands/issue.md` and `src/superclaude/skills/sc-issue-protocol/SKILL.md` exist. |
| Currently used? | Read by people only. |
| Recommendation | FLAG (2 files): replace each status line with a "Historical: shipped, see the command file" banner, the form `docs/designs/orchestrator-mode.md` uses. Pass 1 and 2 did not list these two. |

### 7. `docs/dev/sync-discipline.md`

| Field | Finding |
|---|---|
| What it does | Restates the rule "edit `src/superclaude/`, run `make sync-dev`, never stage `.claude/`" for the swarm release. |
| Nature | Contributor rule page. |
| References | Only `docs/dev/migration-skill.md:13`, `:30`, `:69`, `:119` (Grep `sync-discipline` in `src`, `tests`, `scripts`, `docs`, root files: no other document link; `src/superclaude/cli/swarm/config.py:46` uses the words, not the path). |
| Similar files | `CLAUDE.md` section "Component Sync"; the page says at lines 20-23 that it codifies the same rule. I did not read the `CLAUDE.md` section, so no percentage. |
| Superseded? | Its only referrer, `migration-skill.md`, is already tracked in Pass 2 as stale. |
| Currently used? | No index links it. |
| Recommendation | FLAG: decide together with `docs/dev/migration-skill.md`. If that page is retired, this one has no referrer left and `CLAUDE.md` holds the rule. |

### 8. `docs/dev/lens-contribution-policy.md` (with `docs/swarm/lens-contribution-policy.md`)

| Field | Finding |
|---|---|
| What it does | The 520-line review policy for swarm lens entries. The `docs/swarm` file of the same name is a 26-line pointer to it. |
| Nature | Contributor policy plus pointer stub. |
| References | `docs/swarm/lens-contribution-policy.md:3` and `:7`, `docs/swarm/oq-resolutions.md:298`, `docs/swarm/release-notes-v1.md:271` and `:351`, `src/superclaude/cli/swarm/lenses/__init__.py:89`. |
| Similar files | The pointer stub: computed overlap 1%. |
| Superseded? | No. |
| Currently used? | Yes. |
| Recommendation | MOVE to `docs/swarm/lens-contribution-policy.md`, replacing the stub. It is the only live page keeping `docs/dev/` apart from `docs/developer-guide/`, and every referrer is swarm material. Update the 5 references above. Not checked: whether a test asserts the path text printed from `lenses/__init__.py:89`; grep `tests/` for `lens-contribution-policy` before moving. |

### 9. `docs/swarm/README.md`

| Field | Finding |
|---|---|
| What it does | Index of the swarm documentation. |
| Nature | Index page. |
| References | `README.md:228`. |
| Similar files | none |
| Superseded? | No. |
| Currently used? | Yes. |
| Recommendation | FLAG: its "Document map" (lines 178-187) and "Start here" (21-32) omit `operator-runbook.md`, `env-readiness.md`, `observability-procedure.md`, `rollback-procedure.md` and `lens-contribution-policy.md` (Grep of those names in `docs/swarm/README.md`: 0). `post-release-metrics.md` is also missing but is already tracked in Pass 2. Also, `runbook.md` ("Operator Runbook", organised by acceptance criterion) and `operator-runbook.md` ("Operator Workflow Runbook", organised by subcommand) have near-identical titles; they are deliberate companions (`operator-runbook.md:9-12`), so add both to the map with their difference stated. |

### 10. `docs/memory/` (directory-level finding)

| Field | Finding |
|---|---|
| What it does | Holds three unrelated things: (a) the error-learning data file `solutions_learned.jsonl`, which `ReflexionPattern` writes to `docs/memory/` under the current directory by default (`docs/memory/README.md:19`); (b) 2025 PM-agent notes `last_session.md`, `next_actions.md`, `pm_context.md`; (c) 38 `reflect/deviation-patterns-*.md` files that `/sc:reflect` writes per worktree. |
| Nature | Runtime data stored inside the documentation tree. |
| References | `docs/developer-guide/session-memory.md:5`, `docs/user-guide/memory-system.md:31`. |
| Similar files | `<project>/.superclaude/memory/` is the real session store and uses the same three file names (`last_session`, `next_actions`, `pm_context`: `docs/developer-guide/session-memory.md:41-43`). The name clash invites confusion. No content overlap with `KNOWLEDGE.md`. |
| Superseded? | (b) yes, by `.superclaude/memory/` (already tracked in Pass 1/2). |
| Currently used? | (a) and (c) are written by code. |
| Recommendation | FLAG: per-file fates are already tracked in Pass 1/2. The new point: every worktree that runs reflect adds a tracked file under `docs/`, which is why 26 orphaned ones accumulated. Decide whether the reflect notes belong in the gitignored `.superclaude/memory/reflect/` instead. The line of `sc-reflect-protocol/SKILL.md` that sets the path settles how big the change is (I did not read it). |

### 11. MCP server list (four documents)

| Field | Finding |
|---|---|
| What it does | Each lists the available MCP servers with a one-line description. |
| Nature | User, reference and policy documents. |
| References | `docs/user-guide/mcp-servers.md:14-21`, `docs/user-guide/mcp-installation.md:95-106`, `docs/reference/mcp-server-guide.md:9-20`, `docs/mcp/mcp-integration-policy.md:5-43`. |
| Similar files | The lists agree today (codegraph, context7, playwright, morphllm-fast-apply, tavily, auggie, litellm, airis-mcp-gateway), but `mcp-servers.md:14-21` leaves out litellm and the gateway from its "Core Servers" list. The codegraph install facts (pinned 1.6.2, user scope, seven tools) are restated in all four. Outside the lists the documents differ in purpose; overlap about 10 to 15% per pair (estimated by reading the first 56 to 110 lines of each). |
| Superseded? | No. |
| Currently used? | Yes. |
| Recommendation | FLAG, low priority: name `docs/user-guide/mcp-installation.md` as the one place for the server table and the codegraph facts (two of the other three already link to it for codegraph) and shorten the others to a link. A version bump of codegraph currently needs edits in four documents. |

### 12. `docs/onboarding/ironclaude-onboarding.html`

| Field | Finding |
|---|---|
| What it does | An onboarding slide deck (not opened; description from the release record). |
| Nature | Generated HTML. |
| References | Only release test records: `docs/testing/master-51f0c9a1/post-release-report.md:71` and `:143`, `post-release-manifest.json:2510`. Grep `docs/onboarding\|ironclaude-onboarding` in `src`, `tests`, `scripts`, `plugins`, `.github`, `README.md`, `CLAUDE.md`, `CONTRIBUTING.md`: 0. |
| Similar files | `src/superclaude/core/HOW-WE-WORK.md` is its stated source. |
| Superseded? | Stale by its own release record: built from an older HOW-WE-WORK commit `4ce9f14b`, action "Rebuild the deck" (`docs/testing/master-51f0c9a1/post-release-report.md:143`). |
| Currently used? | No live link found. |
| Recommendation | FLAG: rebuild and link it from `docs/getting-started/quick-start.md`, or remove it. Not DELETE: a person may open it directly, and I did not read the file. |

## Duplication Matrix

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| `docs/reference/common-issues.md` | `docs/reference/troubleshooting.md` | about 60% of A (estimated by reading) | A adds platform notes and the `update` caveat; B adds freshness hooks, advanced diagnostics, failed-backup text | CONSOLIDATE into B |
| `docs/reference/diagnostic-reference.md` | `docs/developer-guide/testing-debugging.md` | about 60% of the first 100 lines (estimated by reading) | A has an import-count script and a repair script; B has the codegraph registration check and a test-suite note | FLAG: merge after a full read |
| `docs/developer-guide/README.md` | `docs/developer-guide/documentation-index.md` | about 55% of A (estimated by reading) | B adds learning pathways and an eval section; A adds "Key Framework Concepts" | CONSOLIDATE into A |
| `docs/dev/lens-contribution-policy.md` | `docs/swarm/lens-contribution-policy.md` | 1% (computed) | B is a pointer stub to A | MOVE A over B |
| `docs/eval/retry.md` | `docs/eval/runtime.md` | about 20% (estimated by reading): `retry.md:57-100` vs `runtime.md:99-138` | Same example commands and notes; `runtime.md:120` says "Notes mirror retry.md" | KEEP both; optionally cut the block in `runtime.md` to a link |
| `docs/user-guide/mcp-servers.md` | `docs/user-guide/mcp-installation.md` | about 15% (estimated by reading) | First is "what each server does", second is "how to install" | FLAG: one server table |
| `docs/reference/mcp-server-guide.md` | `docs/mcp/mcp-integration-policy.md` | about 10% (estimated by reading) | Troubleshooting vs policy; only the server list is shared | KEEP both (answers the Pass 2 follow-up) |
| `docs/designs/orchestrator-mode.md` | `docs/user-guide/orchestrator-mode.md` | 9% (computed) | Design record vs user page | KEEP both |
| `docs/user-guide/brainstorm.md` | `src/superclaude/commands/brainstorm.md` | 41% (computed) | User guide of the command vs the command file itself; not read | KEEP; not assessed further |
| `docs/developer-guide/release-pipeline.md` | `src/superclaude/commands/release-pipeline.md` | 11% (computed) | Same name, different things | KEEP both |
| `docs/eval/retry.md` | `src/superclaude/skills/sc-implement-protocol/refs/retry.md` | 5% (computed) | Same name only | KEEP both |
| `docs/designs/spec-panel-stoprule.md` | `src/superclaude/commands/spec-panel-stoprule.md` | 9% (computed) | Design vs command | KEEP both |
| `docs/user-guide/how-we-work.md` | `src/superclaude/core/HOW-WE-WORK.md` | pointer only (estimated by reading the 3-line page) | One paragraph that links to the core file | KEEP |
| `docs/developer-guide/branch-protection.md` (section "Other IronbellyOrg repos", lines 191-325) | `docs/developer-guide/branch-protection-multi-repo.md` | about 15% (estimated by reading 60 and 32 lines) | First is the hand procedure for six named repos; second is the script `scripts/apply_org_rulesets.py` for any repo. Same topic, different method, different variables | KEEP; not flagged, both partly read |
| `docs/developer-guide/session-memory.md` | `docs/user-guide/session-management.md` | about 20% (estimated by reading the first 60 lines of each) | Maintainer view vs user view; they cross-link | KEEP both |
| `docs/Templates/__init__.py` | 60 other empty `__init__.py` files | IDENTICAL (computed) | Empty file | Already tracked in Pass 1 (DELETE) |

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- `docs/reference/common-issues.md`: CONSOLIDATE into `docs/reference/troubleshooting.md`. Evidence: profile 1.
- `docs/developer-guide/documentation-index.md`: CONSOLIDATE into `docs/developer-guide/README.md`. Evidence: profile 3.
- `docs/dev/lens-contribution-policy.md`: MOVE to `docs/swarm/lens-contribution-policy.md`, replacing the pointer stub; 5 references to update. Evidence: profile 8.
- `docs/reference/diagnostic-reference.md` and `docs/developer-guide/testing-debugging.md`: FLAG, merge into one page after a full read. Evidence: profile 2.
- `docs/developer-guide/agent-dispositions.md`: FLAG, table is behind the tree (two removed agents marked keep, 14 agents missing). Evidence: profile 4.
- `docs/user-guide/commands.md`: FLAG, `/sc:decide` missing; the count line (44), its own table (45) and the tree (46) disagree. Evidence: profile 5.
- `docs/user-guide/agents.md` and `docs/developer-guide/technical-architecture.md`: FLAG, agent count 44 vs 58 in the tree; "42 slash commands" vs 46. Evidence: profile 5.
- `docs/designs/sc-closeout.md`: FLAG, status line says nothing is built; command and skill exist. Evidence: profile 6.
- `docs/designs/sc-issue-command.md`: FLAG, same defect. Evidence: profile 6.
- `docs/dev/sync-discipline.md`: FLAG, decide with `docs/dev/migration-skill.md`. Evidence: profile 7.
- `docs/swarm/README.md`: FLAG, document map omits 5 files. Evidence: profile 9.
- `docs/memory/` (folder): FLAG, runtime output of reflect and the error-learning class is tracked under `docs/`. Evidence: profile 10.
- MCP server table in 4 documents: FLAG, make `docs/user-guide/mcp-installation.md` the one place. Evidence: profile 11.
- `docs/onboarding/ironclaude-onboarding.html`: FLAG, no live link, stale per its own release record. Evidence: profile 12.
- DELETE: none new. `docs/Templates/__init__.py` is already tracked in Pass 1.
- Already tracked in Pass 1/2 and not re-flagged: `docs/agents/pm-agent-guide.md`; `docs/designs/prd-spec-flag.md`, `spec-panel-review-loop.md`, `surgical-remediation.md`; `docs/dev/migration-skill.md`; `docs/developer-guide/git-standards-protocols.md`; all 7 files of `docs/generated/`; both `docs/guides/RELEASE-GUIDE-*` files; `docs/mcp/mcp-optional-design.md`; the `docs/memory` data files and reflect notes; `docs/reference/pm-agent-autonomous-reflection.md`; `docs/releases/v6.3.0.md`; `docs/swarm/post-release-metrics.md`.

## Broken References Found

- `KNOWLEDGE.md:325` -> `docs/guides/sprint-cli-tools-release-guide.md` (missing; Glob `docs/**/*` shows `docs/guides/` holds only 4 files). The line is the file list of a 2026-06-18 history entry, and the same entry names `src/superclaude/cli/sprint/`, which I did not check.
- `docs/developer-guide/agent-dispositions.md:40` and `:42` -> agents `issue-judge-t1` and `issue-judge-t3`, listed as "keep"; `src/superclaude/agents/issue-judge-t1.md` and `issue-judge-t3.md` do not exist (Glob `src/superclaude/agents/*.md`).

## Remaining / Not Audited

- Not read at all: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, `docs/docs-product/ops/jev-litellm-gateway-operational-guide.md`, `docs/onboarding/ironclaude-onboarding.html`, the bodies of `docs/releases/*.md` (so duplication with `CHANGELOG.md` is not quantified), `docs/guides/reflect-cli-tools-guide.md` and `suites-guide.md` (headings only), all `docs/reference/complexity-*.md` bodies, `docs/getting-started/installation.md` and `upgrading.md` bodies, and the 31 design bodies (title and status lines only).
- Not compared: root `README.md` install steps against `docs/getting-started/installation.md`; `docs/user-guide/flags.md` and `modes.md` against `src/superclaude/core/` and `src/superclaude/modes/` beyond `modes.md:5` and `:22`, which correctly say mode files are not installed; `docs/user-guide/codegraph.md` against `src/superclaude/core/CODEGRAPH.md`; `docs/swarm/user-guide.md` against `wizard-guide.md` and `command-reference.md`; `docs/developer-guide/contributing-code.md` against `CONTRIBUTING.md` (headings show different subjects: context files vs CI hygiene).
- Five rows of `.claude-audit/pass2/index.tsv` for `docs/memory` (lines 76, 77, 80, 84 and line 6) were cut by the search tool as too long; I treated those files as already profiled without seeing their recommendation.
- `VERSION` contains `3.7` while the documents say 6.5.0. That is Group 01's version question; noted here only because I saw it.

## Summary
- DELETE: 0 | CONSOLIDATE: 2 | MOVE: 1 | FLAG: 11 | KEEP: 185 | Broken references: 2
- KEEP counts every file with no new finding, including files whose own problems are already tracked in Pass 1/2.

## Notes

- Answer to "do the stated counts match 48 command files and 60 agent files": no. Those folder totals include `README.md` and `__init__.py`, so the tree holds 46 commands and 58 agents. The user documents say 44 and 44 (the v6.5.0 figures), and the developer architecture page says 42 commands (the v6.4.0 figure).
- Answer to "which folders overlap in purpose": `docs/dev` vs `docs/developer-guide` (yes; three leftover files, one worth moving), `docs/guides` vs `docs/user-guide` (yes in purpose, but source files name the `docs/guides/` paths, so leave it), `docs/generated` vs the rest (already tracked), `docs/memory` vs `KNOWLEDGE.md` (no content overlap).
- Answer to "which single-file folders are leftovers": `docs/Templates` and `docs/agents` (both already tracked), and `docs/onboarding` (new FLAG). `docs/architecture` and `docs/docs-product` are referenced and stay.
- No repository rule violation was found in the documents read: `docs/dev/sync-discipline.md` and `src/superclaude/agents/README.md` both state the `.claude/` staging rule and the installed-path rule correctly.
