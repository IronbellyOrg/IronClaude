e469f038dabc789081c6d4a56be7ec9fe70a7b5f
Review one task for spec compliance.

Task brief: (Task 5 text and AC ids follow)

## Task 5: Add the world builders, the three oracles and the evidence hook to `tests/lifecycle/conftest.py`

Covers: REQ-1271005, REQ-1271006

Depends on: Task 4

Extend `tests/lifecycle/conftest.py` (about 60 more lines) and add three fixture self-checks to `tests/lifecycle/test_launch_paths.py`. Design sections 4.4 and 7.3 are the specification.

`World` is a frozen dataclass: `run_current` (a tuple of ordinal replies for `orchestration run-current`, default the no-binding reply), `run_list` (rows, or one raw reply for the unreadable cases; default the legacy row only), `ledger_runs` (tuple of `LedgerRun(id, tied=True, outside_scope=False)`), `ledger_present` (write `state/run-ledger.json` or leave it absent), `asks` (tuple of `AskSpec(name, where="own|sibling|foreign|lookalike", question)`), `seeded_asks` (ask-ledger rows to seed, such as a pending row with `run_id` of another Run), `shims` (default one `ShimSpec("head", "bin")`; row R7 puts `ShimSpec("old", "bin-old")` first) and `src` (the selected tree). Fixed names: Run ids `P` = `run_0123456789ab`, `Q` = `run_ffffffffffff`, `X` = `run_111111111111`; the host legacy row id is `run_legacy_local`; default `run-list` is `[LEGACY_ROW, P with objective "COORD-IronClaude: relay", X with objective "COORD-Other: relay"]`, built with `orca_row` and `LEGACY_ROW` imported from `tests.asks.test_run_discovery` (`tests/asks/test_run_discovery.py:319`, `:334`; import only those two names).

