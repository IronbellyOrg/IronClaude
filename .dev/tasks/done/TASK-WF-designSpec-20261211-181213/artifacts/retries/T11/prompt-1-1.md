e1aa9fe971544558df5da31d4bd69a572442122e
Review one task for spec compliance.

Task brief: (Task 11 text and AC ids follow)

## Task 11: Add the bound-then-binding-lost ledger cases and run eval point E3 and the suite gate

Covers: REQ-1271005

Depends on: Task 9, Task 10

Add `test_bound_then_binding_lost[zero, several, pruned_empty]` to `tests/lifecycle/test_launch_paths.py` (design sections 5 and 6, phase P4). This is the only way the Run-ledger shapes reach the unmodified command: with a bound Run the relay starts `sweep run` with no `--run` (`src/superclaude/cli/asks/commands.py:55`, `:100`), and if the sweep child's own first `run-current` call fails, the child reads the Run ledger (`src/superclaude/cli/sweep/commands.py:553-566`; a first Orca call that exits non-zero is "unavailable", `src/superclaude/cli/sweep/probes.py:472-475`, and `bind_run` raises, `probes.py:485-488`). World for each parameter: `run_current = (bound reply for P, a reply with exit code 3)`; `ASK_OWN` pending; one `--send` of the prompt command per case (one command per ordinal-scripted case, because the fake's counters are reset before each command). The ledger per parameter: `zero` has no Runs; `several` has `P` and `Q`, both tied by in-scope `worker-list` rows; `pruned_empty` has one Run whose `live_worktree_ids` all lie outside the sweep scope (`src/superclaude/cli/sweep/scope.py:123-134`). Expected for all three: exit 1, `failed[0].reason == "no single Run to send to"`, no send, and the receipt shows two `run-current` calls with the second non-zero and holds no `rejected` line (each world configures a reply for every Orca read the sweep child makes, so a rejected exit 97 cannot pass as the expected failure).

The "one" shape (the ledger names only `Q`, tied) is run once on HEAD, not asserted, and its result written to `./artifacts/e3-one-shape.md` as an observation for issue 1272: a lost binding falls back to a ledger Run that can differ from the bound one (trail `commands.py:55` and `:100`, `relay.py:51`, `sweep/commands.py:553-566`, `relay.py:135-139` and `:367-381`, `store.py:128-129`).

Eval point E3: run `test_bound_then_binding_lost` three times on HEAD with `LIFECYCLE_EVIDENCE_DIR` set and write the verdicts to `./artifacts/e3-ledger-cases.log`.

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_launch_paths.py -k binding_lost` passes at HEAD three runs in a row, and `./artifacts/e3-ledger-cases.log` and `./artifacts/e3-one-shape.md` exist.
- The ledger shapes zero, several and pruned-empty are exercised through `relay.single_run` (`src/superclaude/cli/asks/relay.py:135-139`) and `relay.send` (`relay.py:367-374`) unmodified, and the tie rule keeps the `several` Runs (`probes.py:1496`, `1514-1525`).
- `uv run pytest tests/lifecycle tests/asks tests/sweep tests/paid` passes with no failure and with the same number of skipped tests as the P0 baseline of `./artifacts/suite-counts-p0.log` (only the existing paid-test skips, no expected failures); the counts are written to `./artifacts/suite-counts.log`.
- Phase checkpoint: `tests/lifecycle/test_launch_paths.py` holds the 16 matrix case ids (the control, R1 to R7 with their parameters, the two producer cases, and the three ledger cases) plus the layout, environment, spike, fixture and oracle self-checks, and `rg -n -e xfail -e 'pytest\.skip' -e 'mark\.skip' -e skipif -e importorskip -e 1263 tests/lifecycle` prints nothing.

AC ids:
T11.AC1 = `uv run pytest tests/lifecycle/test_launch_paths.py -k binding_lost` passes at HEAD three runs in a row, and `./artifacts/e3-ledger-cases.log` and `./artifacts/e3-one-shape.md` exist.
T11.AC2 = The ledger shapes zero, several and pruned-empty are exercised through `relay.single_run` (`src/superclaude/cli/asks/relay.py:135-139`) and `relay.send` (`relay.py:367-374`) unmodified, and the tie rule keeps the `several` Runs (`probes.py:1496`, `1514-1525`).
T11.AC3 = `uv run pytest tests/lifecycle tests/asks tests/sweep tests/paid` passes with no failure and with the same number of skipped tests as the P0 baseline of `./artifacts/suite-counts-p0.log` (only the existing paid-test skips, no expected failures); the counts are written to `./artifacts/suite-counts.log`.
T11.AC4 = Phase checkpoint: `tests/lifecycle/test_launch_paths.py` holds the 16 matrix case ids (the control, R1 to R7 with their parameters, the two producer cases, and the three ledger cases) plus the layout, environment, spike, fixture and oracle self-checks, and `rg -n -e xfail -e 'pytest\.skip' -e 'mark\.skip' -e skipif -e importorskip -e 1263 tests/lifecycle` prints nothing.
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
Start sha: e1aa9fe971544558df5da31d4bd69a572442122e
Diff against the start snapshot: The diff is saved in full at /tmp/impl-1271/T11-diff.txt (tracked files as `git diff e1aa9fe971544558df5da31d4bd69a572442122e`, new files as full contents); Read it completely before judging.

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
