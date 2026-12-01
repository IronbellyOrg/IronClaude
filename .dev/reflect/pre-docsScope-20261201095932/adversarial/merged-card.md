# Merged reviewer card (UC-1 pre-execution review of the issue 916 docs follow-up plan)

<!-- Provenance: base V3 (adversarial/variant-3-original.md, reviewer 3, refactorer, opus); merged 2026-12-01 by the merge-executor agent from V1 (variant-1-original.md), V2 (variant-2-original.md), V3 and the Round 2.5 invariant probe (invariant-probe.md), following adversarial/refactor-plan.md -->

**Verdict: FAIL.** Four findings block execution: Task 4 would write a forbidden picker id into the developer guide (M1), Task 1's count check cannot match what its command prints (M2), Task 1 drops the spec's rule to state only what the test enforces (M3), and the test searches in Tasks 1, 3 and 4 can hand files that are not tests to pytest (M4).

## Findings

### M1: Blocking (Decision), Task 4 tells the executor to write a picker id into the developer guide, which the spec and the plan's own Constraints forbid
<!-- Source: Variant 3, F1 -->
<!-- Source: Variant 1, F2 -->
<!-- Source: Variant 2, F1 -->
<!-- Source: Invariant probe, INV-007 -->
**Evidence:**
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:66` says the rewrite should state that an agent file may name "a known ccsession tier picker ID such as `claude-gw-tier1b`".
- The spec says the opposite at `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:20`: "No picker id and no undated native model id is added to the cleanup-audit files, the developer guide or any text outside the allowed paths." The plan's own Constraint at `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:21` also bans a picker id, "for example `claude-gw-tier1b`", in the developer guide.
- The coverage matrix has no row for `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:20`. Row INF-005 (`.dev/reflect/pre-docsScope-20261201095932/artifacts/coverage-matrix.md:15`) covers only the cleanup-audit sentence at `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:12`.
- Nothing would catch the mistake. Task 4's checks (`.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:69-71`) never search the guide for `claude-gw-`. `test_tier_ids_appear_only_in_allowed_paths` scans only `src/superclaude/{agents,commands,skills,cli,hooks,core}` (`tests/skills/test_model_alias_policy.py:110`, `:251-266`), never `docs/`.
- Sentence 2 of `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414` already uses `claude-gw-tier3` as the example issue-worker pin. That is false: the workers and judges pin tier2b, tier2 and tier1b (`tests/skills/test_model_alias_policy.py:29-38`). Task 4 does not say to remove it.
- A whole-file search works today: the guide's only `claude-gw-` string is at line 414, and the guide has no dated model id (INV-007).

**What changes if corrected:** The Task 4 edit and its checks. Task 4 drops "such as `claude-gw-tier1b`", describes the picker-id case in words with no `claude-gw-*` string, and removes the false `claude-gw-tier3` example. A new acceptance check requires that the rewritten paragraph contains no `claude-gw-` string. The rule also says whether a bare `claude-gw-` prefix counts, since a writer may use it to describe what a picker id looks like (INV-007).
**Confidence:** 0.8
**Sources:** V3 F1 (base), V1 F2, V2 F1, INV-007.

### M2: Blocking (Decision), Task 1's count check expects 12 `claude-gw-tier1b` lines, but the command prints 14 and strips the file names it would need to check the named agents
<!-- Source: Variant 3, F2 -->
<!-- Source: Variant 1, F1 -->
<!-- Source: Variant 2, F2 -->
<!-- Source: Invariant probe, INV-010 -->
**Evidence:**
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:34` says `grep -h "^model:" src/superclaude/agents/*.md | sort | uniq -c` "shows 12 lines with `claude-gw-tier1b` plus the three issue-worker and three issue-judge pins".
- A live grep finds 14 files with `model: claude-gw-tier1b`: the 12 moved agents plus `src/superclaude/agents/issue-worker-t1.md:6` and `src/superclaude/agents/issue-judge-t1.md:6`. It also finds 2 `claude-gw-tier2`, 2 `claude-gw-tier2b`, 2 `opus` and 32 `inherit`.
- `uniq -c` prints "14 model: claude-gw-tier1b". No line of its output says 12. "The rest inherit" checks no number at all.
- The command strips file names and groups identical values, so it cannot show the 12 moved agents and the 6 issue agents separately, and its saved output cannot prove the names the criterion relies on. The plan itself separates the two groups at `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:30` (V2 F2).
- The grep counts any `model:` line at the start of a line anywhere in a file, while the test reads only the frontmatter header (`tests/skills/test_model_alias_policy.py:122-135`). Today the 53 files give 52 lines (`README.md` has none). No test checks the paragraph's "true today" counts, so they can go stale after the rebase (`.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:28`) without anyone noticing (INV-010).

