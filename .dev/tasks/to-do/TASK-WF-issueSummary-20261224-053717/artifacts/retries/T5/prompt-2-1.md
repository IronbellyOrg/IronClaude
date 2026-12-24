40b9012416b00c4fe76450187d137972e4e5a515
Review one task for spec compliance.

Task brief: ## Task 5: Update the engine and Run ledger documents

Depends on: Task 3, Task 4

In `docs/developer-guide/sweep-engine.md`, update the argv rows for the ask module, change watcher and `sweep ledger` (paged `run-list --json --limit 100 [--cursor <c>]`, at most 20 pages, an unreadable page is `unreadable`), and add `degraded_since` and the `WARNING:` line where the state record and `engine status` are described. In `docs/user-guide/run-ledger.md`, say that the build reads every page of `run-list`, so it now makes one `task-list` call for every Run on the host. In `docs/developer-guide/sweep-engine-runbook.md`, change the stage-two check (near line 103) to `run-list --json --limit 100`, following `nextCursor` (R2:F5).

Acceptance criteria:
- No line of the three documents (R2:F5) still shows the bare `run-list --json` argv as what these readers send or what a person runs.
- `make lint` and `make verify-sync` pass.

AC ids:
T5.AC1 = No line of the three documents (R2:F5) still shows the bare `run-list --json` argv as what these readers send or what a person runs.
T5.AC2 = `make lint` and `make verify-sync` pass.
Global constraints: - Coordinator direction of 2026-12-24, given with the request, word for word: "Keep the change small: one shared read of all pages of run-list (limit 100 plus nextCursor, with a bound on the pages), used by coord_watch/target.py (both engine modules look the Run up there), asks/relay.py, sweep/module.py and sweep/ledger.py; the policies allow exactly that argv."
- Coordinator direction, word for word: "Tests: the coordinator Run on the second page; a page that cannot be read is unreadable, never missing; two matching Runs on different pages are ambiguous."
- Coordinator direction, word for word: "One visible line when a module has been degraded for an hour or more. No new job, no model, no new setting."
- Coordinator direction, word for word: "Do not turn the old Orca automation ironclaude-ask-net back on."
- The pull request description (written at submit time) says how to see that the check works again after the checkout that cron runs is updated: `superclaude engine status --root <that checkout>` shows `asks` and `coord_watch` without `run_mismatch`.
- No Orca command is run against the real host by the tests; every Orca reply is faked.
- The test runs include `tests/coord_watch`, `tests/engine`, `tests/asks`, `tests/sweep`, `tests/run_ledger`, `tests/lifecycle` and `tests/cli`.
Start sha: 40b9012416b00c4fe76450187d137972e4e5a515
Diff against the start snapshot: read the whole file /tmp/ic-1735-T5.diff (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1735)
Delta diff from the previous reviewed tree (empty on the first review): read the file /tmp/ic-1735-T5-delta.diff
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/developer-guide/sweep-engine.md:107 anchor=tests/engine/test_callsite_static.py:39 chk=n,y,n,n family=enforcement-claim fix=Change the last cell to say that no runtime check exists, that the static test covers the `worktree list`, `task-list` and `worker-list` arguments, and that `test_callsite_inventory.py` covers `run-list`, whose arguments are built in `engine/orca.py` first=A1 origin=new: The rewritten `sweep ledger` row lists the paged `run-list` arguments and still says the static test is the only check, which is false for `run-list`.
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
