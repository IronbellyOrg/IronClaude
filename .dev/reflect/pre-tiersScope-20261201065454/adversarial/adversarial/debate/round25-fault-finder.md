# Round 2.5 fault-finder output

Citation key: **P** = plan `.dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/TASK-WF-tiersScope-20261201-064958.md`; **S** = `source.md` in the same folder; **test** = `tests/skills/test_model_alias_policy.py`; **docs** = `docs/reference/model-aliases.md`. Paths are relative to the repo root `/home/coder/workspaces/worktrees/IronClaude/issue-916`. Live checks made on 2026-12-01 with Read, Grep, Glob and one read-only `git ls-files` / `git check-ignore` call. No test, build or write command was run. Runtime pass/fail of any pytest command is UNVERIFIED.

## Category 1: state_variables

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: Tasks 2 to 6 can prove "no other file changed in this task" (P:42) and the per-file `1 1` / `1 0` counts with plain `git diff --numstat`.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: `git diff --numstat` compares the working tree with the index and is cumulative across tasks, so it has no per-task baseline. The package is untracked now (git status at session start), but the executor stages `.dev/tasks` as a rule (`src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:36`; `refs/ledger.md:3`). After that, each later `progress.md` append and `./artifacts/*.log` file shows up in the same `git diff --numstat` output. Read literally, the check fails, so whoever runs it has to interpret it. The executor's own QA already takes a per-task snapshot through a temporary index (`src/superclaude/skills/sc-implement-protocol/SKILL.md:129`), so the risk is a wrong QA call, not a wrong change. Fix: scope the command, for example `git diff --numstat -- <the task's files>`, plus "and no other path under `src/`, `plugins/`, `tests/` or `docs/`".

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: The line numbers in Task 8 (P:104: lines 3, 33, 50, 194) and in C-006 (docs:39) still point at the same sentences while Task 8 is being carried out.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The four sentences are at docs:3, :33, :50 and :194 today, and the C-006 sentence is at docs:39 (Read). If the C-005 fix is applied in the same Task 8 edit and adds a sentence on a new line (for example near docs:17 or :23), every later number moves. The acceptance grep matches content, so it is not affected; only the instruction's line numbers go stale. Fix: name the sentences by a quoted fragment as well as a line number.

ID: INV-003
CATEGORY: state_variables
ASSUMPTION: `make sync-dev` in Tasks 2 to 5 only refreshes ignored copies and has no effect on the running work.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: `Makefile:126-130` copies every source agent into `.claude/agents/`, which is ignored (`.gitignore:127`, `git check-ignore`). The running session lists agent types again at its next turn (docs:70, :78). So from Task 2 on, any of the 12 that this session starts runs on `claude-gw-tier1b`. The executor protocol starts none of the 12 (Grep of `src/superclaude/skills/sc-implement-protocol` for the 12 names: 0 hits), and this session is inside a tier workspace, so the risk is low. The installed copies under `~/.claude/agents/` still say `sonnet` until `superclaude install` runs. The project copy hides the installed one (`src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:63`), so a proof run from a different folder reads the old line. That proof is outside the plan (S:30).

Also checked, no finding: the task order is sound. Task 2 runs the policy test before Task 3 changes the audit-scanner assertion (test:325 still expects `sonnet`, and the file still says it). The parity test of Task 7 can pass only after Tasks 5 and 6, and P:89 declares that order. `make sync-dev` writes nothing that git tracks (`Makefile:109-163`). The `./artifacts/` paths are relative to the package, as the protocol defines (`src/superclaude/skills/sc-implement-protocol/refs/retry.md:22`). No commit is made between tasks unless `--commit-tasks` is passed (`SKILL.md:18`), so the staged-set check of Task 10 (P:128) sees all 33 agent files.

## Category 2: guard_conditions

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: The acceptance criteria of Task 1 (P:31-33) would catch a caller inventory that is incomplete, and once the A-003 fix adds reads, they would check those reads too.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: P:33 checks only that the script and the inventory agree ("rerunning it prints the hits the inventory cites"), not that the inventory is complete. P:32 checks only the §7.1 citation. Two required reads have no check: the `workflow-reviser` start in `remediation.md`, which P:28 requires, and the §11.3 / `refs/reflection-rubric.md:139` read that A-003 adds (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:1219-1233`, `:619`). Without a matching criterion added to P:32, the A-003 fix changes the task text but nothing verifies it. A-003 deals with the search method, not with the check. A second gap of the same kind is the per-tier `--models` override of `/sc:troubleshoot` (`src/superclaude/commands/troubleshoot.md:55`, `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:414`). It is a model override set by the person who runs the command. Whether it ever reaches `confidence-calibrator` or `evidence-validator` is UNVERIFIED: line 414 names only the hypothesis agents.

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: C-005 says the spec's premise "behaviour does not change" holds inside a ccsession tier workspace.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The launcher replaces an alias variable "only when the workspace owner may use its tier" (docs:7). "An owner limited to tier2 and tier3 therefore gets only the haiku replacement" (docs:17), and an absent tier "leaves its variable exactly as inherited" (docs:17). The Member rule `*=tier2:tier2,tier2b,tier3,tier4` (S:30) gives no tier1b. So inside a tier workspace a Member's `sonnet` agent does not resolve to tier 1b. After the change, the same agent asks for `claude-gw-tier1b`, which the proxy now serves for agent requests (docs:23; S:7). Behaviour does change for every owner whose role lacks tier1b, even inside a tier workspace. Which model the inherited `sonnet` reaches is UNVERIFIED. C-005's line "holds inside a ccsession tier workspace only" should read "holds only for an owner whose role includes tier1b, inside a tier workspace". The change for Members is the purpose of PR 983, so this is a documentation boundary, not a defect in the move.

