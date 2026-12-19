persona: analyzer
model_class: opus
model: claude-gw-tier1a[1m]   (alias pin from the orchestrator)
reviewer_model_self_report: I cannot see the underlying model. The only name I have is the alias claude-gw-tier1a[1m] from my system prompt.
persisted by the orchestrator on receipt, 2026-11-30T21:30Z

## Verdict

FAIL. Two findings are blocking:

- **F1, Blocking (Decision).** The checksum check that fixes MF-02 cannot be run by the session that executes this plan. The plan's own commands name `~/.claude/settings.json`, and the launch-level guard refuses any such command at every level.
- **F2, Blocking (Decision).** The pass rule for the second live read has no unprepared control. A prepared session can pass it even when its next-prompt suggestions are still on, so the MF-01 fix is incomplete.

All other findings are Medium or Note.

## Deviations table

| id | location | finding | label | grade | evidence |
|---|---|---|---|---|---|
| F1 | plan:67, 73, 167 (Task 2 and the last Task 7 criterion) | Blocking (Decision). Affected action: the before and after checksum readings that must show nothing outside the repository changed (MF-02). The executor has to run `sha256sum ~/.claude/settings.json ~/.claude/WORKER-CONTRACT.md`. The guard classes any Bash text containing `.claude/settings` as TAMPER, reads included, and TAMPER is refused at levels W, WA, F and FS. The plan itself says the executor runs under the guard (plan:29). So the check cannot run as written, and the only ways to make it run are to dodge the guard or skip the check. Tier 1 called this command "observable" and missed the guard. | HIGH | Grounded: launch-level-guard.sh:418-443 (`LL_TT=$T` for Bash), launch-level-guard.sh:781 (`*.claude/settings*` gives TAMPER); test_launch_level_guard.py:3074-3085 (TAMPER blocks at every level) and :3235 (`~/.claude/settings.json` listed as a tamper path); plan:29. [INFERRED: the executor will be the bound worker of issue 942, which plan:29 assumes.] |
| F2 | plan:158-159 (Task 7, second read and pass rule) | Blocking (Decision). Affected action: the pass rule for the read taken after a multi-step turn (spec item 5, INF-011, MF-01 "pair with an unprepared control"). The control session is read only at startup. The captures show that after a turn an unprepared throwaway session showed no suggestion (D2), while real workers did (D2real). A bare `❯` in the prepared session's second read therefore proves nothing, yet the rule counts it as a pass. That would wrongly settle the open fact of whether one switch removes both kinds of grey text (plan:159). | HIGH | Grounded: plan:157-159; SUMMARY.md:10-11 and :25; source.md:11 and :29. |
| F3 | plan:156-157 (Task 7, first read "at once") | Medium. A read taken at once can land on the ccsession session-name question, or before Claude Code has drawn its input row. A busy or still-starting session also shows an empty `❯` (D7). Because the prepared and control reads are timed separately, the prepared read can come back bare simply because it was taken earlier, which gives a false pass. The procedure needs a fixed wait, a check for no spinner and no `esc to interrupt`, and an answer to the session-name question. | MEDIUM | Grounded: test_issue_orca_worktree.py:1326-1334 (`Session name (Enter or Ctrl+C = untagged; untagged after 30s):`); orca_worktree.py:58-61; SUMMARY.md:14 and :21. [INFERRED: how a launch without a prompt behaves on screen.] |
| F4 | plan:35 (Task 1 start condition) | Medium. The remote ref `origin/ironbelly/issue-949` does not exist; only the local branch does. The plan's fallback (ask the coordinator) does handle this, so the executor does not stall silently; it halts on an assumption the plan could have checked. The command also misses 949's local commits. Constraints line 24 uses the local name `ironbelly/issue-949`, so the two lines disagree. | MEDIUM | Grounded: /home/coder/workspaces/IronClaude/.git/refs/heads/ironbelly/issue-949 exists; packed-refs has no issue-949 entry; no remote ref was found by Glob; plan:24 vs plan:35. |
| F5 | plan:35 (instruction "rebase on `origin/integration` before editing") | Medium. The worktree already has a modified tracked file (`.dev/troubleshoot/diagnosability-rounds.json`). `git rebase` refuses to run with unstaged changes, the plan forbids commits, and the stash is shared with other sessions. The rebase step cannot be run as written and names no safe method. | MEDIUM | [INFERRED] from the session git-status snapshot (` M .dev/troubleshoot/diagnosability-rounds.json`). |
| F6 | plan:83 (Task 3 remedy row) | Medium. The remedy "fix or remove the file ... then restart that worker" is wrong for an invalid or non-object file. The launch preflight reads the same file and refuses the launch (`W-ENFORCEMENT-ABSENT`), so no worker exists to restart. The remedy should say to fix the file and re-run the launch. This is Tier 1's R3, which no task fixes. | MEDIUM | Grounded: orca_worktree.py:1045-1048 and :193-196 (`read_settings` failure becomes a preflight failure), :1779-1796 (launch refused). |
| F7 | plan:96, 98 (Task 4 bullet) vs plan:28 | Medium. The bullet adds "text after the prompt mark is never an empty prompt", which is a new definition: the contract does not define "empty prompt" anywhere today. plan:28 says that definition is a separate change, and the new test pins "empty prompt". It does lean toward "send nothing" (spec item 4), so nothing the spec requires is lost. | MEDIUM | Grounded: WORKER-CONTRACT.md:124, :139 and :141 (the term is used, never defined; grep found no other definition); plan:28. |
| F8 | plan:24, 35 (overlap with 949) | Medium. The start condition checks only `orca_worktree.py`. The source says 949 also does "Wave 8", and Task 3 inserts its paragraph immediately before `## Wave 8` in claim.md. Both plans also append to the same test file. The rebase risk is in claim.md too, and the plan does not check it. | MEDIUM | Grounded: source.md:21; claim.md:120-122; plan:83 and :111. |
| F9 | plan:67, 143 (`./artifacts/...`) | Medium. Task 2 and Task 6 do not say "in this package". An executor working from the repository root would write to the project-root `artifacts/` folder, which is never staged, instead of `.dev/tasks/<pkg>/artifacts/`. | MEDIUM | Grounded: plan:67, :143 (plan:153 does say "in this package"). The rule comes from user CLAUDE.md rule 4. |
| F10 | plan:44 | Medium. "A failure of ... the mode restore ... leaves the old file as it was" is false. By the time of the chmod, `os.replace` has already swapped in the new content at mode 0644. There is also a short window where a person's 0600 file, which may hold `env` secrets, is readable by others. | MEDIUM | Grounded: orca_worktree.py:194-198. |
| F11 | plan:118 vs plan:40 | Medium. `RecursionError` is in the plan's "never raises" handler, but no refusal test covers it (G2). | LOW | Grounded: plan:40, :118. |
| F12 | plan:121 (main-checkout test) | Note. On the path that reuses the record, `as_dict` makes `W-ORCA-LIST-FAILED` the warning, because it has index 0. The settings code appears only as `also W-WORKER-SETTINGS-FAILED:` in `detail`. "Reports the warning" should name the `detail` field, or a test could assert the wrong field. | LOW | Grounded: orca_worktree.py:276-281, :651-652. |
| F13 | plan:143 | Note (Tier 1's D8). The baseline on `origin/integration` names no command that can run under the worktree rules. | LOW | Grounded: plan:143. |

## Tier 1 card rebuttal

- **D1: PARTLY REFUTED.** The ref is indeed missing (Glob and packed-refs). The plan has an explicit fallback (ask the coordinator), so it is a halt, not an endless stall. See F4.
- **D2: CONFIRMED** (orca_worktree.py:194-198). See F10.
- **D3: CONFIRMED.** The contract never defines "empty prompt" (grep). See F7.
- **D4: CONFIRMED and sharpened.** Task 2 and Task 6 lack "in this package", so the files can land in the root `artifacts/` folder, which is never staged. See F9.
- **D5: PARTLY REFUTED.** The first reading after Task 1 still comes before anything that could touch `~/.claude`, because Task 1 edits one repository file only. The "owner's live edits" half stands. Both halves are overtaken by F1: the executor cannot take the reading at all.
- **D6: CONFIRMED** (test_issue_orca_worktree.py:1326-1334; orca_worktree.py:58-61). Also widened to a race between the prepared and control reads. See F3.
- **D7: UNVERIFIED.** I cannot run `orca agent launch --help`.
- **D8: CONFIRMED.** See F13.
- **D9: CONFIRMED** (`git_common_dir` at orca_worktree.py:298-302, `main_checkout` at :305-307). It is a Note.
- **D10: CONFIRMED** (orca_worktree.py:551-563). It is a Note.
- **G1: CONFIRMED as a Note.** plan:19 covers it.
- **G2: CONFIRMED.** See F11.
- **G3: CONFIRMED and graded Blocking.** See F2.
- **G4: CONFIRMED as a Note.** Only the repository copy of the wrapper is checked.
- **R1: CONFIRMED and widened to claim.md.** See F8.
- **R2: CONFIRMED.** `finish` runs from orca_worktree.py:652, :676 and :737.
- **R3: CONFIRMED** (orca_worktree.py:1045-1048, :1779-1796). The plan's remedy text is wrong. See F6.
- **R4: CONFIRMED, low risk** (docstring at :184-190).
- **R5: UNVERIFIED.** Only the live check can settle it.
- **R6: CONFIRMED.** `test_rule_check_fails_when_rule_removed` replaces every occurrence of each phrase (test_worker_contract.py:1241-1248).
- **R7: CONFIRMED.**

## What I checked

1. I read the brief, the spec and the whole plan.
2. In orca_worktree.py I read lines 1-320 and 320-770, `enforcement_preflight` (998-1069) and `cmd_launch` (1739-1838). These confirm the `finish` flow, the early returns, `as_dict` ordering, the symlink, record and common-dir checks, and that `stat`, `json`, `os` and `tempfile` are already imported. The plan's line numbers hold: 183, 197, 230, 276, 435, 518, 538, 564, 652, 676, 737, 805, 957, 998, 1739 and 1826-1829.
3. In the test file I read the fake `orca` and its `"effect"` (lines 33-68). The effect runs with `check=True`, so a failing `test -f` makes the fake exit 1 and the launch fails. The launch-order test design is therefore sound.
4. I confirmed that `add_worktree` and `created_scene` make real linked worktrees. The writer's check for the main checkout therefore does not refuse the existing happy-path fixtures, and the main-checkout test is buildable (the fixture's `main` is a plain repository, so its git dir equals its common dir).
5. Existing tests that the new file could break: I found no `tree_listing` or `iterdir` call on a worktree after `run_wt` (lines 2283-2290 run after launch only). The test at :783-796 has its source inside the worktree, and the new `.claude` file sits outside that source. No test pins the docstring's command list.
6. I traced how the launch-level guard classifies Bash commands (guard :418-443, :781) and the tamper test table (tests :3074-3085, :3233-3248). This is F1.
7. In WORKER-CONTRACT.md, lines 124, 139, 141 and 316 match the plan, and the bullet at 316 is one line, so "exactly one added line" is achievable. The regex at test_worker_contract.py:903-908 does not match a backticked `.claude/settings.local.json`. `_check_rule` and the removal test work as the plan expects.
8. In claim.md, lines 109-122 match: the colon at the end of 109, then the table, then `## Wave 8`; the COPY-FAILED and FIRST-TAB-LEFT rows are adjacent. SKILL.md lines 91 and 161 and test_issue_protocol.py:449-460 are as the plan says.
9. I read the captures SUMMARY.md: D1, D2, D2real and D7 ground F2 and F3.
10. The ref check for issue-949 (local only) grounds F4.
11. Fine as written: the warning code's position in `WARNING_ORDER`, the placement of the call after `if errors:`, the comparisons `is False` and `== "false"`, the inode test (the temp file exists before the replace), and the check that a refused file is never rewritten.

