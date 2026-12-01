# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

One independent fault-finder (opus class, not an advocate) probed the Round 2 consensus with the six-category checklist. Raw output: `debate/round25-fault-finder.md`. All 14 entries have the six required fields; IDs are sequential; Status and Severity values are valid. P = the plan, S = `source.md`, test = `tests/skills/test_model_alias_policy.py`, docs = `docs/reference/model-aliases.md`.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | Tasks 2 to 6 can prove "no other file changed in this task" and per-file `1 1` / `1 0` with plain `git diff --numstat` | UNADDRESSED | LOW | `git diff --numstat` is cumulative across tasks and also lists staged `.dev/tasks` ledger and artifact changes (`sc-implement-protocol/refs/managed-workspace.md:36`; `refs/ledger.md:3`); executor QA snapshots per task (`sc-implement-protocol/SKILL.md:129`); P:42 |
| INV-002 | state_variables | Task 8's line numbers (3, 33, 50, 194) and C-006's line 39 stay valid while Task 8 edits the page | UNADDRESSED | LOW | An inserted sentence (for example the C-005 caveat near docs:17 or :23) moves later lines; the grep matches content, only the instruction goes stale; P:104 |
| INV-003 | state_variables | `make sync-dev` in Tasks 2 to 5 only refreshes ignored copies | UNADDRESSED | LOW | `Makefile:126-130` copies agents to ignored `.claude/agents/` (`.gitignore:127`); the running session sees new types at the next turn (docs:70, :78); the executor protocol starts none of the 12 (0 hits) |
| INV-004 | guard_conditions | Task 1's acceptance criteria would catch an incomplete inventory, and would check the reads A-003 adds | UNADDRESSED | MEDIUM | P:33 checks script-inventory agreement only; P:32 checks only the §7.1 citation; the `workflow-reviser` start in `remediation.md` (required at P:28) and §11.3 (`sc-reflect-protocol/SKILL.md:1219-1233`, `:619`) have no check; `/sc:troubleshoot --models` (`commands/troubleshoot.md:55`, `sc-troubleshoot-protocol/SKILL.md:414`) reaching the 12 is UNVERIFIED |
| INV-005 | guard_conditions | C-005's boundary: "behaviour does not change" holds inside a ccsession tier workspace | UNADDRESSED | MEDIUM | The launcher replaces an alias only when the owner may use its tier (docs:7); a tier-limited owner gets only the haiku replacement and absent tiers stay inherited (docs:17); the Member rule has no tier1b (S:30); the proxy now serves agent requests for any tier (docs:23; S:7). So behaviour also changes inside a tier workspace for owners without tier1b; the boundary is "owner whose role includes tier1b" |
| INV-006 | count_divergence | P:19 and S:23 name every picker-ID pin as "the 3 issue-worker pins" | UNADDRESSED | LOW | Six pins exist: also `issue-judge-t1.md:6`, `-t2.md:6`, `-t3.md:6` (test:29-38; docs:43); the judges are still protected because P:19's change list excludes them |
| INV-007 | collection_boundaries | `plugins/superclaude/agents/` holds the only agent copies | UNADDRESSED | LOW | Repo-root `agents/sc-*.md` (20 agents plus `agents/sc-README.md`) are another copy set with no `model:` line; `tests/commands/test_help_text_fixes.py:93` reads `agents/sc-pm-agent.md`; outside the spec's mirror rule (S:16, :25) |
| INV-008 | collection_boundaries | Equal `_frontmatter_model` values mean "the same model line", and the new test can name a plugin file with no source | UNADDRESSED | LOW | `_frontmatter_value` strips quotes and returns None both for no frontmatter and for no model key (test:122-131); calling it on a missing source raises `FileNotFoundError` before the named message P:91 asks for, so the test must check `is_file()` first |
| INV-009 | interaction_effects | The C-004 fix can update the cleanup-audit "Sonnet" lines without breaking a test | UNADDRESSED | MEDIUM | `test_tier_ids_appear_only_in_allowed_paths` (test:228-243, dirs at :110, allowed paths :46-56, :164-165) fails any `claude-gw-` text under `skills/sc-cleanup-audit-protocol/` or `commands/`; the fix must use words such as "tier 1b"; `tiers.md` is under the allowed `sc-issue-protocol/` prefix (test:54) |
| INV-010 | interaction_effects | The doc-guard part of C-004 (test:330 checks only "Haiku") can be fixed inside Task 3 | UNADDRESSED | MEDIUM | P:52: "the only test line changed is the audit-scanner assertion and its docstring"; Task 7's criteria (P:94-96) do not cover the guard either |
| INV-011 | interaction_effects | Widening the edit scope for C-004 needs only a change to P:21 | UNADDRESSED | MEDIUM | Task 10 stages only the listed paths (P:123) and its staged-set check reads only the two agent folders (P:128); skill and command edits would stay unstaged while every check passes; `make verify-sync` compares `src/` with `.claude/` only |
| INV-012 | interaction_effects | The C-002 README skip and the C-008 non-empty guard are independent | UNADDRESSED | LOW | A guard on the raw `*.md` list passes a folder holding only `README.md`; the precedent checks the list it scans (`tests/agents/test_tavily_tool_parity.py:50-51`) |
| INV-013 | interaction_effects | C-006's line 39 rewrite is covered by Task 8's check once C-001 is fixed, and the pattern forbids only stale text | UNADDRESSED | LOW | docs:39 has neither "932" nor "keep that alias", so P:107 cannot see it; conversely a correct past-tense sentence ("kept the alias until issue #932 closed") matches `until \[?issue #?932` and fails |
| INV-014 | sufficiency_challenge | Once C-001 is fixed, Task 8's check catches every page that still says the 12 agents wait, so C-001 is the only Blocking defect | UNADDRESSED | HIGH | With the corrected pattern these still pass: docs:194 with only ", after issue #932" removed (still "moving the 12 `sonnet` production agents to tier IDs remains for issue #916"); docs:3 with only the "keep that alias until ..." clause removed (still "this page does not claim the move of those 12 to tier IDs is complete"); all four sentences deleted. No positive check that the page says the 12 name `claude-gw-tier1b` or cites PR 983 (P:104 requires both); a bare `claude-gw-tier1b` grep passes already (docs:12, :43). Under A-001, accepted by all three advocates, this is Blocking (Decision). Corrected C-001 pattern itself: catches all four sentences, matches nothing else today |

