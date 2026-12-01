# Codegraph grounding (one readiness check per run)

## Run state

- index_state: fresh (MCP `codegraph_status` with projectPath answered "Changes since index: 0 added, 0 modified, 0 removed"; 4453 files; latest file indexed 2026-11-30T13:04:14Z)
- access: mcp (lookup tools listed: codegraph_search, codegraph_node, codegraph_callers, codegraph_callees, codegraph_impact)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-942
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-942
- checked_at: 2026-11-30T20:39:52Z
- SUPERCLAUDE_CODEGRAPH_PRIMITIVES: unset; no codegraph init or index run was active (pgrep printed nothing)
- tokens: none

## Resolved symbols

All in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` at HEAD aa48fb18e (rows are leads; each range below was also Read before this plan names it):

- `atomic_write_text(path, text)` :183 (mkstemp in the same directory, chmod 0o644, os.replace)
- `WARNING_ORDER` :230-239 (closed list; `Outcome.as_dict` :276 calls `WARNING_ORDER.index`, so an unlisted code raises ValueError)
- `Outcome.note` :267, `Outcome.fail` :270
- `first_symlink(root, target)` :435 (first symlink among the components below root)
- `copy_issue_dir` :450, `write_record` :518
- `finish(out, row, wt, source, number, main_common, status, key)` :538 (check worktree, copy, write record)
- `cmd_worktree` :636 with inner `reuse_record` :646
- `read_settings(path, required)` :957 and `enforcement_preflight(wt)` :998 (reads `<wt>/.claude/settings.json` and `<wt>/.claude/settings.local.json` at :1045-1049; invalid JSON, a non-object file or `disableAllHooks: true` fails the launch)
- `cmd_launch` :1739 (calls `enforcement_preflight` at :1779, then `orca agent launch` at :1826-1829)

## Dependents

- `finish` (:538): callers `cmd_worktree` (:676, :737) and `reuse_record` (:652). The second `finish` that codegraph lists at :1743 is the unrelated inner function of `cmd_launch`. One call added inside `finish` therefore covers the created, reused and record-reused outcomes.
- `atomic_write_text` (:183): callers `cmd_prompt` (:805), `record_launch` (:1662), `write_record` (:518), `write_launch_result` (:244). The plan reuses it unchanged.
- `read_settings` (:957): one caller, `enforcement_preflight` (:998). It is read-only and is not edited.
- `WARNING_ORDER` (:230): read by `Outcome.as_dict` (:276); pinned by `test_every_worktree_warning_code_is_listed_with_a_remedy_line` in `tests/skills/test_issue_protocol.py:449` (each code must appear in the "Error handling" part of `src/superclaude/skills/sc-issue-protocol/SKILL.md` and in a `| `CODE` |` row of the Wave 7 table in `src/superclaude/skills/sc-issue-protocol/refs/claim.md`).
- Tests that drive the worktree step: `tests/skills/test_issue_orca_worktree.py` (118 tests; happy-path tests such as `test_fo18_exact_commands_and_no_forbidden_flag` assert `warning is None`, so a not-ignored check must not add a warning in the fixture repository).
- Contract: `src/superclaude/core/WORKER-CONTRACT.md:316` is the "Worktree, then worker" bullet naming the worktree step; its tests are in `tests/skills/test_worker_contract.py` (placement text is pinned at :370, :531, :920-932 and :1256-1257; any line holding `--worktree new-child` must also hold `--setup skip`).
- Docs that restate the warning codes and are not pinned by tests (follow-up, not part of this plan): `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:547, :1411, :1621` and `docs/designs/sc-issue-claim-pipeline-flag.md:287`.
- Not touched: `src/superclaude/skills/ccsession-tag/ccsession-orca` (Coder image wrapper; the owner said not to edit it) and `~/.claude/settings.json`.
- Plugin mirror: none for `sc-issue-protocol` (`plugins/superclaude/skills` holds no issue skill and no copy of `orca_worktree.py`).

## Pre-check

Run after the plan passed the gate (Grep, Read and codegraph; no new readiness check). Result: every file and symbol the tasks name resolves; three plan statements were corrected and the plan edited before the reflect call.

- Resolved without change: `orca_worktree.py` functions and line numbers cited by Tasks 1 and 2 (`atomic_write_text` :183, `first_symlink` :435, `run` :132, `write_record` :518, `finish` :538 with call sites :652, :676, :737, `WARNING_ORDER` :230, `Outcome.as_dict` :276, `cmd_launch` :1739, `enforcement_preflight` :998, `read_settings` :957); the contract bullet "Worktree, then worker." at `WORKER-CONTRACT.md:316`; `SKILL.md` lines 91 and 161; `refs/claim.md` rows at lines 119 and 120; `Makefile` targets `sync-dev` (line 109) and `verify-sync` (line 166); test helpers `FakeOrca` (:73), `row` (:301), `listing` (:321), `add_worktree` (:333), `main_row` (:350), `run_wt` (:354), `orca_calls` (:376), `created_scene` (:397), `tab_scene` (:889), `launch_scene` (:1345), `run_launch` (:1383), `launch_calls` (:1401); `_bullet` in `test_worker_contract.py:3787`.
- Corrected in the plan: Task 6 named a "healthy-guard fixture" without a name, now `launch_scene`, `run_launch` and `launch_calls`; Task 4 cited the helper by a loose name, now `_bullet(start)` at line 3787; Task 2 said to look for a warning-code list in the script docstring, but the docstring (lines 1-60) has none and instead lists the commands the `worktree` step runs (lines 28-32), so the task now adds the new `git ls-files` command there.
- Dependents of touched symbols that no task names: none that a test or a runtime path reads. The restating documents `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (lines 547, 1411, 1621) and `docs/designs/sc-issue-claim-pipeline-flag.md` (line 287) are listed as out of scope in the plan Constraints.
- Still UNVERIFIED (named in the plan): the line ranges issue 949 will edit (its plan is not readable from this worktree and `ironbelly/issue-949` has no commits ahead of `origin/integration`); whether one switch removes both kinds of grey text; whether a settings `env` value is read before the suggestion feature starts; the string type of the `env` value.