## Category 3: count_divergence

ID: INV-006
CATEGORY: count_divergence
ASSUMPTION: P:19 and S:23 list every agent with a picker-ID pin by naming "the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins".
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The repository has 6 such pins. The other 3 are `src/superclaude/agents/issue-judge-t1.md:6` (`claude-gw-tier1b`), `issue-judge-t2.md:6` and `issue-judge-t3.md:6`; see also test:29-38 (`ISSUE_WORKER_PINS`, six entries) and docs:43. The judges are still protected, because the "Only these agent files change" list at P:19 does not include them. Nothing changes in behaviour; the list of protected files is incomplete.

Also checked, the counts agree with the live files. Agents saying `model: sonnet`: 12 (the 12 names, Grep `^model:` in `src/superclaude/agents`). `inherit`: 32. `opus`: 2. Picker-ID pins: 6. That is 52 agent files with a model line, plus `README.md` and `__init__.py`. Plugin folder: 22 `.md` files plus `__init__.py`; only `implement-retry-adviser.md:6` (`inherit`) and `workflow-reviser.md:6` (`sonnet`) have a model line, so 20 files gain one. 21 plugin files = 20 + 1; 13 files change an existing line = 12 + 1; 33 staged agent files in all (P:128). The 8 cleanup-audit lines are `SKILL.md:68, :95, :114`, `templates/final-report.md:77-79` and `commands/cleanup-audit.md:46, :56` (Grep). test:325 is `== "sonnet"`, test:186 is the `def`, and the docs line numbers 3, 33, 39, 50 and 194 are right. A one-line replacement shows `1 1` in numstat and a one-line addition shows `1 0`.

## Category 4: collection_boundaries

ID: INV-007
CATEGORY: collection_boundaries
ASSUMPTION: `plugins/superclaude/agents/` holds the only copies of the agents, so the mirror rule and the parity test cover every copy.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: A second set of copies exists in the repo-root `agents/` folder: `agents/sc-*.md` (20 agents) and `agents/sc-README.md` (Glob). None has a `model:` line (Grep `^model:` outside the source and plugin agent folders: hits only in the developer guide at line 409 and in `sc-bare-review/SKILL.md:5`). Tests read these files (`tests/commands/test_help_text_fixes.py:93` reads `agents/sc-pm-agent.md`). The spec's mirror rule covers only `plugins/superclaude/agents/` (S:16, S:25), so this is outside scope. Record it as a follow-up Note so that nobody reads the parity test as covering every copy.