## Orchestrator verification

Spot checks made by the orchestrator against live files on 2026-12-01 (Read/Glob), before using the table in the gate:
- INV-014: docs:194 reads "... moving the 12 `sonnet` production agents to tier IDs remains for [issue #916](...), after issue #932." docs:3 ends "... keep that alias until [issue #932](...) is done, so this page does not claim the move of those 12 to tier IDs is complete." docs:12 and docs:43 already contain `claude-gw-tier1b`. Plan:107-108 has one positive check (the new test's function name) and no check for `claude-gw-tier1b` near the 12 or for PR 983. Holds.
- INV-005: docs:7 ("replaces an alias variable only when the workspace owner may use its tier") and docs:17 ("A tier absent from that list leaves its variable exactly as inherited") read as quoted. Holds.
- INV-007: Glob finds `agents/sc-README.md` plus 20 `agents/sc-*.md` files at the repo root. Holds.
- INV-009, INV-010, INV-011: test:46-56 and :228-243, plan:52, plan:123 and plan:128 read as quoted earlier in this run. Hold.

## Summary

- **Total findings**: 14
- **ADDRESSED**: 0
- **UNADDRESSED**: 14
  - HIGH: 1 (INV-014)
  - MEDIUM: 5 (INV-004, INV-005, INV-009, INV-010, INV-011)
  - LOW: 8 (INV-001, INV-002, INV-003, INV-006, INV-007, INV-008, INV-012, INV-013)

## Gate result

CONVERGENCE BLOCKED: 1 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-014
These invariant violations must be resolved before convergence can be declared.
Action: Address the flagged items in a subsequent debate round or acknowledge as accepted risk.

Depth is standard, so there is no Round 3, and no person is present in this run to accept the risk. INV-014 stays open and is reported in the return contract's `unaddressed_invariants`.

WARNING: 5 MEDIUM-severity UNADDRESSED invariant(s) detected
Items: INV-004, INV-005, INV-009, INV-010, INV-011
These items do not block convergence but should be reviewed.