## Regeneration (Wave 4R, regenerate route, run 1)

This package replaces TASK-WF-ownerDecisionC-20261130-204000. The readiness check above is the one check of this run and was not repeated (checked_at 2026-11-30T20:39:52Z; no source file changed since, shown by the input-snapshot hash check of the first review at 2026-11-30T21:10Z). New facts used by this plan, read from `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` at HEAD aa48fb18e: `finish()` :538-576 (the copy block starts at :564, the "not copied as is" note is at :569-570, `write_record` is at :571-575); `Outcome.as_dict` :276-290 (a second code is printed as `also <code>: <text>`); `atomic_write_text` chmod at :197. `git rev-parse --absolute-git-dir` and `--git-common-dir` are not run by any existing step; Task 2 adds them to the docstring command list.

## Pre-check (Wave 4, regenerated plan)

Run before the second reflect call: the files and symbols each task names exist (script, SKILL.md, claim.md, WORKER-CONTRACT.md, the three test files and the eight consumer test files, all present); `claim.md:109` ends with a colon and the table starts at :111 (read in the first review). Not in any task (dependents not named): `tests/skills/test_issue_l2_install.py` and the hook tests are now named in Task 6.

## Wave 4R surgical repair (cycle 1)

This package replaces TASK-WF-ownerDecisionC-20261130-211000 (archived). The readiness check of this run is unchanged (index_state fresh, checked_at 2026-11-30T20:39:52Z; no source file changed, shown by the drift checks of both reflect runs). The repair changed three blocking findings (MG-01 to MG-03) in the plan text only. Facts relied on by the repair, read at HEAD aa48fb18e: `atomic_write_text` at `orca_worktree.py:183` with `os.chmod(tmp_name, 0o644)` at :197 and `os.replace` at :198; callers `cmd_prompt` :805, `record_launch` :1662, `write_record` :518, `write_launch_result` :244; the launch-level guard classes text matching `*.claude/settings*` as TAMPER at `src/superclaude/hooks/scripts/launch-level-guard.sh:781` and denies it at levels W, WA, F, FS at :823.

## Wave 4R surgical repair (N1 wording fix)

Replaces TASK-WF-ownerDecisionC-20261130-213517 (archived; plan-sha256 5582df9d6bfb0721a6d2f68797415bb0b2c446ef0dcbb59ad4c3b49e3f5cd228; reason N1). Only plan lines 67, 73 and 167 changed. Readiness check unchanged.