**What changes if corrected:** The expected output in the Task 1 check becomes exact: 14 `claude-gw-tier1b`, 2 `claude-gw-tier2`, 2 `claude-gw-tier2b`, 2 `opus`, 32 `inherit`. The check states how 14 is derived (the 12 moved agents plus `issue-worker-t1` plus `issue-judge-t1`) instead of freezing the totals, and the counts are recomputed after the rebase. A separate check compares the named agents, because grouped totals cannot. As written, one reader passes the same output and another fails it.
**Confidence:** 0.95
**Sources:** V3 F2 (base), V1 F1, V2 F2, INV-010.

### M3: Blocking (Missing), Task 1 drops the spec's rule to "state only what it enforces" and lists today's facts as rules
<!-- Source: Variant 3, F3 -->
<!-- Source: Invariant probe, INV-005 -->
**Evidence:**
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:11` says "Read the test first ... and state only what it enforces."
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:30` changes this to "says only what is true". It then lists facts that are true today but that the test does not enforce: "the other agent files say `inherit`", and that the 12 agents pin `claude-gw-tier1b`. It also drops the spec's "any remaining alias agents name an alias" (`.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:11`).
- The test lets any ordinary agent name an alias, `inherit`, a known tier ID or any non-image gateway picker ID (`tests/skills/test_model_alias_policy.py:3-6`, `:95-103`, `:152-161`). The exact pins it enforces are `ISSUE_WORKER_PINS` and `OWNER_MODEL_PINS` (`:29-44`), plus one of the 12 moved agents: `:348` asserts that `audit-scanner` is `claude-gw-tier1b`. The other 11 are only checked for an allowed form (`:152-161`) (INV-005).
- The paragraph opens "Within the scope of `tests/skills/test_model_alias_policy.py`" (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68`). A rewrite that follows `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:30` would credit the test with rules it does not have.
- Task 1's checks (`.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:33-34`) compare the paragraph only with the live agent files, never with the test. A paragraph that misstates the test would pass them.
- Scope: this finding covers Task 1 only. Task 4's narrower wording is the Medium finding M9.

**What changes if corrected:** The Task 1 instruction and its checks. The paragraph separates what the test enforces from what happens to be true today:
- **Enforced:** exact pins for the 6 workers and judges and the 2 `opus` owner exceptions; `audit-scanner` on `claude-gw-tier1b`; aliases only for skills and commands; for ordinary agents, an alias, `inherit`, a tier ID or a gateway picker ID; an explicit `model:` line in every agent file.
- **True today:** the other 11 moved agents use tier1b, and 32 agents say `inherit`.

Add a check that every rule the paragraph credits to the test matches the test.
**Confidence:** 0.55
**Sources:** V3 F3 (base, scoped to Task 1 by the Round 2 split of C-004), INV-005.

### M4: Blocking (Decision), the test searches in Tasks 1, 3 and 4 can return files that are not tests (a `.json` fixture, `.pyc` files), and pytest rejects them with exit code 4
<!-- Source: Variant 3, F5 -->
<!-- Source: Debate Round 2, pytest source reading -->
<!-- Source: Invariant probe, INV-012 -->
**Evidence:**
- The search at `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:58`, `grep -rln "sc-cleanup-audit-protocol\|cleanup-audit.md" tests`, matches `tests/recommend/fixtures/routing_refresh_cases.json:485` (`"report": "analyses/cleanup-audit.md"`).
- pytest raises `UsageError` for a path it cannot collect (`.venv/lib/python3.10/site-packages/_pytest/main.py:855-866`), and a usage error exits with code 4 (`.venv/lib/python3.10/site-packages/_pytest/config/__init__.py:125`). This was read from pytest's source in Round 2 of the debate, not observed in a run. So Task 3's third check (`t3-tests.log`) fails even though no test failed.
- The searches at `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:35` and `:71` have the same weakness. `grep -rl` also lists compiled `.pyc` files. `tests/skills/__pycache__/test_model_alias_policy.cpython-310.pyc` exists now and very likely contains the strings `"skills/sc-issue-protocol/refs/tiers.md"` and `"skills/sc-cleanup-audit-protocol"` (source at `tests/skills/test_model_alias_policy.py:350`, `:508`). Every pytest run in the plan adds more `.pyc` files.
- The cause is the plan's choice of an unfiltered `grep -rln ... tests`. The checks hit are Task 1 bullet 3 and Task 3 bullet 3, and Task 4 bullet 3 if a `.pyc` matches. The failing step is the pytest call that receives those paths.

**What changes if corrected:** Add `--include='*.py'` to the three searches. On `*.py`, Task 3's search returns only test files (INV-012).
**Confidence:** 0.9 (the `.json` match is certain; the exit code comes from reading pytest's source, not from a run)
**Sources:** V3 F5 (base), Round 2 pytest source reading (debate transcript), INV-012.

### M5: Medium, the spec's "Commit locally" has no home in the plan, and the coverage-matrix row INF-013 misreads `source.md:26-28`
<!-- Source: Variant 3, F7 -->
<!-- Source: Variant 1, F4 -->
<!-- Source: Variant 2, F3 -->
<!-- Source: Invariant probe, INV-001 -->
<!-- Source: Invariant probe, INV-002 -->
**Evidence:**
- "Commit locally on `clayphi/issue-916-docs`. Do not push." is in the spec's Constraints (`.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:24`).
- Row INF-013 (`.dev/reflect/pre-docsScope-20261201095932/artifacts/coverage-matrix.md:23`) marks the commit "excluded-by-spec" and cites `source.md:24, 26-28`. The section at `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:26-28` lists only what happens after pull request 1020 merges: rebase, re-run the gates, open the pull request.
- The plan has no commit step and no staging step. It ends with the owner-decision note and the unchanged-file checks (`.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:75-81`).
- A commit task inside the plan would not fix this (INV-001). The final review and the archive run only after every task is complete (`~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:46-70`), and the move to `done/` needs a new `git add` (`:36`). A commit task runs before them, so the branch still ends with uncommitted changes. Even `--commit-tasks` leaves the last line for "the next boundary commit" (`src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:139`).
- The executor would also refuse such a step (INV-002). The project copy `.claude/commands/sc/implement.md:101` forbids "Commit without `--commit-tasks` on the invocation line". The installed `~/.claude/commands/sc/implement.md:100` lists "Auto-commit" under Will Not, and `~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md:72` and `:76` agree. The installed skill has no `refs/commit-step.md` at all.
- In the repo copy, `/sc:implement` commits only with `--commit-tasks` or an existing `commits.md` (`src/superclaude/skills/sc-implement-protocol/SKILL.md:18`); the installed copy has neither (M13).
- So the run ends with uncommitted changes. The later rebase needs a commit, so the agent will probably commit afterwards; nothing inside the plan depends on it.

**What changes if corrected:** Plan text only; no task is added. The Constraints state that the commit is made after `/sc:implement` archives the package, not by a task. Row INF-013 is corrected so it no longer marks the commit "excluded-by-spec". Which paths the commit stages is M12.
**Confidence:** 0.5
**Sources:** V3 F7 (base; Medium kept over the advocates' Blocking consensus, remedy replaced), V1 F4 (Medium grade kept), V2 F3 (gap evidence only; its Blocking grade and commit-step remedy are not adopted), INV-001, INV-002.

### M6: Medium, Task 1's test set misses `tests/skills/test_issue_protocol.py` and other tests that read every ref by glob
<!-- Source: Variant 3, F4 -->
<!-- Source: Invariant probe, INV-004 -->
**Evidence:**
- The search at `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:35` uses the pattern `sc-issue-protocol/refs/tiers\|refs/tiers.md`. It finds `test_issue_judge_agents.py`, `test_issue_t1_fallback.py` and `test_model_alias_policy.py`.
- It misses `tests/skills/test_issue_protocol.py`, which reads every ref through `REFS.glob("*.md")` (`:31`, `:33`, `:163`, `:174`, `:522`, `:952`). That file names the target only as `"tiers.md"` (`:232`). It also runs `test_no_source_tree_path_in_skill_files` over the whole skill folder (`:992-1003`).
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:23` asks for "the tests that cover the ... issue-protocol text (find them with grep on the file names)". A grep for `tiers.md` or `sc-issue-protocol` finds this file.
- `tests/skills/test_issue_worker_agents.py:420` also reads every ref file through a glob. 25 `*.py` test files name `sc-issue-protocol` (INV-004). [The probe's added claim that no search on file names can find `test_issue_worker_agents.py` was dropped by the evidence validator: it names `sc-issue-protocol` at `:127`, `:151-155` and `:237`.]
- The risk is concrete. `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:30` sends the executor to `ISSUE_WORKER_PINS` and `OWNER_MODEL_PINS`, whose keys are `src/superclaude/agents/...` paths (`tests/skills/test_model_alias_policy.py:29-44`). Copying one into `tiers.md` would break `test_no_source_tree_path_in_skill_files` and the CLAUDE.md installed-path rule, while every Task 1 check still passes.
- Graded Medium, not Blocking: the plan names no step that fails; a test is left unrun. The non-test paths in M4 carry the Blocking part.

**What changes if corrected:** The Task 1 test-list check runs `tests/skills/test_issue_*.py` (INV-004) in addition to the `*.py`-only search results (M4), and `t1-tests.log` covers them.
**Confidence:** 0.65
**Sources:** V3 F4 (base, re-graded from Blocking (Decision) to Medium by the V1 and V2 majority), INV-004.

### M7: Medium, Task 5's note states a per-call model as fact while the inventory marks the calibrator's argument UNVERIFIED
<!-- Source: Variant 1, F5 -->
<!-- Source: Invariant probe, INV-008 -->
**Evidence:**
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:77` has the note state that a per-call model beats the agent file's `model:` line, "so these two paths do not use `claude-gw-tier1b`".
- `.dev/issues/916/caller-override-inventory-tiers.md:17` says of the calibrator: "The literal Agent-call argument is not written in these files: UNVERIFIED."
- V1 found that the section 11.3 selection rule (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:1219-1233`, rule at `:1227`) shows no Agent call passing a `model` argument. In Round 2, V1 conceded that the section 7.1 per-call aliases are written into the reflect skill, so this finding covers the calibrator's argument only.
- The inventory records that `/sc:workflow`'s re-review starts `reflect-reviewer` with no model (`.dev/issues/916/caller-override-inventory-tiers.md:24`). But `sc-workflow-protocol/refs/remediation.md:71` names `reflect-reviewer` and says nothing about a model, so a statement that the `/sc:workflow` path is unaffected rests on the same missing evidence the inventory marks UNVERIFIED for the calibrator (`.dev/issues/916/caller-override-inventory-tiers.md:17`, `:24`) (INV-008).
- The note also leaves out the `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` caveat (`.dev/issues/916/caller-override-inventory-tiers.md:34`) (INV-008).
- The note is written for the pull request to quote, so it would carry an unverified claim without qualification.

**What changes if corrected:** The note carries the UNVERIFIED qualifier for the calibrator's literal Agent-call argument, gives the `/sc:workflow` claim the same qualifier instead of stating it as fact, and adds the `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` caveat. `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:77` and the acceptance check at `:80` change together (INV-008).
**Confidence:** 0.55
**Sources:** V1 F5 (U-003, narrowed to the calibrator after the Round 2 concession), INV-008.

### M8: Medium, Tasks 2 and 3 acceptance and the Constraints run `uv run ruff` and `make lint` without the pinned `ruff==0.15.20`
<!-- Source: Invariant probe, INV-006 -->
**Evidence:**
- `pyproject.toml:50-54` pins `ruff==0.15.20`, because format output changes between versions.
- `.venv/bin` has no ruff, so `uv run ruff` falls back to `/usr/local/bin/ruff`, version 0.17.3. Nothing fails for lack of ruff, but `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:47` and `Makefile:50` check with the wrong version.
- The Constraints' `--with ruff` (`.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:23`) is not pinned either.

**What changes if corrected:** The lint and format checks and the Constraints use `uv run --with ruff==0.15.20`, the version `pyproject.toml` pins.
**Confidence:** 0.8 (set at merge; the probe gives a severity, MEDIUM, but no number)
**Sources:** INV-006.

### M9: Medium, Task 4's wording lists only an alias, `inherit` and a tier id; the test also allows any non-image gateway picker id
<!-- Source: Variant 3, F6 -->
<!-- Source: Variant 1, F3 -->
**Evidence:**
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:66` says "an agent file may name an alias, `inherit` or a known ccsession tier picker ID".
- The test also accepts the picker ID of any non-image gateway model, whether or not it is in a tier (owner decision of 2026-11-30, issue #915). See the docstring at `tests/skills/test_model_alias_policy.py:3-6`, `_gateway_id_allowed` at `:95-103`, `_model_allowed` at `:152-161`, and `test_agent_may_name_a_gateway_model_in_no_tier` at `:443-455`.
- The test also has an effort rule: an agent naming `claude-gw-glm-5.4` must set an accepted `effort:` (`tests/skills/test_model_alias_policy.py:92`, `:224-232`).
- The spec has the same narrow wording (`.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:14`), and the plan copies it. Task 4's own check, "each matching the test file as it is on disk" (`.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:69`), should catch the narrow sentence, so the instruction and the check disagree.
- The sentence the plan produces is true but incomplete. It still lets a reader conclude that non-tier gateway ids are rejected, which the test contradicts.

**What changes if corrected:** The Task 4 sentence lists every value the test allows: an alias, `inherit`, a known tier picker ID, or any non-image gateway model's picker ID, without writing a literal ID (see M1), and says the allow-listed pins are exact. The criterion "each matching the test file as it is on disk" then becomes satisfiable. Task 1's matching wording is covered by M3.
**Confidence:** 0.6
**Sources:** V3 F6, V1 F3 (Task 4 half of C-004, Medium after Round 2).

### M10: Note, the coverage matrix leaves out spec sentences that carry requirements (the plan covers them, except the one behind M1)
<!-- Source: Variant 3, F8 -->
<!-- Source: Variant 2, F4 -->
**Evidence:**
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:19`, second sentence ("check with `grep -rl` before assuming there is none"), is missing from INF-010 (`.dev/reflect/pre-docsScope-20261201095932/artifacts/coverage-matrix.md:20`). `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:19` states the result instead of making it a step. V3 confirmed with Glob that `plugins/superclaude/` has no copy of `tiers.md`, the cleanup-audit files or the developer guide.
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:12`, "Read each line and change only what the move makes false; keep every other word", is not quoted in any row, but the plan carries it at `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:53`.
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:14` (read the test and agent files before rewriting the developer guide) has no explicit row either (V2 F4).
- `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:20` is also missing; that gap is the root of M1.
- The matrix (`.dev/reflect/pre-docsScope-20261201095932/artifacts/coverage-matrix.md:11-23`) nevertheless reports no unmapped requirements at lines 27-28.

**What changes if corrected:** Matrix rows only; the plan's behaviour does not change.
**Confidence:** 0.7
**Sources:** V3 F8 (base), V2 F4 (C-006).

### M11: Note, Task 4 widens "make the sentence true" to "rewrite the first two sentences"
<!-- Source: Variant 3, F9 -->
**Evidence:** `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:14` asks to make "the sentence" true, meaning sentence 2, which is about the test. `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:66` says "rewrite the first two sentences". Sentence 1 of `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:414` describes what Claude Code accepts, not the test. Changing its word "optional" can be justified, because the test now requires a `model:` line in every agent file (`tests/skills/test_model_alias_policy.py:186-198`). `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:70` still keeps the last two sentences byte-identical.
**What changes if corrected:** Wording scope only.
**Confidence:** 0.5
**Sources:** V3 F9 (U-004).

### M12: Note, it is unclear which paths the commit stages
<!-- Source: Invariant probe, INV-009 -->
**Evidence:** `.dev/reflect/pre-docsScope-20261201095932/`, `.dev/issues/916/docs-scope.md` and `result.md` are untracked right now. The closing step proposed in the debate named only `.dev/tasks` and `.claude/`, while `.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md:19` limits evidence to `.dev/issues/916/`.
**What changes if corrected:** The Constraints statement added for M5 names the paths the commit stages. The probe recommends the code files, `.dev/issues/916/` and `.dev/tasks`.
**Confidence:** 0.7 (set at merge; the probe gives a severity, LOW, but no number)
**Sources:** INV-009.

### M13: Note, `source.md` does not say which copy of `/sc:implement` runs; the repo copy has `--commit-tasks` and the installed copy does not
<!-- Source: Debate, X-003 -->
<!-- Source: Variant 3, F7 -->
<!-- Source: Invariant probe, INV-002 -->
**Evidence:**
- The repo copy, `src/superclaude/skills/sc-implement-protocol/SKILL.md:18`, loads `refs/commit-step.md` when `--commit-tasks` is present or a `commits.md` exists. The installed copy under `~/.claude/skills/sc-implement-protocol/` contains neither string and has no `refs/commit-step.md` (debate X-003; INV-002).
- The command copies differ the same way: the project copy `.claude/commands/sc/implement.md:101` forbids committing without `--commit-tasks` on the invocation line, while the installed `~/.claude/commands/sc/implement.md:100` lists "Auto-commit" under Will Not (INV-002).
- Skills are read from `~/.claude/skills/` first (CLAUDE.md dual-surface rule), so the installed copy is the one a run would load (debate X-003).

**What changes if corrected:** The run instruction names which copy of `/sc:implement` executes the plan. That decides whether `--commit-tasks` exists at all, which is why V3 F7's original remedy could not be relied on. With M5 the commit stays outside the run either way, so no task changes.
**Confidence:** 0.95
**Sources:** Debate X-003, V3 F7, INV-002.

## Checked and found sound
<!-- Source: Variant 3, "Checked and found sound" (base content kept; finding numbers renumbered, last bullet updated) -->
- **Targets exist as the plan cites them:**
  - `refs/tiers.md:68` has the quoted text.
  - The eight "Sonnet" lines are where stated: `SKILL.md:68`, `:95`, `:114`; `templates/final-report.md:77-79`; `commands/cleanup-audit.md:46`, `:56`.
  - The current test is at `test_model_alias_policy.py:346-353`.
  - Reflect sections 7.1 and 11.3 are at `sc-reflect-protocol/SKILL.md:631` and `:1219`.
  - `.dev/issues/916/caller-override-inventory-tiers.md` is present.
- **Task 2 then Task 3 order works.**
  - Task 3 depends on Task 2 (`.dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md:51`).
  - Under the skill folder, only `SKILL.md` and `templates/final-report.md` contain "Sonnet". Together with `cleanup-audit.md`, the failing list is exactly the three files Task 2 names.
  - `/sc:implement` does not count an expected red test as a failed task (`sc-implement-protocol/SKILL.md:187-189`).
- **Task 3's "git diff shows only the lines named above" holds.** Every replacement stays inside an existing line, so no line moves.
- **Out-of-bounds edits:** no task touches agent files, `model:` lines, the reflect SKILL.md or `plugins/superclaude/`.
- **Not checked:** no reviewer and not the invariant probe ran pytest, ruff or `make`. The exit code in M4 comes from reading pytest's source in Round 2 of the debate, not from a run.

## Grounded vs inferred

- **Grounded (cited):** findings M1 to M9. Each rests on file:line citations copied from the reviewer cards or the invariant probe; M4's two pytest lines come from the Round 2 reading of pytest's source recorded in the debate transcript and named in the refactor plan.
- **Still inferred inside grounded findings:** M4's exit code was read from pytest's source, not observed in a run, and V3 says only that the cached `.pyc` file very likely contains the searched strings. M2's counts are live for this run and can change after the rebase. M7's calibrator argument is marked UNVERIFIED by the inventory itself. M5's remedy relies on the installed copy of `/sc:implement` being the one that runs (M13).
- **Confidence values set at merge:** M8 and M12, because the probe gives severities only.
- **Notes:** M10 to M13 change matrix rows, wording scope or the run instruction, not the behaviour of any plan task.

reviewer_model_self_report: merged by the merge-executor agent
