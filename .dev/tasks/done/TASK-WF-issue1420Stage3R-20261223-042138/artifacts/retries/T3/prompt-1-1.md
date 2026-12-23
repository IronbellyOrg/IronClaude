d0e43cb25fb9b335e65e322970ea6426c2308690
Review one task for spec compliance.

Task brief: ## Task 3: Let idle workers take pending tests with worksteal

Depends on: Task 2

In `.github/workflows/test.yml`, step "Run this shard" of the job `shard`, add `--dist worksteal` to the pytest command and say in the step comment why: with the default distribution one worker runs a slow file's consecutive tests alone (evidence in `./artifacts/timing-evidence.md`). Do not change the swarm, lint or trial commands. In `tests/identity/test_split_graph_wired.py` pin that the shard run command holds `--dist worksteal`, with a negative control that removes it.

Acceptance criteria:
- The shard step's command holds `--dist worksteal` and still ignores `tests/cli/test_verify_sync_hooks.py` and reads the argument file.
- `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_pre_push.py -q -n 4 --dist worksteal` passes and its summary line is saved in `./artifacts/t3-worksteal-local.txt`.
- `uv run pytest tests/identity -q` passes.
- Start state: none, launch path unchanged: .github/workflows/test.yml:3

AC ids in the order of the bullets above: T3.AC1, T3.AC2, T3.AC3, T3.AC4. Working folder: /home/coder/workspaces/worktrees/IronClaude/issue-1420. Plan package folder (`./artifacts/` paths are relative to it): /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138.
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
Start sha: d0e43cb25fb9b335e65e322970ea6426c2308690
Diff against the start snapshot: read the file /tmp/impl/s3/T3.diff (git diff from the start snapshot to the current tree snapshot 5b61ad05bc6996c2e2e8e25d6cab290306840180)

Codegraph context: index_state=stale checked_at=2026-12-23T04:33:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1420 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1420; call codegraph only when index_state: fresh, never to widen scope. Dependents check ran on the Grep and Read floor: no symbol definition changed; the shard step command is read by tests/identity/test_split_graph_wired.py and no other test pins its exact text (tests/identity passes: 192).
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
