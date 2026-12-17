7da990f2a324297b67b32d056e62d51ce4e1ca81
Review one task for spec compliance.

Task brief: (Task 12 text and AC ids follow)

## Task 12: Run the read-only real-host observation and create `.dev/issues/1271/eval.md` with its section

Covers: REQ-1271007

Depends on: Task 11

Create `.dev/issues/1271/eval.md` with the section skeleton (Eval points, Arms and cells, Results, Predictions versus observed, Decision, Deviations, Real-host read-only run) and fill only the real-host section now (design section 8). Run, once each, from the repository checkout, these five commands and no others: `${ORCA_CLI_COMMAND:-orca-ide} orchestration run-current`; `${ORCA_CLI_COMMAND:-orca-ide} orchestration run-list --json` (the same read as `src/superclaude/cli/asks/relay.py:209`); `git remote get-url origin` (the read at `relay.py:163`); `command -v superclaude`; `superclaude --version`. Never run `superclaude asks relay` or `superclaude sweep run` against the host: they publish under `<checkout>/.dev/sweeps/` and write ledgers.

Paste the outputs into the section, labelled "redacted transcript: command, exit code and non-sensitive text exact". Redact every home path (any `/home/<name>` prefix and `$HOME`) to `~`, user and host names to `<user>` and `<host>`, terminal handles `term_...` to `term_<redacted>`, and objective text beyond `COORD-<Repo>`; list the substitutions by category and keep Run ids (the shape is the evidence). Compare each real `run-list` row's key set with the keys of `orca_row` (`id`, `objective`, `coordinator_handle`, `consumer_generation`, `legacy`, `created_at`, `updated_at`; `tests/asks/test_run_discovery.py:319-331`) and record a match or a mismatch. A new key, a new `objective` form or another legacy-like row is saved, redacted, as `tests/lifecycle/fixtures/captured-run-list.json`; the fake then serves it as an added row beside each case's own rows in the `run-list` reply of rows R3 to R5, keeping those cases' own Run ids and counts (a captured row never replaces a row Task 9 fixes), and the matrix cases that use it are re-run; with no difference no fixture is added. If the host is bound, its redacted `run-current` text replaces the synthesized bound reply. If the host Orca CLI is unreachable from this session, record the gate as BLOCKED (adoption incomplete), never as skipped. Commands 4 and 5 are the only host evidence for row R7.

Acceptance criteria:
- The real-host section holds the five command blocks with the date, the exit codes and the Orca executable path used, the label above, the list of substitutions, and a recorded match or mismatch with `orca_row`.
- `rg -n -e '/home/' -e "$HOME" -e 'term_[0-9a-f]' -e "$USER" .dev/issues/1271/eval.md` prints nothing before the file is saved as final (the source's `/home/` scan, plus the current home for hosts where it is not under `/home/`).
- No send, bind or write happened on the host: `git status --short` shows no new file under `.dev/sweeps/` and no ledger file outside the repository changed because of this task.
- If `tests/lifecycle/fixtures/captured-run-list.json` was added, `uv run pytest tests/lifecycle` still passes at HEAD and the fixture holds no real handle, path or user name.

AC ids:
T12.AC1 = The real-host section holds the five command blocks with the date, the exit codes and the Orca executable path used, the label above, the list of substitutions, and a recorded match or mismatch with `orca_row`.
T12.AC2 = `rg -n -e '/home/' -e "$HOME" -e 'term_[0-9a-f]' -e "$USER" .dev/issues/1271/eval.md` prints nothing before the file is saved as final (the source's `/home/` scan, plus the current home for hosts where it is not under `/home/`).
T12.AC3 = No send, bind or write happened on the host: `git status --short` shows no new file under `.dev/sweeps/` and no ledger file outside the repository changed because of this task.
T12.AC4 = If `tests/lifecycle/fixtures/captured-run-list.json` was added, `uv run pytest tests/lifecycle` still passes at HEAD and the fixture holds no real handle, path or user name.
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
Start sha: 7da990f2a324297b67b32d056e62d51ce4e1ca81
Diff against the start snapshot: The diff is saved in full at /tmp/impl-1271/T12-diff.txt (tracked files as `git diff 7da990f2a324297b67b32d056e62d51ce4e1ca81`, new files as full contents); Read it completely before judging.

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
