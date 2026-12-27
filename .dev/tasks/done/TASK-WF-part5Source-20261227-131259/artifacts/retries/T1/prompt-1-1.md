8fcf93cb61e3f0e5e0e6693e5134fb9a2361571e
Review one task for spec compliance.

Task brief: Task 1: Tighten the test, copy D08 and E02 and repoint what names the old files. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1790. The plan is .dev/tasks/to-do/TASK-WF-part5Source-20261227-131259/TASK-WF-part5Source-20261227-131259.md. T1.AC1: `cmp` reports no difference between each of the two copies and its original. T1.AC2: `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` prints 0 (6 before). T1.AC3: `./artifacts/t1-red.md` records the tightened test failing before the step files were changed, and it passes afterwards. T1.AC4: The five repointed lines differ from the old ones only in the guide path. T1.AC5: Line 5 of G17 names the three files under `docs/testing/release/guides/`. T1.AC6: Lines 235 and 635 of the design name `docs/testing/release/guides/`. T1.AC7: `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_run_test.py tests/docs -q` passes. T1.AC8: `./artifacts/t1-references.md` holds both searches; no file is deleted or moved. Task text: First save the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for `D08-ccsession.md` and `E02-ccsession-model-data-publishing.md` to `./artifacts/t1-references.md`. In `tests/skills/test_release_testing_step_files.py`, change the last assertion of `test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy` to require that no reuse target contains `/v5.0.0/`, and record its failing run before any other edit. Copy D08 from `docs/testing/v5.0.0/user/` and E02 from `docs/testing/v5.0.0/sysop/` to `docs/testing/release/guides/`, byte for byte, leaving the originals. Repoint the five `reuse:` lines of `docs/testing/release/G17-session-ccsession.md` (lines 19, 137, 181, 203, 221), changing only the path. Reword line 5 of G17 so that it names the copies of D08, E01 and E02 and writes the old release as "5.0.0". In `docs/designs/sc-release-testing.md`, update D5.7 (line 235) and the "Step files" table row (line 635) to say borrowed guides are reused from their maintained copies in `docs/testing/release/guides/`; in D5.7 also point the example `reuse:` path at the copy.
Global constraints: Old records under docs/testing/v*/ and docs/testing/master-51f0c9a1/ are not edited. Do not delete or move any file. Change nothing under src/.
Start sha: 8fcf93cb61e3f0e5e0e6693e5134fb9a2361571e
Diff against the start snapshot: run `git diff 8fcf93cb61e3f0e5e0e6693e5134fb9a2361571e -- docs/testing/release/G17-session-ccsession.md docs/designs/sc-release-testing.md tests/skills/test_release_testing_step_files.py` in the root if you can run commands; else read those files. The two files D08-ccsession.md and E02-ccsession-model-data-publishing.md under docs/testing/release/guides/ are new (copies). Evidence: t1-red.md (the failing run before the step files changed) and t1-test-1.md under .dev/tasks/to-do/TASK-WF-part5Source-20261227-131259/artifacts/ are machine-captured records you may cite.
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review):
Saved-probe re-check hit locations (may be empty):

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
