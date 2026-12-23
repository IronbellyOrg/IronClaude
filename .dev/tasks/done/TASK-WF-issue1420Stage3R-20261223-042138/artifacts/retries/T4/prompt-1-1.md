fb8ca4a22cceeb1611a3762e387dd013614e86ba
Review one task for spec compliance.

Task brief: ## Task 4: Shorten the planner, the gate and the summary chain

Depends on: Task 3

In `.github/workflows/test.yml`: the jobs `plan` and `test-summary` check out only what they read (`actions/checkout@v4` with `sparse-checkout` of `tests` and `scripts`; cone mode also keeps the top-level files); the checkout step takes 23 to 36 s in each today. The gate job `test` drops the steps "Checkout code", "Set up uv and Python 3.10" and "Install pyyaml" and keeps the record download, the record count and the fail-closed step. `test-summary` no longer needs `test`, so it runs beside the gate, and its `needs` is `[plan, shard, swarm-marker-matrix, lint, doctor-check]`. Nothing goes unchecked: the summary has every need the gate has, `check_summary` in `scripts/ci_selection.py` (lines 842 to 848) fails on a missing shard record, a red gate still turns the run red, and the branches require no status check (`required_checks` in `scripts/staging_parity.py`). Update `tests/identity/test_workflow_aggregators.py` (the rule that the summary lists every other job now excepts the gate `test`, and the parametrized negative control at line 467 keeps all three cases: for `test` it removes nothing and asserts no `test-summary does not list` problem while `test` is absent from those `needs` (M-02)), `tests/identity/test_split_graph_wired.py` (the pins of `needs` and of the gate), `.github/workflows/README.md` and the job-graph paragraph of `docs/developer-guide/test-suite-and-ci.md`.

Acceptance criteria:
- The jobs are `plan`, `shard`, `test`, `swarm-marker-matrix`, `lint`, `doctor-check`, `test-summary`; `test` needs `[plan, shard]` with `if: always()` and fails on a failed, cancelled or skipped need; `test-summary` does not need `test` and still fails on a failed, cancelled or skipped need.
- A copy of the tree limited to `tests`, `scripts` and the top-level files gives the same assignment hash as the full tree, and `check --phase summary` over one saved set of records prints the same result there, both shown in `./artifacts/t4-sparse-plan.txt`.
- `uv run pytest tests/identity tests/docs -q` passes; the summary line is saved in `./artifacts/t4-test-summary.txt`.
- Start state: none, launch path unchanged: .github/workflows/test.yml:3

AC ids in the order of the bullets above: T4.AC1, T4.AC2, T4.AC3, T4.AC4. Working folder: /home/coder/workspaces/worktrees/IronClaude/issue-1420. Plan package folder (`./artifacts/` paths are relative to it): /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138.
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
Start sha: fb8ca4a22cceeb1611a3762e387dd013614e86ba
Diff against the start snapshot: read the file /tmp/impl/s3/T4.diff (git diff from the start snapshot to the current tree snapshot b5eebe771c73f0a95c4d132e242ba0638987cc8f)

Codegraph context: index_state=stale checked_at=2026-12-23T04:33:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1420 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1420; call codegraph only when index_state: fresh, never to widen scope. Dependents check ran on the Grep and Read floor: the jobs' needs are read by scripts/ci_selection.py check summary through --needs-json (only the jobs of records: shard, swarm-marker-matrix, lint), by tests/identity/test_workflow_aggregators.py, tests/identity/test_split_graph_wired.py and tests/identity/test_ci_trial_workflow.py (shard steps only, unchanged); scripts/staging_parity.py compares job names, which did not change, and branches require no status check (required_checks).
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