ID: INV-008
CATEGORY: collection_boundaries
ASSUMPTION: A plugin copy and its source "carry the same model line" whenever `_frontmatter_model` returns equal values, and the new test can name a plugin file whose source is missing.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: `_frontmatter_value` (test:122-131) strips quotes, so `model: "inherit"` and `model: inherit` compare equal. It returns the first key whose stripped name is `model`, indentation ignored. It returns `None` both for a file with no frontmatter and for frontmatter with no model line. Exact bytes are enforced only for `workflow-reviser.md` (`tests/agents/test_workflow_reviser_readonly.py:52-55`) and `implement-retry-adviser.md` (`tests/skills/test_task_workspace_lifecycle.py:921`). For the missing-source case: if the test calls `_frontmatter_model` on a source path that does not exist, `read_text` raises `FileNotFoundError`, and the test errors without the named message P:91 asks for. The test must call `is_file()` first. The `__init__.py` file in the plugin folder is not picked up by the `*.md` pattern. The longest source frontmatter differs from its copy: `src/superclaude/agents/deep-research-agent.md:5-29` has a 23-tool list, then `model: inherit` at :29, while the plugin copy closes at line 5 with no `tools:` (`plugins/superclaude/agents/deep-research-agent.md:1-5`). That does no harm, because the test compares only the model value and P:20 governs only the position of the edited line.

## Category 5: interaction_effects

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: The C-004 fix (bring `tiers.md:68` and the 8 cleanup-audit "Sonnet" lines up to date) can be applied without breaking any current test.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `test_tier_ids_appear_only_in_allowed_paths` (test:228-243) scans `skills` and `commands` (test:110) for the text `claude-gw-` and allows it only under `src/superclaude/agents/`, `cli/review/data/`, `cli/eval/slots/`, `skills/sc-issue-protocol/` and `skills/ccsession-tag/` (test:46-56, :164-165). If any of the 8 cleanup-audit lines (`src/superclaude/skills/sc-cleanup-audit-protocol/...`, `src/superclaude/commands/cleanup-audit.md`) is rewritten to name `claude-gw-tier1b`, this test fails, and so does the wide run of Task 10 (P:126). `tiers.md` is under the allowed `sc-issue-protocol/` prefix (test:54), so its line 68 may name the ID. The C-004 fix has to say in words which wording to use in the cleanup-audit files (for example "tier 1b"), not the picker ID.

ID: INV-010
CATEGORY: interaction_effects
ASSUMPTION: The guard part of C-004 ("the doc guard at test:323-330 checks only Haiku") can be fixed inside Task 3.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Task 3's acceptance criterion says "the only test line changed is the audit-scanner assertion and its docstring" (P:52). Making the guard at test:330 check more than "Haiku", or adding a second guard to the same function, breaks that criterion if it is done in Task 3. Done in another task, it needs a home: Task 7 is the only other task that edits the test file, and its criteria (P:94-96) say nothing about the guard. Any reviser that applies C-004 has to edit P:52 as well, or put the guard change in a task that permits it.

