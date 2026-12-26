# Tier 1 reflection card (UC-1, pre-execution, second review: regenerated plan)

- Spec: `.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/source.md`
- Plan: `.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-032917/TASK-WF-regenerateSource-20261225-032917.md` (cited as `plan:<line>`)
- Coverage matrix: `.dev/reflect/pre-regenerateSource-20261225033401/artifacts/coverage-matrix.md`
- parsed_count 3, inferred_count 34, coverage_pct 1.00 (parsed), coverage_pct_union 0.62 (23 of 37), coverage_degraded: parsed-sparse (34 inferred rows against 3 parsed)
- S_scope 6 tasks, S_domains 3 (code, tests, docs), S_dev_density 14 of 37 = 0.38 by the word rule (by meaning 2 real part-gaps)

## Coverage and acceptance findings

- T1-F1, Blocking (Decision). The engine lock the update takes is not the lock of the scheduled job that runs the Coordinator checkout's code. plan:96 takes `tick_lock(root_key(<resolved worktree path>), state_home)`. The engine names its lock after the folder it scans: `src/superclaude/cli/engine/worker.py:556-562` resolves `root` and takes `tick_lock(root_key(resolved), state_home)`, and the coverage pass read the scheduled job as `engine tick --root /home/coder/workspaces/IronClaude` run from the Coordinator checkout's own `.venv`. The update and that job would never exclude each other; `engine-busy` could not occur for it; the tests at plan:107 and plan:109 pass anyway because they hold the same wrongly named lock. The safeguard of source.md:65 is presented as working (plan:43) and has no limit listed at plan:45.
- T1-F2, Blocking (Decision). The gate of Task 2 rejects the merge call of Task 4 as written. plan:62 raises `ValueError` when "the first argument after the options above" is not one of six commands; plan:96 runs `git -c merge.autoStash=false merge --ff-only ...` through it, where that first argument is `-c`. A builder following both lines cannot make both acceptance lists pass (plan:66 exact six commands, plan:111 recording check).
- T1-F3, Blocking (Decision). The start check tests the copy of superclaude that ran the command (plan:96, "the running Python interpreter importing `superclaude.cli.main`"), which is the updated checkout only when the command is started from that checkout's own environment. Otherwise `"starts": true` and exit 6 (plan:44) say nothing about the updated code, which is the failure source.md:75 asks to report. plan:45 records that the install the jobs use "was not verified" but not that the start check depends on it.
- T1-F4, Blocking (Safety). The command's own timeout can stop a merge part way (plan:62 gives every git call a timeout, no value named), and plan:126 then exits 3 "with no answer printed": the `from` commit that source.md:75 wants reported is lost and the checkout is left in the state of source.md:76 by the command itself. No test covers it.
- T1-F5, Medium. Two existing sentences become false and no task corrects them: `docs/developer-guide/coordinator-standing-interface.md:9` ("reads files and writes only its own small state files") under plan:36 ("existing text of the page stays unchanged"), and `docs/user-guide/cli-groups.md:119` and its exit-code list at line 129 (plan:145 allows only one narrow change; exit code 6 is not added there).
- T1-F6, Medium. Checks that do not establish their claim: plan:70 (`grep -c "index"` above 0 does not show the assertion is in every state test); plan:66 and plan:83 (index bytes before and after `git status` likely pass with or without the protective options, since no test makes a tracked file's timestamp change without a content change); plan:71 and plan:119 (no command named); plan:128 searches only `src/superclaude/` while plan:22 defines "not switched on" over scripts, scheduled jobs and hooks too.
- T1-F7, Medium. plan:42 and plan:64 say the fetch "updates only the remote-tracking reference" and "writes nothing except what the fetch writes"; a fetch also writes `FETCH_HEAD` and new objects into the repository shared by all worktrees. The first sentence goes into the page untested.
- T1-F8, Medium. The run-ledger job runs under an outer lock for its whole run (the coverage pass read `flock -w 100 /home/coder/.aidev/run-ledger.lock` in the crontab); the plan takes only the inner lock, which it honestly says protects little (plan:45). Taking the outer lock would have to be an option because the path belongs to the workspace template.

## Structural findings

- T1-F9, Medium. plan:130 says `Covers: REQ-1368001, REQ-1368002` with no qualifier while plan:21 says both are met "only for the command half"; an id count reports both as covered. The gate of the planning tool forbids any other text on that line, so the qualifier can only live in the Constraints, where it is.
- T1-F10, Note. plan:86 and plan:137 ("Start state: none ...") sit in the acceptance lists and state nothing that can pass or fail; the planning tool's gate requires that exact bullet.
- T1-F11, Note. plan:45 names the leftover git lock of a killed merge but not the mixed files (source.md:76).

## Risk surface

- The update changes code that scheduled jobs execute (source.md:13, source.md:34). The two safeguards meant to cover that (engine lock, start check) do not work as written (T1-F1, T1-F3); the ledger lock is honest but thin (T1-F8).
- No owner answer is assumed: no default target (plan:38), no action on a diverged branch (plan:96), nothing calls the update (plan:22). Task 4's "modified files never block" rule and its locks are the parts to redo if the owner answers differently (plan:24).

## Recommendation

Do not execute as written. Repair T1-F1 to T1-F4 on a copy of the plan (the engine lock key must be the scanned folder, passed in as an option; the gate must allow the fixed `-c merge.autoStash=false` setting; the start check must run the updated checkout's own interpreter or say plainly that it does not; a merge timeout must still print the `from` commit), then the Medium findings in one pass.
