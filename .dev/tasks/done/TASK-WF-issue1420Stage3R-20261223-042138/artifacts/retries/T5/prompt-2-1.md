ed858792eb752c37417b28a150a902409a4a6843
Review one task for spec compliance.

Task brief: ## Task 5: Set the shard count to 12

Depends on: Task 4

In `tests/ci_support/lanes.yaml` change `shards` from 7 to 12 and correct the comment above the lane `shard`. In `tests/ci_support/test_selection_lane.py` lines 25 to 34, require a non-empty sorted file list, not more than one file, since shard 0 holds one file at 12; keep the comparison with the lane command (M-01). Write `./artifacts/t5-shard-count.md`: the totals of `uv run python scripts/ci_selection.py partition --shards K --json` for K 10, 12 and 14, the prediction for K 12 from the measured numbers of `./artifacts/timing-evidence.md` (setup 36 s, collection 23 s, upload 3 s, the heaviest group's worker-seconds divided by 4 workers, the longest single item of 45 s as a floor), made twice, with that group's total in the timing record (484 at K 12) and with the largest file in the hosted logs (355) (M-06), the predicted total wait (planner, longest shard, summary and two job gaps, and again with the 53 s and 93 s gaps seen when other runs queued), and that every number is a prediction. It states that the total wait predicted from 484 misses the goal, and names splitting the two heavy files (`tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_pre_push.py`) as the next step if the hosted run misses (M-06). `tests/ci_support/timings.json` is not regenerated.

Acceptance criteria:
- `uv run python scripts/ci_selection.py check --phase plan` prints `check plan: ok` and `partition` prints 12 shards with every inventory file in exactly one.
- `./artifacts/t5-shard-count.md` holds the three K rows, the constants with their sources and both predictions from both totals, each marked unverified, with the miss and the next step (M-06).
- `uv run pytest tests/ci_support tests/identity tests/docs -q` passes; the summary line is saved in `./artifacts/t5-test-summary.txt`.
- Start state: none, launch path unchanged: .github/workflows/test.yml:3

AC ids in the order of the bullets above: T5.AC1, T5.AC2, T5.AC3, T5.AC4. Working folder: /home/coder/workspaces/worktrees/IronClaude/issue-1420. Plan package folder (`./artifacts/` paths are relative to it): /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138.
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
Start sha: ed858792eb752c37417b28a150a902409a4a6843
Diff against the start snapshot: read the file /tmp/impl/s3/T5.diff (git diff from the start snapshot to the current tree snapshot aee937ba17e0c7300c661ba23b6dfc99ccfec48a)

Codegraph context: index_state=stale checked_at=2026-12-23T04:33:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1420 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1420; call codegraph only when index_state: fresh, never to widen scope. Dependents check ran on the Grep and Read floor: no symbol changed by the fix; only one sentence of the shard count note.
Delta diff from the previous reviewed tree (empty on the first review): read the file /tmp/impl/s3/T5.delta.diff
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=./artifacts/t5-shard-count.md:47 anchor=./artifacts/timing-evidence.md:34 chk=n,y,n,n family=unsupported-queue-claim fix=say that more shards do not remove queue delays and may add to them, each shard being one more job; the concurrent-job limit is not verified first=A1 origin=new: The file states that the shard count does not change queue delays; nothing supports this, and 12 shards ask for five more runners per run than 7.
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
