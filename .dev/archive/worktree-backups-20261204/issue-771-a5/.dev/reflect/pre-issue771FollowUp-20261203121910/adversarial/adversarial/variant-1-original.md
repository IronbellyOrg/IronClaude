persona: analyzer
model_class: opus
model: claude-gw-tier1a
reviewer_model_self_report: claude-gw-tier1a (Claude, Anthropic)
confidence: 0.8

# Reviewer 1 card (analyzer), pre-execution, issue 771 follow-up plan

Verdict: FAIL (four Blocking findings: N1, N2, N3, N4)

## Findings

N1. Blocking (Missing), Task 3. `uv run pytest tests/hooks` cannot pass in the planned order. The guard tests take the expected text of every block message from the design doc's section 9 table (tests/hooks/test_launch_level_guard.py:36, :89-99, :891-903; id list must equal the table ids at :50-70 and :1715-1716). The plan adds the two new messages to that table only in Task 4 (plan line 70), which runs after Task 3 and which Task 3 does not depend on (plan line 68). Fix: move the two section-9 rows (LL-PUSH-BRANCH, LL-FORCE-ADD) into Task 3, add both ids to the test's id list and rename `test_design_table_holds_all_eighteen_ids`.

N2 (T1 F1). Blocking (Missing), Tasks 2 and 3. The tracked plugin copies of both hooks must stay byte-identical to src/ and executable; the plan never updates them. Evidence: tests/hooks/test_launch_level_guard.py:4753-4758; tests/hooks/test_launch_level_guard_l2_tokens.py:149-151; tests/cli/test_install_hooks.py:977-980 (identity hook copy incl. executable bit) and :1142-1145. tests/cli is in no acceptance command, so a drifted identity hook copy passes every check Task 2 names. Fix: Tasks 2 and 3 each copy their hook to plugins/superclaude/hooks/scripts/ and keep it executable; add tests/cli/test_install_hooks.py to the acceptance commands; rename the "stamp_three" test.

N3 (T1 F2). Blocking (Decision), Task 3(c). The force check lists only -f, --force and short clusters. Git accepts any unique prefix of a long option, so `git add --f .env` and `git add --forc .env` pass. Evidence: plan line 55(c); the guard already handles letter clusters for `gh api` at launch-level-guard.sh:576. Reviewer did not run git; relies on T1's scratch-repo run. Fix: treat any non-empty prefix of --force (--f through --force) as forced; add acceptance rows for --f and --forc.

N4. Blocking (Decision), Task 3(c). The natural place for the check (the G3 subcommand table) only sees a git word in command position, so it misses forms the guard already catches for commit and push: `find . -name .env -exec git add -f {} +`, `git rebase -x "git add -f .env" HEAD~1`. Evidence: launch-level-guard.sh:715 (non-command-position git word skips the table), :601-607 (commit, push, merge also get a whole-text scan), :727 (add, rebase, stash are no-ops). Fix: detect in two places: the table under `add`, and the whole-text scan next to :602-607; add the class to the loop (:809) and a FORCEADD:FS row before the catch-all LL-BROKEN (:828); add acceptance rows for the find -exec and rebase -x forms.

N5. Medium, Task 3(b) and existing tests. The plan does not say where the new branch class goes in the class loop and ignores existing test rows it breaks. test_launch_level_guard.py:783 binds FS with the bare word `full-submit`; after the change every FS push is denied, so the allowed-push rows at :2303-2310 (PUSH_OK :2243) fail. `git push origin HEAD` (:2317) is expected to give LL-PUSH-FORM at FS and would give LL-PUSH-BRANCH if the new class precedes PUSHFORM in the loop (launch-level-guard.sh:809). Fix: place the class after PROTECTED and PUSHFORM; change the test's FS binding to a two-line record naming `feature`; keep the oracle hand-written.

N6. Medium. Residual risk not stated: pushing from a script file still reaches any branch (tests/hooks/test_launch_level_guard_l2_tokens.py:103 pins `bash ./push.sh` as allowed at every level; launch-level-pre-push.sh:17 and :156-160 refuse only main, master, integration). The plan's freeze on the pre-push hook (plan line 24) is not in source.md. Fix: owner decides (a) lift the freeze so the pre-push hook refuses governed FS pushes to any branch but the recorded one, or (b) record the gap as a named limit in the design doc in Task 4.

N7. Medium. Older identity hook copies reject the two-line record: the launch check reads the guard's version stamp (orca_worktree.py:1015, :1158-1164) but only checks that the identity hook is registered (:1213-1216); launch-job-identity.sh:183-184 rejects the new form and :500-502 exits 2, so every Bash call of that FS session is blocked with an unclear message. Fails closed. Fix: add a version line to the identity hook and check it, or state that `superclaude install` refreshes both together.

N8 (T1 F4 changed). Medium. More places say the record is one word: orca_worktree.py:61 (docstring); orca_worktree.py:1649 (launch result says the session file "holds only the level word", false at FS); docs/designs/sc-issue-launch-level-hook.md:73-74. T1's brief.py:161 item only mentions `pending` (refuted). Fix: list these in Task 1 or Task 4.

N9. Note. Task 1 acceptance (plan line 34) refuses a branch containing `..`; the Constraints rule (plan line 22), reused by Tasks 2 and 3, allows it. The handoff allows 255 characters (handoff.py:170), the plan caps at 200 (fails closed at H7). Fix: add "no `..`" to the Constraints rule; state the cap as intended.

N10. Note. Task 3(a) does not say the record ends with a newline or how much the guard reads; the identity hook accepts exactly `full-submit\nbranch=<b>\n`. A read capped at the exact valid length would accept a valid record plus a third line. Fix: one exact format for both hooks; guard reads at least one byte more than the longest valid record.

## Status of T1 findings

F1 confirmed, wider (N2). F2 confirmed (N3), git prefix matching not run by the reviewer. F3 confirmed, Medium (LIMIT shared at launch-job-identity.sh:71, :142 and caps hook events at :462). F4 changed (N8; brief.py:161 part refuted). F5 changed, now Blocking (N4). F6 confirmed, Note (H6 `enforce` already refuses an old guard before H7, WORKER-CONTRACT.md:405).

Not checked: git and tests not run; docs/designs/sc-issue-claim-pipeline-flag.md rows IR-1, LA-2, D5 not read.
