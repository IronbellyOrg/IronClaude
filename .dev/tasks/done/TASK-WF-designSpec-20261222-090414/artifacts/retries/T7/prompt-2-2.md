a9aca9d30e27d67e0496de57bd82a3779a0f3451
Review one task for spec compliance.

Task brief: ## Task 7: Update the design documents

Depends on: Task 2, Task 3, Task 6

In `docs/designs/issue-watcher.md` add row T-16 to the transitions table of section 7.4 (the table ends with T-15 at line 508): from a `failed` entry with `launches` 0 and the null launch fields; trigger: the cycle's final commit with the saved size above 1,048,576 bytes, backoff elapsed and a complete discovery read lacking the issue; to: no entry; effects: only `entries` changes, `consumed_log` is untouched, the attempt count is lost; function `record.trim_store(doc, discovered, now, limit)`. Replace the FU-11 row text at line 905 with: partly built by issue 821, launch-free `failed` entries trimmed above 1 MiB, every other state unbounded pending a durable completion record, which needs an owner decision. In `docs/designs/issue-watcher-setup.md` add a row for `store_size_limit` to the reason table beside `approvers_stale` (line 622), with exit code 0, kind warning, and a description of the line and its two keys `store_bytes` and `trimmed_entries`. See `./source.md` section 3.5. In `docs/designs/issue-watcher-setup.md` the sentence at line 576 changes "79 names" to "80 names" and "lists 78" to "lists 79" (M-5).

Acceptance criteria:
- T7.AC1: `docs/designs/issue-watcher.md` section 7.4 holds a T-16 row with the columns of the neighbouring rows, and the FU-11 row says "partly built by issue 821" and names what stays unbounded.
- T7.AC2: `docs/designs/issue-watcher-setup.md` lists `store_size_limit` as a warning with exit code 0 and its two keys, next to `approvers_stale`.
- T7.AC3: No other line of either document changes, except the count sentence at line 576 of the setup document (M-5).
- T7.AC4: Line 576 of `docs/designs/issue-watcher-setup.md` says 80 names and lists 79 (M-5).
- T7.AC5: `make lint` and `make test` pass, or each remaining failure is shown to fail identically on a clean copy of `origin/integration` (M-1).
Global constraints: ## Constraints

- Scope is the watcher only: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, their tests, `tests/issue_pipeline/test_discover.py` and two design documents. No schema change, no new entry field, no compaction, no `status` key, no stored throttle, no per-issue audit line, no in-flight cap, no state-folder filesystem check and no runbook rewrite.
- The removable class is exactly: state `failed`, `launches` 0, `consumed_at`, `pending_at` and `operation_id` null, `record.backoff_elapsed` true, a complete discovery read, and the issue absent from it. The `attempts_exhausted` tombstone and every other `abandoned` entry, and every `pending`, `launched`, `unknown` and `claimed` entry, stay. The state is checked before `backoff_elapsed`, which raises for any other state.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Requirement numbers 001 to 021 in the tables of `./source.md` are the merged requirements of the brainstorm; test names carry the suffix `__w13`.
- Gates: `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (`./source.md` section 7.3) (M-1).
Start sha: a9aca9d30e27d67e0496de57bd82a3779a0f3451
Diff against the start snapshot: the complete diff (git diff against the start snapshot, plus the full contents of new files, plus the Codegraph context block) is saved in the file .dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/diffs/T7-r2-2.diff; Read that file first. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-821.
Delta diff from the previous reviewed tree (empty on the first review): saved in .dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/diffs/T7-r2-2.delta.diff (Read it)
Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B1 ac=T7.AC5 at=.dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/t7-test.log:9 anchor="`make lint` and `make test` pass, or each remaining failure is shown to fail identically on a clean copy of `origin/integration`" chk=amiss=y,false=n,harm=n,constraint=n family=m1-gate-evidence fix=either show one full make test green in a clone with the change saved in a commit and the environment faults removed, or show the 49 clone failures failing identically in a clone of clean origin/integration made the same way, alongside the existing t6-test.log pass of the one test covers="each remaining failure is shown to fail identically on a clean copy of `origin/integration`" first=A1 origin=late: no tree shows a green make test; the 49 clone failures are not shown identical on a clean copy. Parent Read-back: the AC clause is byte-present in plan line 129; the reviewer's own request names the evidence that closes it.
Saved-probe re-check hit locations (may be empty): (empty)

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