ID: INV-011
CATEGORY: interaction_effects
ASSUMPTION: Widening the edit scope for C-004 (back to S:25's `src/superclaude/`) needs only a change to P:21.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Task 10 stages only `.dev/tasks`, `.dev/issues/916`, `src/superclaude/agents`, `plugins/superclaude/agents`, the test file and the docs page (P:123). Its staged-set check reads only the two agent folders (P:128). Edits to `src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/**` or `src/superclaude/commands/cleanup-audit.md` would therefore stay unstaged while every acceptance check passes, and they would be missing from the pull request. `make verify-sync` (P:126) checks only `src/` against `.claude/`, not against the index. The C-004 fix has to change P:21, P:123 and P:128 together.

ID: INV-012
CATEGORY: interaction_effects
ASSUMPTION: The C-002 fix (skip `README.md`) and the C-008 fix (fail on an empty set of files) can be written independently.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: If the empty-set check runs before the README skip (on the raw `*.md` list), a plugin folder that holds only `README.md` passes the check and then compares nothing. The precedent at `tests/agents/test_tavily_tool_parity.py:50-51` checks the list it is about to scan. The merged fix should check the filtered list.

ID: INV-013
CATEGORY: interaction_effects
ASSUMPTION: The C-006 fix (rewrite docs:39) is covered by Task 8's acceptance check once C-001 is fixed, and the C-001 pattern forbids only stale text.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: docs:39 ("... cleanup-audit pin and issue-chain alias guards remain unchanged") contains neither "932" nor "keep that alias", so no part of P:107, with or without the C-001 fix, can see whether line 39 was rewritten. C-006 adds a line to read, not a check. In the other direction, the pattern forbids phrases whatever their tense. A correct sentence written as history, such as "kept the alias until issue #932 closed", matches `until \[?issue #?932` and fails the check. The executor must avoid those words, and the task text does not say so.

## Category 6: sufficiency_challenge

ID: INV-014
CATEGORY: sufficiency_challenge
ASSUMPTION: Once C-001 is fixed, Task 8's acceptance check (P:107-108) catches every page that still says the 12 agents wait, so C-001 is the only Blocking defect.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: With the fixed pattern (`wait(s|ing)? for \[?issue #?932|until \[?issue #?932|after issue #932|keep that alias`), all of the following still pass:
- **Line 194 with one clause deleted.** If only ", after issue #932" is removed from docs:194, the line still says "moving the 12 `sonnet` production agents to tier IDs remains for [issue #916](...)". That is false after Tasks 2 to 5, and no branch of the pattern matches it.
- **Line 3 with one clause deleted.** If only the "keep that alias until [issue #932] ... is done" clause is removed from docs:3, the line still says "so this page does not claim the move of those 12 to tier IDs is complete". No branch matches it.
- **All four sentences deleted.** If the four sentences are deleted instead of rewritten and one line names `test_plugin_agent_copies_carry_their_sources_model_line`, the check passes.

P:104 requires the page to say that the 12 agents now name `claude-gw-tier1b` and that issue 932 is done (pull request 983). No positive check covers either statement. A plain `grep claude-gw-tier1b` would pass anyway, because docs:12 and docs:43 already contain the ID. A-001 was accepted by all three advocates: a check that passes while the required edit is missing is a Decision defect. By that rule this gap is Blocking (Decision), so "fixing C-001 removes the only Blocking defect" is false. The deletion of ", after issue #932" in particular is likely, because the task tells the executor to "Change only text this edit makes false" (P:104).
Fix:
- Add `remains for \[?issue #?916|does not claim the move` to the forbidden pattern.
- Add positive checks: a line that names both the 12 agents and `claude-gw-tier1b`, and a line that names pull request 983 (`#983` or "pull request 983").

Also checked, no other acceptance check fails on the plan as written (by reading only; no test was run):
- **Task 1** (P:31-33): can always be met (see INV-004).
- **Task 2** (P:41-43): the policy test accepts `claude-gw-tier1b` in an agent file (test:152-161; tier1b is in `TIER_IDS`, test:67-72 and :367). The `agents` folder is an allowed location for picker-ID text (test:46-47).
- **Tasks 3 to 5** (P:51-53, :61-63, :71-73): no test except test:325 pins the model of any of the 12 (Grep of `tests/` for the 12 names and for `sonnet`; `tests/audit/test_agent_regression.py` has no "model"). Every pytest path named in the plan exists (Glob). `cmp` and the `^model: sonnet` grep are sound.
- **Task 6** (P:83-85): the plugin `pm-agent.md` tests match phrases, not bytes (`tests/commands/test_help_text_fixes.py:110-114`; `tests/skills/test_review_severity_rule.py:419-432`).
- **Task 7** (P:93-96): after Tasks 5 and 6 all 22 plugin copies match their sources (20 sources say `inherit` at their `model:` line; `implement-retry-adviser` is `inherit`; `workflow-reviser` is `claude-gw-tier1b` after Task 5).
- **Task 9** (P:116-117): `.dev/issues/916/blocker.md` is tracked (`git ls-files`), so the numstat check means something.
- **Task 10** (P:125-128): the 33-file count holds (Category 3).

Also checked, the C-001 fix pattern itself:
- **It catches all four sentences.** `wait(s|ing)? for \[?issue #?932` matches docs:50 ("waiting for issue #932"). docs:3 is still caught by `until \[?issue #?932` ("until [issue #932") and `keep that alias`; docs:33 by the same two parts; docs:194 by `after issue #932`.
- **It matches nothing else today.** "932" occurs only on docs lines 3, 33, 50 and 194, and "waiting for issue" only on docs:50.
- **Its only over-match is the history wording in INV-013.**
