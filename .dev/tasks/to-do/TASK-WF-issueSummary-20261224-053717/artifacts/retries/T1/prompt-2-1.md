0c09e77ced9644c49666b0b3d54f75661249daf5
Review one task for spec compliance.

Task brief: ## Task 1: Add the shared paged `run-list` reader and its exact allowlist

In `src/superclaude/cli/engine/allowlist.py` add a `Policy` named `RUN_LIST` with exactly two templates: `orchestration run-list --json --limit 100` and the same followed by `--cursor <cursor>`. It imports `RUN_CURSOR_RE` and `RUN_PAGE_LIMIT` from `engine/orca.py` (F1).

In `src/superclaude/cli/engine/orca.py`, which never contains the word "allowlist" (F1), add `RUN_CURSOR_RE` (the same pattern as `CURSOR_RE` in `src/superclaude/cli/sweep/probes.py`; the engine may not import the sweep package), `RUN_PAGE_LIMIT = 100`, `MAX_RUN_PAGES = 20`, `NO_TIME = "not enough time left"`, the exception `RunListError` and `read_run_list(runner, ready=...)`. It builds the argv as a list literal (with the cursor added by `+=`), calls `runner` once per page, follows `result.nextCursor` until it is absent or null (R2:F4), and returns all rows of `result.runs`. A row whose string `id` was already returned by an earlier page is dropped. It raises `RunListError`, never returning a part list, when a reply has a non-zero exit, is not JSON, has no `ok` true or no `result.runs` list, when a cursor is a non-string other than null (R2:F4), repeats or does not match `RUN_CURSOR_RE`, when more than `MAX_RUN_PAGES` pages are needed, or when `ready()` is false before a second or later page. The error texts for a bad reply are the ones `project_run_from_reply` in `src/superclaude/cli/asks/relay.py` uses today. Errors raised by `runner` itself pass through unchanged.

Acceptance criteria:
- New `tests/engine/test_run_list.py`: one page, two pages (the second argv ends `--cursor <value>`), each bad-reply case on the first and on the second page, a repeated cursor, a cursor starting with `-`, a non-string cursor, a null `nextCursor` that ends the read (R2:F4), the page bound, `ready` false before page two, and a duplicate id across pages.
- The same file checks that every argv the reader sends passes `check(RUN_LIST, argv)`, that `--limit 200`, the bare `orchestration run-list --json` and an extra token are rejected, and that `RUN_CURSOR_RE == probes.CURSOR_RE`.
- `tests/engine/test_callsite_inventory.py` lists the new `runner` call in `engine/orca.py` under a `run_list` policy entry, and `uv run pytest tests/engine` passes.

AC ids:
T1.AC1 = New `tests/engine/test_run_list.py`: one page, two pages (the second argv ends `--cursor <value>`), each bad-reply case on the first and on the second page, a repeated cursor, a cursor starting with `-`, a non-string cursor, a null `nextCursor` that ends the read (R2:F4), the page bound, `ready` false before page two, and a duplicate id across pages.
T1.AC2 = The same file checks that every argv the reader sends passes `check(RUN_LIST, argv)`, that `--limit 200`, the bare `orchestration run-list --json` and an extra token are rejected, and that `RUN_CURSOR_RE == probes.CURSOR_RE`.
T1.AC3 = `tests/engine/test_callsite_inventory.py` lists the new `runner` call in `engine/orca.py` under a `run_list` policy entry, and `uv run pytest tests/engine` passes.
Explicit task instruction from the coordinator: treat an empty-string nextCursor as the last page.
Global constraints: - Coordinator direction of 2026-12-24, given with the request, word for word: "Keep the change small: one shared read of all pages of run-list (limit 100 plus nextCursor, with a bound on the pages), used by coord_watch/target.py (both engine modules look the Run up there), asks/relay.py, sweep/module.py and sweep/ledger.py; the policies allow exactly that argv."
- Coordinator direction, word for word: "Tests: the coordinator Run on the second page; a page that cannot be read is unreadable, never missing; two matching Runs on different pages are ambiguous."
- Coordinator direction, word for word: "One visible line when a module has been degraded for an hour or more. No new job, no model, no new setting."
- Coordinator direction, word for word: "Do not turn the old Orca automation ironclaude-ask-net back on."
- The pull request description (written at submit time) says how to see that the check works again after the checkout that cron runs is updated: `superclaude engine status --root <that checkout>` shows `asks` and `coord_watch` without `run_mismatch`.
- No Orca command is run against the real host by the tests; every Orca reply is faked.
- The test runs include `tests/coord_watch`, `tests/engine`, `tests/asks`, `tests/sweep`, `tests/run_ledger`, `tests/lifecycle` and `tests/cli`.
Start sha: 0c09e77ced9644c49666b0b3d54f75661249daf5
Diff against the start snapshot: read the whole file /tmp/ic-1735-T1.diff (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1735)
Delta diff from the previous reviewed tree (empty on the first review): read the file /tmp/ic-1735-T1-delta.diff
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/engine/orca.py:4 anchor=src/superclaude/cli/asks/relay.py:363 chk=n,y,n,n family=doc-ahead-of-code fix=Describe only what the function does now and reword the matching comment at src/superclaude/cli/engine/allowlist.py:112 first=A1 origin=new: The docstring says every lookup reads all pages here, but no lookup calls read_run_list yet; the comment at allowlist.py:112 is also not yet true.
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
