564e150614158b5d89eb77e64c9e6ea5fd352c79
Review one task for spec compliance.

Task brief: ## Task 2: Use the shared read in the coordinator Run lookups

Depends on: Task 1

Covers: REQ-1735001, REQ-1735002, REQ-1735003, REQ-1735004

In `src/superclaude/cli/asks/relay.py`, `discover_project_run` reads with `read_run_list(read_runner, ready=...)` and turns `RunListError` into `unreadable`; its `ready` lets a second or later page start only while the pages so far took under `RUN_PAGES_WINDOW_S = 10`, a new constant in `relay.py`, so the worst-case lookup grows by 10 s (F2). Replace `project_run_from_reply(code, out, name)` with `project_run_from_rows(rows, name)`, which keeps the matching rules (legacy-row skip, malformed row or id is `unreadable`, zero is `missing`, two or more is `ambiguous`). In `src/superclaude/cli/coord_watch/target.py`, `find_coordinator_run` uses the same two functions and passes `ready` so that no further page starts with less than the Orca timeout left; `NO_TIME` comes from `engine/orca.py` and stays importable from `target`, because `src/superclaude/cli/sweep/inbox_source.py` compares it.

Allow exactly the new argv: `ASK_READ_ORCA` in `src/superclaude/cli/asks/policy.py` and `WATCH_READ_ORCA` in `src/superclaude/cli/coord_watch/policy.py` take the templates and placeholders of `RUN_LIST`. The combined policies `WATCH_ORCA` (same file) and `ASK_ORCA` in `src/superclaude/cli/asks/module.py` must merge the `<cursor>` placeholder into their placeholders, or the second page is refused.

Dependents that must keep working: `asks/commands.py` (`_resolve_run`), `coord_standing/owned.py` (`discover_project_run`), `asks/module.py` and `coord_watch/module.py` (`find_coordinator_run`), `sweep/inbox_source.py` (`_coordinator_run`), all under `src/superclaude/cli/`.

Acceptance criteria:
- With the coordinator Run on the second page: `discover_project_run`, `find_coordinator_run` and `AsksRelayModule.process` all return that Run id, so missed worker questions are passed on to it (tests in `tests/asks/test_run_discovery.py`, `tests/coord_watch/test_target.py`, `tests/asks/test_module_relay.py`).
- A second page that cannot be read gives `unreadable`, never `missing`, in both lookups; two matching Runs on different pages give `ambiguous`; running out of time before page two gives `unreadable` with `NO_TIME`.
- In `tests/asks/test_run_discovery.py`, a slow first page (10 s or more) with a `nextCursor` gives `unreadable` with no second call, and `test_the_worst_case_lookup_leaves_the_sweep_a_usable_budget` adds `relay.RUN_PAGES_WINDOW_S` to its worst case (F2).
- `WATCH_ORCA` and `ASK_ORCA` accept the argv with a cursor, and all four policies reject the old bare `run-list --json` argv.
- The tests that spell the old argv or the removed function are updated and pass: `tests/engine` (`test_allowlist_asks.py`, `test_allowlist_watch.py`, `test_allowlist_isolation.py`, `test_zero_invocation.py`, `test_callsite_inventory.py`, `test_callsite_static.py`, `test_cli.py`), `tests/coord_watch`, `tests/sweep/test_inbox_source.py`, `tests/asks/test_run_discovery.py` and `tests/lifecycle/fake_orca.py`.
- Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:102

AC ids:
T2.AC1 = With the coordinator Run on the second page: `discover_project_run`, `find_coordinator_run` and `AsksRelayModule.process` all return that Run id, so missed worker questions are passed on to it (tests in `tests/asks/test_run_discovery.py`, `tests/coord_watch/test_target.py`, `tests/asks/test_module_relay.py`).
T2.AC2 = A second page that cannot be read gives `unreadable`, never `missing`, in both lookups; two matching Runs on different pages give `ambiguous`; running out of time before page two gives `unreadable` with `NO_TIME`.
T2.AC3 = In `tests/asks/test_run_discovery.py`, a slow first page (10 s or more) with a `nextCursor` gives `unreadable` with no second call, and `test_the_worst_case_lookup_leaves_the_sweep_a_usable_budget` adds `relay.RUN_PAGES_WINDOW_S` to its worst case (F2).
T2.AC4 = `WATCH_ORCA` and `ASK_ORCA` accept the argv with a cursor, and all four policies reject the old bare `run-list --json` argv.
T2.AC5 = The tests that spell the old argv or the removed function are updated and pass: `tests/engine` (`test_allowlist_asks.py`, `test_allowlist_watch.py`, `test_allowlist_isolation.py`, `test_zero_invocation.py`, `test_callsite_inventory.py`, `test_callsite_static.py`, `test_cli.py`), `tests/coord_watch`, `tests/sweep/test_inbox_source.py`, `tests/asks/test_run_discovery.py` and `tests/lifecycle/fake_orca.py`.
T2.AC6 = Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:102
Global constraints: - Coordinator direction of 2026-12-24, given with the request, word for word: "Keep the change small: one shared read of all pages of run-list (limit 100 plus nextCursor, with a bound on the pages), used by coord_watch/target.py (both engine modules look the Run up there), asks/relay.py, sweep/module.py and sweep/ledger.py; the policies allow exactly that argv."
- Coordinator direction, word for word: "Tests: the coordinator Run on the second page; a page that cannot be read is unreadable, never missing; two matching Runs on different pages are ambiguous."
- Coordinator direction, word for word: "One visible line when a module has been degraded for an hour or more. No new job, no model, no new setting."
- Coordinator direction, word for word: "Do not turn the old Orca automation ironclaude-ask-net back on."
- The pull request description (written at submit time) says how to see that the check works again after the checkout that cron runs is updated: `superclaude engine status --root <that checkout>` shows `asks` and `coord_watch` without `run_mismatch`.
- No Orca command is run against the real host by the tests; every Orca reply is faked.
- The test runs include `tests/coord_watch`, `tests/engine`, `tests/asks`, `tests/sweep`, `tests/run_ledger`, `tests/lifecycle` and `tests/cli`.
Start sha: 564e150614158b5d89eb77e64c9e6ea5fd352c79
Diff against the start snapshot: read the whole file /tmp/ic-1735-T2.diff (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1735)
Delta diff from the previous reviewed tree (empty on the first review): read the file /tmp/ic-1735-T2-delta.diff
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=tests/asks/test_module_relay.py:616 anchor="`AsksRelayModule.process` all return that Run id, so missed worker questions are passed on to it" chk=y,n,n,n family=vacuous-test fix=Give the second-page row an id the scan does not name and assert the send goes to it first=A1 origin=new: The test passes even when the lookup finds no Run, because the relay falls back to the scan's single Run, which is the same id.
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