## Recommendations

1. **Task 2 (plan:67, 73) and Task 7 (plan:167).** Move the three `sha256sum` readings to the coordinator, which runs outside the guard. It takes one reading before it sends `/sc:implement` and one after `worker_done`, and records both in the package artifact. Tell the executor not to name `~/.claude/settings*` in any command and not to work around the guard. Success: no command the executor must run contains `.claude/settings`, `.claude/hooks` or `disableAllHooks`, and both readings exist with timestamps.
2. **Task 7 (plan:157-159).** Give the unprepared control the same multi-step turn and read it at the same point. Count the second read as a pass only when the control's second read shows text after `❯`; otherwise record "next-prompt suggestion not exercised". Success: a bare prepared second read cannot pass without a control that shows text.
3. **Task 7 (plan:156-157).** For both sessions: wait until the `❯` row is drawn, there is no spinner and no `esc to interrupt`, and a fixed N seconds have passed; answer or wait out the session-name question. Success: the procedure names the wait rule and both reads use it.
4. **Task 3 (plan:83).** Change the remedy to: fix or remove the file named in the detail, then re-run the launch, or restart the worker if one was started. Success: the row matches the refused-launch path at orca_worktree.py:1045-1048.
5. **Task 1 (plan:35).** Check the local branch `ironbelly/issue-949` and its worktree, include claim.md and the test file in the overlap check, and replace "rebase" with "stop and tell the coordinator" while the tree is dirty. Success: the command runs without "bad revision", and no git mutation is required of the executor.
6. **Task 4 (plan:96, 98).** Drop the empty-prompt definition sentence, or move it out of plan:28's out-of-scope list as an explicit decision for the approver. Success: plan:28 and the bullet agree.
7. **Tasks 2 and 6 (plan:67, 143).** Write `.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/artifacts/...`. Success: every artifact path starts with `.dev/tasks/`.
8. **Task 1 (plan:44).** Pass a mode into the write, or correct the sentence about a failed chmod. **Task 5 (plan:118).** Add a deeply nested JSON refusal case. **Task 5 (plan:121).** Assert the settings code in `detail`. Success: no claim that the old file survives a failed chmod; the RecursionError case passes with bytes unchanged.

## Self-report

Confidence: 0.8.

What could make me wrong:
- F1 depends on the plan being executed by a session bound to the launch-level guard. plan:29 says so, but if an unbound session runs `/sc:implement`, F1 drops to a Note.
- F2's Blocking grade depends on reading MF-01's "pair with an unprepared control" as covering the read after the turn as well as the startup read.

What I skipped:
- I did not read issue 949's plan.
- I did not check the eight consumer test files one by one.
- I did not verify the pinned test lines 241, 370, 531, 3916 and 4007.
- I could not run `orca agent launch --help`, git or pytest.

Files: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261130-211000/TASK-WF-ownerDecisionC-20261130-211000.md, /home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/hooks/scripts/launch-level-guard.sh, /home/coder/workspaces/worktrees/IronClaude/issue-942/tests/hooks/test_launch_level_guard.py, /home/coder/workspaces/worktrees/IronClaude/issue-942/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py, /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/SUMMARY.md
