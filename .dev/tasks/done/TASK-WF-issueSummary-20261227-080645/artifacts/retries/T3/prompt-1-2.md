2f0ebf3edb41f297f9752eae2c62b599c288ff51
Review one task for spec compliance.

Task brief: Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1790. T3.AC1 to T3.AC6 are the six acceptance bullets, in order, of this task:
## Task 3: Move the release test to copies of D07 and D12

Depends on: Task 2

Covers: REQ-1790002, REQ-1790003, REQ-1790004

Copy `docs/testing/v5.0.0/user/D07-pr-submit.md` and `D12-reflect.md` byte for byte to `docs/testing/release/guides/` under the same names, leaving the originals. Repoint the `reuse:` line at line 64 of `docs/testing/release/G06-pr-git-closeout.md` and the three at lines 19, 341 and 448 of `G03-review-reflect.md`, keeping the step numbers and the rest of each line. In `tests/skills/test_model_alias_policy.py`, make `test_d12_manual_test_does_not_pin_the_old_reflect_model` check the original and the copy. Add a test to `tests/skills/test_release_testing_step_files.py` for the reuse targets. Before editing, save the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for both names to `./artifacts/t3-references.md`.

Acceptance criteria:
- `cmp` reports no difference between each copy and its original.
- `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` prints 37.
- A new test asserts that every path on a `reuse:` line under `docs/testing/release/*.md` exists and that no such line names the `v5.0.0` file of a guide present in `release/guides/`; it fails when one of the four lines is reverted.
- The model alias test fails if the D12 copy names `claude-opus-4-8`.
- `tests/docs/test_post_release_docs.py` and `tests/skills/test_release_prep_runs_post_release.py`, which read the G06 file, pass.
- `./artifacts/t3-references.md` shows both reference searches; no file is removed, moved or merged.

## Phase 3: Outcomes
Global constraints: Old records under docs/testing/v*/ and docs/testing/master-51f0c9a1/ are not edited. Do not delete or move any file. Change nothing under src/.
Start sha: 2f0ebf3edb41f297f9752eae2c62b599c288ff51
Diff against the start snapshot: run git diff 2f0ebf3edb41f297f9752eae2c62b599c288ff51 -- docs/testing/release/G03-review-reflect.md docs/testing/release/G06-pr-git-closeout.md tests/ and compare the two new files under docs/testing/release/guides/ with their originals (cmp). Test output summary: .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080645/artifacts/t3-test-1.md. Reference searches: .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080645/artifacts/t3-references.md.
Delta diff from the previous reviewed tree (empty on the first review): only artifacts/t3-references.md in the plan folder was rewritten.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=T3.AC6 at=.dev/tasks/to-do/TASK-WF-issueSummary-20261227-080645/artifacts/t3-references.md:5 anchor="save the output of" chk=n,n,n,y family=evidence-not-raw-output fix=save the unedited output of both searches first=A1 origin=new: the file is a condensed list, not the command output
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