Builders: `transcript(where, question)` writes one `assistant` record whose text holds a `DECISION NEEDED:` line into `home/.claude/projects/<key>/<session>.jsonl`, with `key = re.sub(r"[^A-Za-z0-9]", "-", str(path.resolve()))` (`src/superclaude/cli/asks/relay.py:100-101`; the sweep reads the same folder at `src/superclaude/cli/sweep/probes.py:2317-2318`), the record shape copied inline from `tests/paid/test_harness.py:164-170` (that module is skipped as a whole, so it cannot be imported), and a timestamp five minutes before now (the sweep reads the real clock inside a 6 hour window, `sweep/commands.py:39` and `:527`). `run_ledger(...)` writes `{"version": 1, "generated_at": <now>, "orca": {...}, "counts": compute_counts(runs), "runs": [{"id", "source", "reasons", optionally "live_worktree_ids"}]}`; `compute_counts` is imported from `superclaude.cli.sweep.ledger` (`ledger.py:153`) and the shape follows `tests/sweep/test_ledger_input.py:83-103` (reuse the shape, not the function, because that helper needs pytest's `monkeypatch`). `worker_rows(ledger_runs)` gives each counted ledger Run one `worker-list` row with the keys `dispatchId`, `taskId`, `runId`, `dispatchStatus` and `resource.worktreeId` set to `<uuid>::<checkout path>` (`probes.py:563-567`; row keys as `tests/sweep/test_ledger_input.py:40-46`), so the tie rule keeps the Run (`probes.py:1496`, `1514-1525`). `worktree_ps(...)` lists the checkout and its siblings from the envelope of `tests/sweep/fixtures/captured-worktree-ps.json`. The no-binding reply is the `stdout` field of `tests/sweep/fixtures/captured-run-current.json` verbatim; the bound reply has no capture, so it is synthesized (one text holding exactly one Run id, the rule of `probes.py:336-345`) and labelled synthesized in the fixture. Sweep replies are the captured envelopes of `tests/sweep/fixtures/` (`captured-worker-list.json`, `captured-task-list.json`, `captured-worktree-ps.json`) with their row lists replaced; those files are read in place and never edited.

Oracles, written once and used by every row; they check meaning, never full sentences. DELIVER: `--check` exits 0 with empty stdout; `--send` exits 0 with JSON `scan == "complete"`, `relayed` equal to the expected ask ids and `failed == []`; the launcher's `sweep-result` lists the expected ids in `ask_ids` before delivery is asserted (so a broken join cannot pass as idle); exactly one `orchestration send --to run:<P> --type status --subject "Ask relay" ...` per relayed ask whose body first line is `[ASK-RELAY] <ask_id>` (`relay.py:264`); the ledger row has `delivery == "delivered"` (`store.py:194`). STOP(kind): `--check` exits 0 with empty stdout and non-empty stderr (`src/superclaude/cli/asks/commands.py:94-96`); `--send` exits 1 with JSON `{"scan": "failed", "relayed": [], "failed": [], "skipped": [], "reason": ...}` (`commands.py:97-99`); for `missing` the reason holds `COORD-IronClaude` and `pass --run <id> to choose the Run`, for `ambiguous` it holds the count, both ids in producer order and `pass --run <id> to choose one` (`relay.py:249-258`); never `no single Run to send to`; no `sweep run` receipt and no send; both ledgers byte-identical or absent, with no lock sidecar. IDLE: `--check` exits 1 (`relay.py:340`); `--send` exits 0 with `scan == "complete"` and `relayed == []`; no new send. Every case asserts the receipt holds no `rejected` line, even when production fails open and returns 0: `Row` teardown runs this check for every case, so it also covers R6, R7 and L1 to L3, which use no shared oracle; every failure message starts with the row id and `Row.explain()`.

Evidence hook: when the environment variable `LIFECYCLE_EVIDENCE_DIR` is set, teardown copies `receipts/` and each `Proc`'s argv, exit code, stdout and stderr into `<dir>/<test node id>/`; without the variable nothing is copied.

The three self-checks: `test_teardown_fails_a_rejected_receipt_line` (calls `Row.check_receipts()` on a receipt holding one `rejected` line and expects its assertion error to name the row id, even when the child exit code was 0), `test_run_ledger_fixture_is_readable_by_the_sweep` (`ledger.read_ledger` returns a dict, not None, for the written ledger) and `test_oracles_name_the_row_when_they_fail` (a deliberately wrong expectation fails with the row id in the message).

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_launch_paths.py -k "ledger_fixture or oracles_name"` passes; the written ledger is accepted by `read_ledger` (`src/superclaude/cli/sweep/ledger.py:411`), and `ledger_entry_in_scope` (`src/superclaude/cli/sweep/scope.py:123-134`) keeps a Run whose worktree ids lie in scope and drops one whose ids all lie outside.
- The no-binding reply served by the fake equals `captured-run-current.json` `stdout` byte for byte, and the synthesized bound reply is labelled so in the code and parses as exactly one Run id under the `probes.py:336-345` rule.
- `uv run pytest tests/lifecycle/test_launch_paths.py -k rejected_receipt_line` passes: `Row.check_receipts()` on a receipt holding one `rejected` line raises an assertion error that names the row id, even when the child exit code was 0, and the fixture teardown calls the same method for every case.
- Setting `LIFECYCLE_EVIDENCE_DIR` produces one folder per test node holding the receipt and the process outputs; leaving it unset copies nothing.
- `tests/asks/test_run_discovery.py` is imported only for `orca_row` and `LEGACY_ROW`: pytest collects no extra test from `tests/lifecycle/`, and `git diff --stat -- tests/asks tests/sweep tests/paid src` is empty.
- `uv run ruff check tests/lifecycle` is clean.

AC ids:
T5.AC1 = `uv run pytest tests/lifecycle/test_launch_paths.py -k "ledger_fixture or oracles_name"` passes; the written ledger is accepted by `read_ledger` (`src/superclaude/cli/sweep/ledger.py:411`), and `ledger_entry_in_scope` (`src/superclaude/cli/sweep/scope.py:123-134`) keeps a Run whose worktree ids lie in scope and drops one whose ids all lie outside.
T5.AC2 = The no-binding reply served by the fake equals `captured-run-current.json` `stdout` byte for byte, and the synthesized bound reply is labelled so in the code and parses as exactly one Run id under the `probes.py:336-345` rule.
T5.AC3 = `uv run pytest tests/lifecycle/test_launch_paths.py -k rejected_receipt_line` passes: `Row.check_receipts()` on a receipt holding one `rejected` line raises an assertion error that names the row id, even when the child exit code was 0, and the fixture teardown calls the same method for every case.
T5.AC4 = Setting `LIFECYCLE_EVIDENCE_DIR` produces one folder per test node holding the receipt and the process outputs; leaving it unset copies nothing.
T5.AC5 = `tests/asks/test_run_discovery.py` is imported only for `orca_row` and `LEGACY_ROW`: pytest collects no extra test from `tests/lifecycle/`, and `git diff --stat -- tests/asks tests/sweep tests/paid src` is empty.
T5.AC6 = `uv run ruff check tests/lifecycle` is clean.
Global constraints: ## Constraints

- Production code is read-only: change nothing under `src/`. Do not edit `tests/asks/`, `tests/sweep/`, `tests/paid/`, `pyproject.toml`, `.github/` or anything under `.claude/`. Reuse existing helpers by import and captured fixtures by reading them in place.
- Issue 1263 is already fixed (PR 1274, merge commit `f4aa02101`). No new test carries `xfail`, `skip`, `skipif`, `importorskip` or a 1263 mark; the zero- and several-Run rows are plain assertions that pass at HEAD and are red on code from before that fix. The issue text that asks for marked expected failures is superseded by this fact.
- `tests/lifecycle/fake_orca.py` and `tests/lifecycle/launch_superclaude.py` use only the standard library and run on Python 3.10 (the CI version; ruff targets py310 with line length 88). Add no pytest marker (`--strict-markers` is on). Run Python through `uv run`; never use `python -m` or bare `pip`.
- The tests never touch a real Orca, a model session or the network. Every child gets an environment built from scratch, with every write destination under the case's `tmp_path`; no write may land outside it. The selected source tree (`LIFECYCLE_SUPERCLAUDE_SRC`: the real `src/` at HEAD, or an eval tree under the runner's scratch folder) and the Python interpreter are read-only inputs and may lie outside `tmp_path`; `-B` and `PYTHONDONTWRITEBYTECODE=1` keep them unwritten.
- Build order: the eval runner (Task 7) is built right after the first delivery row so that eval point E2 can run early. The logs of eval points E1, E2 and E3 are written under `./artifacts/` by the tasks that reach them and are pasted into the eval report by Task 13.
- Stop rule: if the Task 6 spike cannot make a real sweep child surface the fixture ask (after adding the captured worker-show and tab-map recipes), stop and end the message with a `DECISION NEEDED:` line; never fall back to an in-process stand-in.
- The real-host step is read-only: run only the five commands of Task 12; never run `superclaude asks relay` or `superclaude sweep run` against the host.
- Make no commit and open no pull request as part of this plan. Never print or record a token, password, key or credential; name the file that holds one instead.
- Size: about 570 test and helper lines and about 940 lines in all, about 14 hours (13 to 16); the issue's under-250-lines estimate does not hold. No row is cut to meet an estimate; if the owner holds 15 hours, the cut order is the three ledger cases of Task 11, then row R7 as a document-only limit, then the idle half of R1.
- `tests/lifecycle/test_jobs.py` (about 25 lines) is one file the design did not list; it holds the reader's definition checks.
Start sha: e469f038dabc789081c6d4a56be7ec9fe70a7b5f
Diff against the start snapshot: The diff is saved in full at /tmp/impl-1271/T5-diff.txt (tracked files as `git diff e469f038dabc789081c6d4a56be7ec9fe70a7b5f`, new files as full contents); Read it completely before judging.

Codegraph context: index_state=fresh access=mcp checked_at=2026-12-11T18:16:51Z worktree_root=~/workspaces/worktrees/IronClaude/issue-1271 projectPath=~/workspaces/worktrees/IronClaude/issue-1271
Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: see the note at the end of the diff file.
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
