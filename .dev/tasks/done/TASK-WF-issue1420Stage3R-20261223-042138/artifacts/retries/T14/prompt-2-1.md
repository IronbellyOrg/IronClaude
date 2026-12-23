c5fdc3a42cbced0020683aacbd4206d994ce3038
Review one task for spec compliance.

Task brief: ## Task 14: Write the hosted-run commands for the after-side measurement and the trials

Depends on: Task 6, Task 7, Task 8, Task 9, Task 10, Task 11, Task 12, Task 13

Write `./artifacts/hosted-run-commands.md`, starting from steps 3 to 6 of `.dev/tasks/done/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/hosted-measurement-handoff.md`, opening with `## In plain words` (Background, What each answer does, Risks). Every `gh` call names `--repo IronbellyOrg/IronClaude`. It holds, in order:

- Preconditions: the fix for `tests/cli/eval/test_panel_slots.py` is on the development branch and in this branch; `ironbelly/issue-1420` is pushed; its pull request holds these changes and its run is green.
- The checkout: the coordinator's own clean checkout of the branch, never a worker's; one variable `PKG` set to this package's folder under `.dev/tasks/done/`.
- After side: first `git push origin <final commit>:refs/heads/measure/ci-1420`, the final commit being the head of that green run; then three times `gh workflow run test.yml --repo IronbellyOrg/IronClaude --ref measure/ci-1420`, one at a time; `gh run view <id> --repo IronbellyOrg/IronClaude --json headSha -q .headSha` must print the final commit for each, else that run is not used (M-05); for each run `gh run view <id> --repo IronbellyOrg/IronClaude --json jobs > .dev/issues/1420/final/final-N.json` and `gh run download <id> --repo IronbellyOrg/IronClaude --dir .dev/issues/1420/final/run-N`.
- The report: `uv run python scripts/ci_selection.py report --baseline .dev/tasks/done/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/baseline/run-*.json --candidate .dev/issues/1420/final/final-*.json`.
- The comparison: `gh run download 51151346015 --repo IronbellyOrg/IronClaude --dir .dev/issues/1420/baseline/run-51151346015`; list the ids before with `jq -r '.collected[]' .dev/issues/1420/baseline/run-51151346015/*/record.json | sort -u > .dev/issues/1420/before-ids.txt` and after with the same command over `.dev/issues/1420/final/run-1/*/record.json` into `.dev/issues/1420/after-ids.txt`; write every id that `comm -23` (removed) or `comm -13` (added) of the two files prints into `.dev/issues/1420/expected-differences.txt` as the full node id, a tab and a named reason, never a whole file path; an id with no reason stops the comparison (M-03); then `uv run python scripts/ci_selection.py check --phase compare --baseline-records .dev/issues/1420/baseline/run-51151346015 --candidate-records .dev/issues/1420/final/run-1 --expected .dev/issues/1420/expected-differences.txt`. A changed outcome is never listed and stops the comparison.
- Trials: `uv run python scripts/ci_selection.py trials --verify`; then for each of S-01 and S-03 to S-10, make `trial/S-xx` from `measure/ci-1420` (M-05), `git apply "$PKG/artifacts/trials/S-xx.patch"`, commit, `git push origin trial/S-xx`, then `gh workflow run ci-trial.yml --repo IronbellyOrg/IronClaude --ref measure/ci-1420 -f strategy=S-xx -f arm=baseline -f manifest=tests/ci_support/trials/S-xx.txt` and the same with `--ref trial/S-xx -f arm=candidate`, checking that `headSha` is the final commit for the baseline arm and the `trial/S-xx` commit for the candidate arm (M-05); for each arm (`<arm>` is `baseline` or `candidate`) save `gh run view <id> --repo IronbellyOrg/IronClaude --json jobs > .dev/issues/1420/trials/S-xx/<arm>/jobs.json` and `gh run download <id> --repo IronbellyOrg/IronClaude --dir .dev/issues/1420/trials/S-xx/<arm>`, then `find .dev/issues/1420/trials/S-xx/<arm> -name 'timing-*.json' -exec jq -r '.items|to_entries[]|"\(.key)\t\(.value.outcome)"' {} + | sort > .dev/issues/1420/trials/S-xx/<arm>.tsv`; `diff` the two `.tsv` files: every id on one side only must be in the strategy's left-out list or rename map under `$PKG/artifacts/trials/`, and any other difference, a changed outcome included, means reject; add a row to a results table in this file (strategy, both run ids, both job times, differing ids, risk, keep or reject), which states that one pair of runs is indicative only (M-04); switch back and delete the trial branch. S-02 has no run of its own: the split is its change, merged in pull request 1653 and measured by the after side, not separately.
- Closing notes: which strategies cannot land without the owner's yes (S-03, S-04, S-05, S-06, S-07); a red run is not usable; the new shard count changes the staging parity comparison.

