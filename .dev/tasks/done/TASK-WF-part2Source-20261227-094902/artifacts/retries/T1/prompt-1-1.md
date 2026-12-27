Review one task for spec compliance.

Task brief: Task 1: Copy D09 and D14 and repoint every line that names them. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1790. The plan is .dev/tasks/to-do/TASK-WF-part2Source-20261227-094902/TASK-WF-part2Source-20261227-094902.md. T1.AC1: `cmp` reports no difference between each copy and its original. T1.AC2: `grep -rn 'reuse:' docs/testing/release | grep -c 'v5.0.0'` prints 25 (37 before). T1.AC3: `grep -rnE 'v5\.0\.0/user/(D09-hooks|D14-swarm)' docs/testing/release --include='G*.md' --include=README.md` prints nothing. T1.AC4: `uv run pytest tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_run_test.py tests/docs -q` passes, including `test_reuse_lines_name_existing_files_and_prefer_the_maintained_copy`. T1.AC5: `./artifacts/t1-references.md` holds both searches; no file is deleted or moved. Task text: First save the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for `D09-hooks-freshness-pragmatic.md` and `D14-swarm.md` to `./artifacts/t1-references.md`. Copy both files from `docs/testing/v5.0.0/user/` to `docs/testing/release/guides/`, byte for byte, leaving the originals. Repoint the four `reuse:` lines of `docs/testing/release/G15-freshness-hooks.md`, the six of `G09-swarm.md` and the example line in `docs/testing/release/README.md`, keeping the step numbers and the rest of each line. Reword the sentence on line 5 of G15 and of G09 so that it names the copy as where the reused steps are; write the old guide's version as "5.0.0", without a leading v, on the G15 line, which holds `reuse:`. The approver added: drop the word "(history)" on line 5 of G15.
Global constraints: Old records under docs/testing/v*/ are not edited. Do not delete or move any file. Changed delivery files are only under docs/testing/release/.
Start sha: 2b53263db226874ff7bf6842cafb8fa44bf31bc9
Diff against the start snapshot: run `git diff 2b53263db226874ff7bf6842cafb8fa44bf31bc9 -- docs/testing/release/G09-swarm.md docs/testing/release/G15-freshness-hooks.md docs/testing/release/README.md` in the root if you can run commands; else read those files. The two files docs/testing/release/guides/D09-hooks-freshness-pragmatic.md and D14-swarm.md are new (copies). Test evidence: .dev/tasks/to-do/TASK-WF-part2Source-20261227-094902/artifacts/t1-test-1.md is a machine-captured record you may cite.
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
