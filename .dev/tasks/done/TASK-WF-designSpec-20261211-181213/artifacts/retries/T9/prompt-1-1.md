2d1bd46c46858c3165dfd28d5df75b95de981828
Review one task for spec compliance.

Task brief: (Task 9 text and AC ids follow)

## Task 9: Add the unbound zero-Run, several-Run and unreadable-list cases to `tests/lifecycle/test_launch_paths.py`

Covers: REQ-1271004, REQ-1271005

Depends on: Task 8

Add four tests (design section 6; each runs the precheck and the prompt command, with `ASK_OWN` pending and the no-binding reply):

- R3 `test_unbound_without_project_run[ledger_absent, ledger_empty]`: `run-list` = legacy row + `X` only; the Run ledger absent in one parameter, and present with no Runs in the other. Expected STOP(missing), stricter than "names `--run`": the reason has the `COORD-IronClaude` no-match wording, there is no `sweep run` receipt, and the `--check` stderr is non-empty. Reason for the strictness: old code with an absent ledger also exits 1 with `--run` in its reason (`src/superclaude/cli/sweep/commands.py:553-559`).
- R5 `test_unbound_with_two_project_runs[order_pq, order_qp]`: `run-list` = legacy row + `P` + `Q` (both objective "COORD-IronClaude: ...") + the look-alike row with objective "COORD-IronClaude-tools"; two orders as two parameters; Run ledger as in R1. Expected STOP(ambiguous): count 2, both ids in producer order, the look-alike not counted (`src/superclaude/cli/asks/relay.py:180-190`, `:246-258`).
- P1 `test_unreadable_run_list`: `run-list` is a reply with exit code 7. Expected STOP with the cause "`orchestration run-list` exited 7" (`relay.py:216-217`).
- P2 `test_match_then_malformed_row`: `run-list` = a valid project row for `P` followed by a non-object row (the number 3). Expected STOP with "returned a malformed Run row" (`relay.py:229-234`), even though a match came first.

Acceptance criteria:
- `uv run pytest tests/lifecycle/test_launch_paths.py -k "without_project_run or two_project_runs or unreadable or malformed"` passes at HEAD, three runs in a row.
- The zero-Run and several-Run cases are plain assertions: `rg -n -e xfail -e 'pytest\.skip' -e 'mark\.skip' -e skipif -e importorskip -e 1263 tests/lifecycle` prints nothing, and each STOP case shows no `sweep run` receipt and no send.
- In every STOP case both ledgers are byte-identical to their starting state or absent, with no lock sidecar, because no ledger code runs before the stop (`src/superclaude/cli/asks/commands.py:92-99`).
- The cases consume `relay.discover_project_run` (`relay.py:193-258`) through the unmodified `relay_command` (`commands.py:82`), and the legacy row `run_legacy_local` is present in every `run-list` reply (shape of `orca_row`, `tests/asks/test_run_discovery.py:319-336`).

AC ids:
T9.AC1 = `uv run pytest tests/lifecycle/test_launch_paths.py -k "without_project_run or two_project_runs or unreadable or malformed"` passes at HEAD, three runs in a row.
T9.AC2 = The zero-Run and several-Run cases are plain assertions: `rg -n -e xfail -e 'pytest\.skip' -e 'mark\.skip' -e skipif -e importorskip -e 1263 tests/lifecycle` prints nothing, and each STOP case shows no `sweep run` receipt and no send.
T9.AC3 = In every STOP case both ledgers are byte-identical to their starting state or absent, with no lock sidecar, because no ledger code runs before the stop (`src/superclaude/cli/asks/commands.py:92-99`).
T9.AC4 = The cases consume `relay.discover_project_run` (`relay.py:193-258`) through the unmodified `relay_command` (`commands.py:82`), and the legacy row `run_legacy_local` is present in every `run-list` reply (shape of `orca_row`, `tests/asks/test_run_discovery.py:319-336`).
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
Start sha: 2d1bd46c46858c3165dfd28d5df75b95de981828
Diff against the start snapshot: The diff is saved in full at /tmp/impl-1271/T9-diff.txt (tracked files as `git diff 2d1bd46c46858c3165dfd28d5df75b95de981828`, new files as full contents); Read it completely before judging.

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
