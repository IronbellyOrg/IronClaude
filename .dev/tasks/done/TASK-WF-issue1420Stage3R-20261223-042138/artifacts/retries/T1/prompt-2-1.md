7fb262efd02a018364b4b330e7554b6aefe0ecde
Review one task for spec compliance.

Task brief: ## Task 1: Record the approved keep rows and accept only an owner approval on other rows

In `tests/ci_support/ledger.yaml` replace every `approver: "pending: reviewer of this pull request"` by `approver: "COORD-IronClaude, 2026-12-23"`; all 191 rows are `keep` rows and no other field changes. In `scripts/ci_selection.py` `validate_rows` (line 187) add the rule that a row whose `action` is `drop`, `merge`, `move` or `reduce` is valid only when `approver` is a text that starts with `owner: ` followed by the owner's name and date; any other value, a non-text value included, is a problem that names the row and says that only the owner approves such a row. This is a guard against mistakes: the tool cannot tell who typed the text. Keep rows keep today's rule. Update the two sample rows that use the approver `an owner` (`tests/ci_support/test_selection_check.py` line 48, `tests/ci_support/test_selection_ledger.py` line 55). Rewrite the test at `tests/ci_support/test_selection_check.py` line 1245, which requires the note "pending: 191 keep row(s)" on the real ledger, to require no pending note, and keep the pending note covered by a test on a temporary ledger. Add tests to `tests/ci_support/test_selection_ledger.py`: on a `drop` and a `move` row the approvers `COORD-IronClaude`, `pending: owner`, a worker name and a number are invalid and `owner: name, date` is valid; a `COORD-` approver on a `keep` row is valid. In `docs/developer-guide/test-suite-and-ci.md` replace the section "The owner's answer and the decisions still open" by the four owner rules in plain words with the owner's words quoted, keeping the sentence that the five times target is not claimed as a result, and update the test in `tests/docs/test_test_suite_and_ci_page.py` that pins the three open decisions.

Acceptance criteria:
- `uv run python scripts/ci_selection.py ledger --validate` passes on the real ledger, and `grep -c "COORD-IronClaude, 2026-12-23" tests/ci_support/ledger.yaml` prints 191.
- A `drop`, `merge`, `move` or `reduce` row without an `owner: ` approver fails `ledger --validate`, proved by the new tests.
- `uv run python scripts/ci_selection.py check --phase plan` prints `check plan: ok` with no "wait for their approver" note.
- `uv run pytest tests/ci_support tests/docs -q` passes; the summary line is saved in `./artifacts/t1-test-summary.txt`.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:22

AC ids in the order of the bullets above: T1.AC1, T1.AC2, T1.AC3, T1.AC4, T1.AC5. Working folder: /home/coder/workspaces/worktrees/IronClaude/issue-1420. Plan package folder (`./artifacts/` paths are relative to it): /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138.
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
Start sha: 7fb262efd02a018364b4b330e7554b6aefe0ecde
Diff against the start snapshot: read the file /tmp/impl/s3/T1.diff (git diff from the start snapshot to the current tree snapshot 3fe5db80a558ff588e4b7045be9462a0b25d226e)

Codegraph context: index_state=stale checked_at=2026-12-23T04:33:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1420 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1420; call codegraph only when index_state: fresh, never to widen scope. Dependents check ran on the Grep and Read floor: validate_rows callers (scripts/ci_selection.py ledger command and check) are unchanged and print its problems.
Delta diff from the previous reviewed tree (empty on the first review): read the file /tmp/impl/s3/T1.delta.diff
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/developer-guide/test-suite-and-ci.md:99 anchor=scripts/ci_selection.py:159 chk=n,y,n,n family=owner-approver-format fix=use OWNER_APPROVER.fullmatch with r"owner: \S.*, \d{4}-\d{2}-\d{2}" and add a rejected case each for a missing comma and for text after the date first=A1 origin=new: The page says the approver must read `owner: <name>, <date>` and that ledger --validate refuses anything else, but the check only matches from the start and needs no comma.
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