Acceptance criteria:
- `./artifacts/hosted-run-commands.md` opens with `## In plain words`, holds the sections above in that order, and holds no token or secret.
- Every command that starts a run or pushes a branch is marked as the coordinator's action; none is run by this plan.
- Every option of each `report`, `check` and `trials` command is listed by that subcommand's `--help`, and every `-f` input and `strategy` value of each dispatch exists in `.github/workflows/ci-trial.yml`, shown in `./artifacts/t14-command-check.txt`.

AC ids in the order of the bullets above: T14.AC1, T14.AC2, T14.AC3. Working folder: /home/coder/workspaces/worktrees/IronClaude/issue-1420. Plan package folder (`./artifacts/` paths are relative to it): /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138.
Global constraints: ## Constraints

- Owner rules of 2026-12-23, quoted in `./source.md`: (1) at least three runs before and three after, median with its spread; (2) the total wait until every required result is in is also part of the fivefold target; (3) the coordinator (approver text `COORD-IronClaude, 2026-12-23`) approves `keep` rows of the ledger, and only the owner approves a row that drops, merges, moves or reduces a test; (4) no test moves to a later lane without the owner's own yes for that test.
- The before side is the six saved runs under `.dev/tasks/done/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/baseline/` (median job time 1,116 s, median total wait 1,165.5 s, job time spread 425 s, on six commits). No new before run is started, so the goal does not move: one fifth of the medians is 223.2 s for the longest shard and 233.1 s for the total wait. The coordinator stated 223 s; the changes aim both under it.
- Pass rule, which the coordinator approves with this plan: a number passes when the goal minus the median of the after runs is at least the spread of the after runs, fails when the median is over the goal by at least that spread, and is borderline otherwise. The before spread is printed beside it and is not part of the rule, because a 425 s spread against a goal of 223 s could never pass.
- The graph that runs on pull requests drops, merges, moves and reduces no test. A candidate patch of a trial may, but it is a file under `./artifacts/trials/` only: it is never merged into the branch of this plan.
- The display names "Test on Python 3.10" (job id `test`) and "Test Summary" (job id `test-summary`) stay. Shard jobs stay "Test shard N of K"; a new K changes the job names that `scripts/staging_parity.py` compares, so a new K is merged into the development branch before the next staging proof. `scripts/staging_parity.py` is not changed.
- The shard count stays written once, as `shards` in `tests/ci_support/lanes.yaml`.
- No retry of any kind is added to the workflow (no `--reruns`, no `continue-on-error`).
- Starting a hosted run and pushing a trial branch are the coordinator's actions only.
- `scripts/ci_selection.py` uses only the standard library and PyYAML; local commands use `uv run`.
- Nothing under `src/superclaude/` or the distributable `.claude` folders changes. `tests/cli/eval/test_panel_slots.py`, broken on the development branch today, and the other unstable tests named in `./artifacts/timing-evidence.md` are not changed by this plan.
Start sha: c5fdc3a42cbced0020683aacbd4206d994ce3038
Diff against the start snapshot: read the file /tmp/impl/s3/T14.diff (git diff from the start snapshot to the current tree snapshot 72be257495e02a0b65b93adb534ee68d49ae6056)

Codegraph context: index_state=stale checked_at=2026-12-23T04:33:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1420 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1420; call codegraph only when index_state: fresh, never to widen scope. Dependents check ran on the Grep and Read floor: only the trial commands of the hand-over document changed.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B3 ac=scope at=./artifacts/hosted-run-commands.md:91 anchor=./artifacts/hosted-run-commands.md:91 chk=n,y,y,n family=trial-results-rows-lost fix=apply with --index and commit without -a, so uncommitted result rows stay in the checkout first=A1 origin=new: git commit -am on the trial branch commits the results table with the patch, and deleting the branch loses every earlier row.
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
