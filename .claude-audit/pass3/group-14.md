# Group 14: Agents and commands (Pass 3)

**Status**: Complete
**Files in group**: 108 (60 under `src/superclaude/agents/`, 48 under `src/superclaude/commands/`), plus the 21 files of `src/superclaude/rules/` compared on request   **Profiled**: 7   **Sampled / directory-assessed**: 25 files read (14 agents, 11 commands); frontmatter of all 58 agent definitions and headings of 9 more files read by grep
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Medium

## In plain words

Background: this group covers the agent definitions and slash-command definitions that `superclaude install` copies into `~/.claude/`. The question was whether any of them duplicate or contradict each other, or point at things that no longer exist.
What each answer does: No answer needed. Every finding below is a recommendation for a developer; nothing was changed.
Risks: one rule file shipped to every user is a byte copy of a different rule, so the rule its name promises does not exist. Two research agents give different names to the same failure codes. Four lines point at a command and a skill that are not in the repository.

## Directory-level assessments

### `src/superclaude/agents/` (60 files: 58 agent definitions, `README.md`, empty `__init__.py`)

- **Purpose**: one Markdown file per subagent, loaded by Claude Code by name after install.
- **Files read in full or in part (14)**: `deep-research.md`, `deep-research-agent.md`, `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md`, `decide-seat-gpt-6-luna.md`, `decide-seat-grok-4-7.md`, `decide-seat-claude-sonnet-5-6.md`, `README.md`, `repo-index.md`, `self-review.md`, `backend-architect.md`, `rf-qa.md` (lines 1-150, 336-351), `rf-qa-qualitative.md` (lines 1-150). Headings only: the five `audit-*.md`, `pm-agent.md`. Frontmatter (`category`, `model`, `tools`, `effort`) of all 58 by one grep.
- **Health**: mostly good. Every agent has at least one referrer outside its own file in `src/superclaude/{commands,skills,core,cli}` (one grep per name, counts recorded below). No agent is an orphan, so there is no DELETE.
- **Families and what they share**:
  - 10 `decide-seat-*` files: 20 lines each, 17 identical. The shared body is deliberate and test-pinned (`tests/review/test_decide_seat_files.py:105-109`).
  - 3 `issue-worker-t*` files: 37 lines each, about 29 identical. One file per model pin is deliberate (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md:38`).
  - 2 `rf-qa*` files: long shared boilerplate, and both point at a skill that is not in the repository (new finding).
  - 2 deep-research files: overlapping purpose with conflicting details (new finding).
  - 5 `audit-*` files: distinct jobs (scan, analyze, compare, consolidate, validate) with the same section skeleton.
  - 11 classic persona files of 58-61 lines (`backend-architect` and its siblings): same skeleton, different content. Only `backend-architect.md` was read.
- **Weakly referenced agents** (referenced, but by nothing that spawns them by type):
  - `python-expert`: only `src/superclaude/commands/task.md:8` (a `personas:` label list) and the release-testing catalogue.
  - `pm-agent` (718 lines): only `src/superclaude/commands/pm.md:7` (`personas:`) and the catalogue. The skill `sc-pm-protocol` never names it (grep `pm-agent` in `src/superclaude`: 3 files).
  - `repo-index`: only `src/superclaude/commands/agent.md:37,59`. Already tracked in Pass 2 (index line 19).
- **Frontmatter inconsistency (note only)**: the five `audit-*` files, `finding-grader.md`, `implement-retry-adviser.md` and both `rf-qa*` files have no `category:` line; the other 49 have one. I found no code that requires it.
- **Cross-directory duplication**: against `plugins/superclaude/agents/` (21 copies: 7 identical, 12 differ by 1-4 lines, `deep-research.md` 48%, `deep-research-agent.md` 87%) and root `agents/sc-*.md` (41-94%). Those belong to groups 03 and 04 and are not re-flagged here.

### `src/superclaude/commands/` (48 files: 46 commands, `README.md`, empty `__init__.py`)

- **Purpose**: one Markdown file per `/sc:<name>` command, installed to `~/.claude/commands/sc/`.
- **Files read (11)**: `README.md`, `research.md`, `agent.md`, `task.md`, `workflow.md`, `validate-tests.md`, `handoff.md`, `pm.md`, `spec-panel.md` (lines 1-60, 254-269, 425-440), `spec-panel-stoprule.md` (lines 1-60), `help.md` (lines 1-70).
- **Health**: good. The group definition named older commands (`index`, `index-repo`, `tasklist`, `cli-portify`, `roadmap`, `validate-roadmap`, and the spec-panel arms `armb`, `diffgate`, `ledger`, `ponytail`). None of them exists in this folder any more, and nothing in `src/superclaude/{commands,agents,core,skills}` still names them (grep for 35 retired `/sc:` names: 0 matches).
- **Command to skill wiring**: 33 commands name a protocol skill, and all 33 skill folders exist. 13 commands are self-contained and name no skill: `agent`, `analyze`, `business-panel`, `cleanup`, `design`, `document`, `explain`, `handoff`, `help`, `research`, `spec-panel`, `test`, `worktrees`. No command names a missing skill.
- **Skills with no command of their own**: `ccsession-tag`, `confidence-check`, `sc-bare-review`, `sc-crash-recovery` (grep in `commands/`, `agents/`, `core/`: only `confidence-check` is named, at `agent.md:35` and `reflect.md:172`). These belong to group 13.
- **Command to CLI wiring**: every `superclaude <group>` a command calls exists in `src/superclaude/cli/main.py`: `eval` (:570), `swarm` (:574), `init-lite` (:582), `reflect` (:586), `sweep` (:598), `engine` (:614), `review` (:619), `observe` (:623), `estimate` (:627). No command calls a removed CLI group.
- **Purpose overlap checked**: `task` (classify and execute a change), `workflow` (write a plan, no code) and `implement` (execute a plan) are distinct and cross-link correctly (`workflow.md:104-113`). `research.md` and the two deep-research agents overlap (see profiles).

### `src/superclaude/rules/` (21 files, compared on request)

- Installed to `~/.claude/rules/<group>/` by `src/superclaude/cli/install_user_setup.py:172-198`.
- One exact duplicate pair inside the folder (see profile 7). No other same-hash pair inside the folder is listed in `exact-duplicates.md`. The eight `*_qa_prompt.md` / `*_worker_prompt.md` files were not read.

## Profiles

### 1. `src/superclaude/agents/deep-research.md` (92 lines)

| Field | Finding |
|---|---|
| What it does | Short research agent: Tavily first, web search as fallback, returns a findings summary and a source table. |
| Nature | Agent definition. |
| References | `src/superclaude/commands/agent.md:36,60`; `src/superclaude/skills/sc-recommend/SKILL.md:272`; `src/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md:23`; `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:17`. |
| Similar files | `deep-research-agent.md`. Both are titled `# Deep Research Agent` (line 26 here, line 32 there). About 30 of these 92 lines are repeated there: the 14 Tavily, WebSearch and Context7 tool lines, the map/crawl routing block (lines 46-54 against 160-169) and the `extract_depth` block (56-60 against 178-182). Overlap about 33% of this file (estimated by reading). |
| Superseded? | Not proven. Neither file says the other replaces it. |
| Currently used? | Yes, by the four referrers above. |
| Recommendation | CONSOLIDATE with `deep-research-agent.md`. The two disagree on the codes an agent must record when it falls back from Tavily: this file (line 71) uses `tavily_missing`, `tavily_rate_limit`, `tavily_auth`; the other (lines 145-147) uses `tavily_unavailable`, `tavily_rate_limited` and has no auth code. `core/RESEARCH_CONFIG.md` defines neither set (grep for those names in `src/superclaude`: only these two files). |

### 2. `src/superclaude/agents/deep-research-agent.md` (272 lines)

| Field | Finding |
|---|---|
| What it does | Long research agent: planning strategies, multi-hop reasoning, Tavily first, Playwright for script-heavy pages, report structure. |
| Nature | Agent definition. |
| References | `src/superclaude/commands/research.md:7,98`; `src/superclaude/modes/MODE_DeepResearch.md:49`; catalogue line 17. |
| Similar files | `deep-research.md` (see profile 1). This file alone has the six Playwright tool lines (20-25). |
| Superseded? | No. |
| Currently used? | Yes: it is the persona of `/sc:research`. |
| Recommendation | CONSOLIDATE: keep this one as canonical, because `/sc:research` names it and it holds the fuller content. Merge in from the short file its four-condition "Tavily unavailable" test (`deep-research.md:62-69`), the "Never silent fallback" rule (73-75) and the four-line report block (85-90). Choose one set of fallback codes. Then repoint the three referrers of `deep-research`. Counted once in the summary. |

### 3. `src/superclaude/agents/rf-qa.md` (553 lines)

| Field | Finding |
|---|---|
| What it does | Structural review agent of the retired "Rigorflow" pipeline: research gate, synthesis gate, report validation, task integrity, fix cycle. |
| Nature | Agent definition. |
| References | `src/superclaude/commands/reflect.md:171`; `src/superclaude/skills/sc-reflect-protocol/SKILL.md:641,1468`; `src/superclaude/commands/spec-panel.md:262` and `spec-panel-stoprule.md:271` (both reuse its Fix Cycle steps); `src/superclaude/cli/eval/suites/agent_grounding_drift.yaml:4`. |
| Similar files | `rf-qa-qualitative.md`. Verified identical by reading: the 31-line tool list (lines 4-34), the Parallel Partitioning section including one very long paragraph (53-84 here, 54-85 there; two words differ) and the Review severity rule (106-111 in both). That is about 85 of 553 lines (15%). Seven further sections carry the same headings in both files (Fix Cycle, Output Format, Completion Protocol, Confidence Gate Protocol and its five steps, Critical Rules); I did not read those, so the true overlap is probably near 40% (estimated). |
| Superseded? | Partly stale. Its pipeline siblings are retired (`src/superclaude/cli/install_retired_data.py:37-42` lists `rf-analyst`, `rf-assembler`, `rf-task-builder`, `rf-task-executor`, `rf-task-researcher`, `rf-team-lead`), but this file is still spawned by `/sc:reflect`. |
| Currently used? | Yes. |
| Recommendation | FLAG. (1) Line 83 tells the reader to follow `~/.claude/skills/task-builder/SKILL.md`, and no `task-builder` skill exists in `src/superclaude/skills/` (Glob: 0 files). Lines 339 and 349 describe "task-builder" checks as well. (2) The shared blocks are maintained by hand in two files. Action: remove or repoint the task-builder references, and decide whether the phases only the retired pipeline used (research gate, synthesis gate) still belong here. What would settle it: which phases `sc-reflect-protocol` actually passes in its spawn prompt. |

### 4. `src/superclaude/agents/rf-qa-qualitative.md` (1156 lines)

| Field | Finding |
|---|---|
| What it does | Content-level review agent for documents, with eight review phases. |
| Nature | Agent definition. |
| References | `src/superclaude/commands/reflect.md:171`; `src/superclaude/skills/sc-reflect-protocol/SKILL.md:642,1468`; `agent_grounding_drift.yaml:5`. |
| Similar files | `rf-qa.md` (see profile 3). |
| Superseded? | No. |
| Currently used? | Yes. |
| Recommendation | FLAG: the same missing `task-builder` reference at line 84, and the same shared blocks. |

### 5. `src/superclaude/commands/agent.md` (75 lines)

| Field | Finding |
|---|---|
| What it does | "Session controller" command: prints a start-up checklist, then orchestrates the helpers `confidence-check`, `deep-research`, `repo-index` and `self-review`. |
| Nature | Command definition, self-contained (no skill). |
| References | `src/superclaude/core/HOW-WE-WORK.md:299`; `src/superclaude/core/WORKER-CONTRACT.md:24`; `docs/user-guide/commands.md:43,165`; `tests/core/test_how_we_work_routing_table.py:41`. Byte-identical plugin copy `plugins/superclaude/commands/agent.md`. |
| Similar files | `pm.md` (also an orchestrator). Different mechanism, no text overlap found. |
| Superseded? | No successor is named. |
| Currently used? | Yes, as an explicit command. |
| Recommendation | FLAG. Line 12 says "this plugin launches `/sc:agent` automatically at session start". Nothing does: grep `sc:agent` over `src/` and `plugins/` finds no hook, and `core/HOW-WE-WORK.md:299` says "Startup announcements do not prove automatic activation". Action: delete or correct line 12 in both copies. It is also the only caller of `repo-index`, which Pass 2 already tracks. |

### 6. `src/superclaude/commands/spec-panel.md` (488 lines) and `spec-panel-stoprule.md` (496 lines)

| Field | Finding |
|---|---|
| What it does | Expert-panel review of a specification. The `stoprule` file is the experimental variant that computes the verdict with a skill script. |
| Nature | Command definitions. |
| References | `spec-panel`: `docs/designs/spec-panel-review-loop.md`, `core/HOW-WE-WORK.md`. `spec-panel-stoprule`: skill `sc-spec-panel-stoprule-protocol`; byte-identical plugin copy. |
| Similar files | Each other. 48 of the 49 section headings of `spec-panel.md` appear in the variant in the same order, and lines 12-56 against 20-58 are word for word the same. The variant adds `## Activation` (12-18) and lacks `## Review-loop prompts (hard gate)` (`spec-panel.md:266-268`). Overlap about 95% (estimated by reading the first 60 lines and all headings; the middle was not compared line by line). |
| Superseded? | Not decided. `spec-panel-stoprule.md:18` says its base is "the 472-line Arm B `spec-panel.md`", which no longer matches the 488-line file. |
| Currently used? | Both yes. |
| Recommendation | FLAG, with the decision left to group 13, which owns the spec-panel family. Whichever way that goes, both files show `/sc:code-to-spec` as a working example (`spec-panel.md:430-431`, `spec-panel-stoprule.md:436-437`), and that command does not exist (Glob `src/superclaude/commands/code-to-spec.md`: no file). |

### 7. `src/superclaude/rules/core/anti_sycophancy.md` (205 lines)

| Field | Finding |
|---|---|
| What it does | Its name promises the anti-sycophancy rule. Its content is the anti-hallucination rule: line 2 reads `title: "Anti-Hallucination Controls and Task Completion Standards"`. |
| Nature | Rule file, installed to `~/.claude/rules/core/`. |
| References | `src/superclaude/rules/core/ib_agent_core.md:46,291,303`; `quality_gates.md:44`; `contextual/context_embedding.md:91`; `DIRECTORY_STRUCTURE.md:144`; `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:470,1125`; `02_mdtm_template_complex_task.md:474`; `tests/unit/test_cli_install.py:152`; `tests/skills/test_review_severity_rule.py:477`. |
| Similar files | `src/superclaude/rules/core/anti_hallucination_task_completion_rules.md`: 100% identical (same sha256 `5dda8215335d` in `exact-duplicates.md:178-180`; I read both files, 205 lines each, the same text). |
| Superseded? | It is a wrong copy, not a successor. |
| Currently used? | It is shipped and linked. The content its name promises is absent: `ib_agent_core.md:291` says this file holds "Truth over agreement, Risk assessment (every query), Multi-perspective analysis", and a grep for `Truth over agreement`, `sycophan` and `Risk assessment` in `src/superclaude/rules` finds those words only in the files that point here. |
| Recommendation | FLAG (not DELETE: two tests and more than eight links name the path). Action: restore the real anti-sycophancy text, or remove the file and fix the links and the two test lists. What would settle it: the git history of this path, which I could not read. Not found in the Pass 2 index. |

**Auto-KEEP, already profiled in Pass 2 or Pass 1:**
- `src/superclaude/commands/validate-tests.md`: auto-KEEP: profiled in Pass 2 (FLAG). New fact for that finding: its default target `tests/sc-task/` holds no files (Glob `tests/sc-task/*`: 0).
- `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md`, `src/superclaude/rules/core/agent_discipline_hook.md`: auto-KEEP: profiled in Pass 2 (FLAG). Nothing new.
- `src/superclaude/agents/repo-index.md`: its stale promise to refresh `PROJECT_INDEX.md` is already tracked (Pass 2 index line 19, Pass 1 line 154).

## Duplication Matrix

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| `rules/core/anti_sycophancy.md` | `rules/core/anti_hallucination_task_completion_rules.md` | 100% (computed, same sha256) | None. The first has the wrong content for its name. | FLAG: restore the real rule or remove the copy and fix links and tests |
| `agents/deep-research.md` | `agents/deep-research-agent.md` | about 33% of the short file (estimated by reading) | Same title. Different fallback code names. Playwright only in the long file. Different callers. | CONSOLIDATE into `deep-research-agent.md` |
| `agents/rf-qa.md` | `agents/rf-qa-qualitative.md` | at least 15% verified, about 40% estimated by reading | Different review phases. Shared tool list, partitioning text, severity rule, and the same missing `task-builder` reference. | FLAG: fix the reference, decide on shared text |
| `commands/spec-panel.md` | `commands/spec-panel-stoprule.md` | about 95% (estimated by reading) | Variant adds Activation, lacks the "Review-loop prompts" gate, and cites a 472-line base that is now 488 lines. | FLAG: group 13 decides whether the experiment is over |
| `agents/issue-worker-t1.md` | `agents/issue-worker-t2.md` | about 78% (estimated: 29 of 37 lines) | Model pin, four job paragraphs. | KEEP: one file per model pin is by design (`tiers.md:38`) |
| `agents/issue-worker-t2.md` | `agents/issue-worker-t3.md` | about 73% (estimated: 27 of 37 lines) | Model pin, `effort: low`, jobs, one extra allowance in the GitHub rule (line 28). | KEEP |
| `agents/decide-seat-*.md` (10 files) | each other | 85% (17 of 20 lines, by reading 3 of them) | `name`, `description`, `model`. | KEEP: shared body is test-pinned |
| `agents/audit-*.md` (5 files) | each other | about 15% (estimated from headings only) | Different pass and method. "Repo Rules (IronClaude)" block only in comparator (:122) and validator (:148). | KEEP |
| `agents/pm-agent.md` (718 lines) | `skills/sc-pm-protocol/SKILL.md` | not measured: 2 of 16 top headings identical (`Triggers`, `Session Lifecycle`) | Agent file holds PDCA, documentation strategy, examples; skill holds orchestration patterns. | FLAG (light): see below |
| `commands/handoff.md` | `skills/sc-coordinator-protocol/templates/handoff.md` | 34% (computed) | Same name only. A command against a blank hand-back form. | KEEP both |
| `agents/*.md` (21) | `plugins/superclaude/agents/*.md` | 48-100% (computed) | See group 03. | Not re-flagged |
| `commands/*.md` (23) | `plugins/superclaude/commands/*.md` | 25-100% (computed) | See group 03. | Not re-flagged |

## Wiring Consistency Matrix

| Provider File | Consumer File | Claimed Link | Verified | Status |
|---|---|---|---|---|
| `agents/issue-worker-t1/t2/t3.md`, `issue-estimator.md`, `issue-judge-t2.md`, `issue-allowed-files.md` | `skills/sc-issue-protocol/refs/tiers.md:13-25` | model pin per agent | Yes, all six pins match the agent frontmatter | OK |
| `agents/decide-seat-<model>.md` | `cli/review/decide/pipeline/resolve.py:47-50` (name built from the model id) | one seat file per model in `panels/golden-resolution.json` | 9 of 10 models have a file | OK for 9 |
| (no file) `decide-seat-claude-opus-5-6` | `panels/golden-resolution.json:180-191` (configuration `deep-opus`, judge slot) | seat file for Claude Opus 5.6 | No file. Deliberate and test-pinned (`tests/review/test_decide_seat_files.py:6-8,97-98`: "The Opus seat is not shipped") | PHANTOM_CONSUMER by design; `skills/sc-decide-protocol/SKILL.md:22` offers `deep-opus` without saying so |
| `agents/decide-seat-glm-5-4.md` | none of the panels | kept "for a call by name" | Test-pinned (`test_decide_seat_files.py:99-102`) | OK (deliberate) |
| `agents/decide-collector.md`, `decide-reader.md`, `decide-grader.md` | `resolve.py:42` | constant agents | Yes | OK |
| `agents/deep-research-agent.md` | `commands/research.md:7` | persona | Yes | OK |
| `agents/pm-agent.md` | `commands/pm.md:7` | persona | File exists; `sc-pm-protocol` never names it | ORPHAN_WIRING_CLAIM (weak) |
| `agents/python-expert.md` | `commands/task.md:8` | persona | File exists; `sc-task-protocol` never names it | ORPHAN_WIRING_CLAIM (weak) |
| 58 agents | `skills/sc-release-testing-protocol/templates/catalogue.md` | registry of all agents | All 58 names found | OK |

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- CONSOLIDATE: `src/superclaude/agents/deep-research.md` into `src/superclaude/agents/deep-research-agent.md`. Evidence: same title, about 33% shared text, conflicting fallback codes (`deep-research.md:71` against `deep-research-agent.md:145-147`). References to update: `commands/agent.md:36,60`, `skills/sc-recommend/SKILL.md:272`, `skills/sc-recommend/refs/plugin-ecosystem-sources.md:23`, the catalogue line 17, and the plugin and root copies.
- FLAG: `src/superclaude/rules/core/anti_sycophancy.md`. Byte copy of the anti-hallucination rule; the anti-sycophancy text is missing from the tree.
- FLAG: `src/superclaude/agents/rf-qa.md`. Line 83 points at a `task-builder` skill that is absent, and it shares hand-copied text with its sibling.
- FLAG: `src/superclaude/agents/rf-qa-qualitative.md`. Line 84, same problem.
- FLAG: `src/superclaude/commands/agent.md`. Line 12 claims an automatic start that nothing performs. Fix the plugin copy too.
- FLAG: `src/superclaude/commands/spec-panel.md` and `src/superclaude/commands/spec-panel-stoprule.md`. About 95% the same; the variant has drifted (missing prompts gate, stale "472-line" base); both show the missing `/sc:code-to-spec`. Counted as one FLAG.
- FLAG (light): `src/superclaude/agents/pm-agent.md`. 718 lines whose only spawner reference is a `personas:` label; the skill that runs `/sc:pm` does not name it. Action: read it side by side with `skills/sc-pm-protocol/SKILL.md` and decide whether the agent file is still the thing that runs. Pass 2 already flagged `docs/agents/pm-agent-guide.md` as a copy of this file.
- FLAG (cross-file, skill side): `src/superclaude/skills/sc-decide-protocol/SKILL.md:22` offers the `deep-opus` configuration, whose judge seat file is deliberately not shipped. Action: say so in the skill, or drop the row. I did not trace what a real `deep-opus` run does when the seat is missing.
- MOVE: none.
- DELETE: none. Every file has an active referrer or is loaded by name.

## Broken References Found

- `src/superclaude/agents/rf-qa.md:83` -> `~/.claude/skills/task-builder/SKILL.md` (no `src/superclaude/skills/task-builder/`)
- `src/superclaude/agents/rf-qa-qualitative.md:84` -> `~/.claude/skills/task-builder/SKILL.md` (same)
- `src/superclaude/commands/spec-panel.md:430-431` -> `/sc:code-to-spec` (no `src/superclaude/commands/code-to-spec.md`)
- `src/superclaude/commands/spec-panel-stoprule.md:436-437` -> `/sc:code-to-spec` (same)

Already tracked, not counted: `src/superclaude/commands/validate-tests.md:22` -> `tests/sc-task/` (empty or absent), part of the Pass 2 finding.

## Remaining / Not Audited

- 44 agent definitions were not read beyond their frontmatter: the 10 classic personas other than `backend-architect`, 7 of the `decide-seat-*` files, `decide-collector/reader/grader`, the three `eval-*`, `auggie-reviewer`, `confidence-calibrator`, `evidence-validator`, `debate-orchestrator`, `merge-executor`, `finding-grader`, `implement-retry-adviser`, `issue-allowed-files`, `issue-estimator`, `issue-judge-t2`, `iterplan-worker`, `reflect-reviewer`, `reuse-auditor`, `troubleshoot-analyst`, `workflow-reviser`, `socratic-mentor`, and the bodies of the `audit-*` and `pm-agent` files.
- 35 commands were not read. Their skill and CLI references were checked by grep only.
- `rf-qa.md` lines 151-335 and 352-553 and `rf-qa-qualitative.md` lines 151-1156 were not read; the 40% overlap figure rests on matching headings.
- `spec-panel.md` and `spec-panel-stoprule.md` were not compared line by line between lines 60 and 254.
- The eight prompt files in `src/superclaude/rules/prompts/` were not compared with each other.
- I did not check `~/.claude/` on this machine for a `task-builder` skill from another source, and I could not read git history.
- The duplicated "Use Codegraph Safely" sentence in the persona agents was seen in `backend-architect.md:37` and `self-review.md:38` only; its spread was not counted.

## Summary

- DELETE: 0 | CONSOLIDATE: 1 | MOVE: 0 | FLAG: 7 | KEEP: 99 | Broken references: 4

(KEEP is the 108 group files minus the 9 group files named in the one CONSOLIDATE pair and the six in-group FLAG entries. The two FLAG entries outside the group's folders, the rule file and the decide skill, are counted in FLAG only.)

## Notes

- Grep patterns and counts behind "no orphan agent": one search per agent name over `src/superclaude`. The lowest counts outside the agent's own file were `performance-engineer` 2 files, `devops-architect` 2, `python-expert` 2, `pm-agent` 2, `repo-index` 2.
- The retired-command search covered 35 names (`index`, `index-repo`, `tasklist`, `cli-portify`, `roadmap`, `validate-roadmap`, `spawn`, `build`, `estimate`, `improve`, `load`, `save`, the four spec-panel arms and others) over `src/superclaude/{commands,agents,core,skills}`: 0 matches. `code-to-spec` was not in that list and was found separately.
- `src/superclaude/commands/task.md` has two `**Will:**` blocks (lines 179 and 187). Wording only.
- Repo rule check (no `src/superclaude/...` path used to reach another primitive): the files I read use installed paths. `commands/README.md` and `agents/README.md` name `src/superclaude/` paths, but they are contributor notes that are not installed (`commands/README.md:3`).
