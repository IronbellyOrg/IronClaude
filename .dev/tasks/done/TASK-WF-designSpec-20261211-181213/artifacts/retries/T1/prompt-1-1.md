2fe49c4f79e539b58e88e3718822a986e667cbaf
Review one task for spec compliance.

Task brief: (Task 1 text and AC ids follow)

## Task 1: Create the job reader `tests/lifecycle/jobs.py` and its checks

Covers: REQ-1271001

Before creating any file, record the baseline of the existing suites: run `uv run pytest tests/asks tests/sweep tests/paid` once and write its passed and skipped counts to `./artifacts/suite-counts-p0.log` (source phase P0).

Create `tests/lifecycle/__init__.py` (empty: `tests/__init__.py`, `tests/asks/__init__.py` and `tests/sweep/__init__.py` exist, and a package marker makes `from tests.asks.test_run_discovery import orca_row, LEGACY_ROW` resolve in later tasks), `tests/lifecycle/jobs.py` and `tests/lifecycle/test_jobs.py` (design sections 4.1 and 9).

`jobs.py` is about 25 lines and imports no pytest, because the eval runner of Task 7 imports it. It holds a frozen dataclass `LaunchedJob(name, precheck, prompt_command)` and `job_from_net_source(src_root)`. The function reads `<src_root>/superclaude/cli/asks/net.py`, parses it with `ast`, takes the module-level assignments to `PRECHECK` and `PROMPT` and evaluates them with `ast.literal_eval`; the two adjacent string literals of `PROMPT` (`src/superclaude/cli/asks/net.py:22-25`) are one constant after parsing and nothing is executed. The prompt command is the single match of `re.findall(r"Run: (superclaude [^.]+)\.", PROMPT)`; zero matches or more than one raise an error. A module constant `ASK_RELAY = job_from_net_source(<tree>)` uses the tree named by the environment variable `LIFECYCLE_SUPERCLAUDE_SRC` when set, else `Path(__file__).resolve().parents[2] / "src"`. This is the only place a shipped command string enters the tests, so an eval tree is judged by its own strings.

`test_jobs.py` holds the definition checks: for the default tree `ASK_RELAY.precheck == net.PRECHECK` and `ASK_RELAY.prompt_command` occurs inside `net.PROMPT` (this guards the reader); both start with `superclaude asks relay` and contain no `--run`; a temporary `net.py` whose prompt holds zero, or two, `Run: superclaude ...` sentences makes `job_from_net_source` raise.

Acceptance criteria:
- `./artifacts/suite-counts-p0.log` holds the passed and skipped counts of `tests/asks tests/sweep tests/paid` taken before any file of this plan was created.
- `uv run pytest tests/lifecycle/test_jobs.py` passes; for the default tree `ASK_RELAY.precheck` is `superclaude asks relay --check` and `ASK_RELAY.prompt_command` is `superclaude asks relay --send`, equal to `net.PRECHECK` and found in `net.PROMPT`.
- The zero-match and two-match temporary sources each raise instead of guessing; the check fails if the reader silently takes the first match.
- `grep -n 'asks relay' tests/lifecycle/*.py` shows only prefix assertions and no retyped command used as an input.
- `jobs.py` imports no pytest and passes `uv run ruff check tests/lifecycle`.
- `src/superclaude/cli/asks/net.py` is unchanged, so its other consumers keep working: `net.install_net` and `net.create_args` (`net.py:31`, `net.py:77`) and the install test that pins the precheck string (`tests/asks/test_asks.py:460`).

AC ids:
T1.AC1 = `./artifacts/suite-counts-p0.log` holds the passed and skipped counts of `tests/asks tests/sweep tests/paid` taken before any file of this plan was created.
T1.AC2 = `uv run pytest tests/lifecycle/test_jobs.py` passes; for the default tree `ASK_RELAY.precheck` is `superclaude asks relay --check` and `ASK_RELAY.prompt_command` is `superclaude asks relay --send`, equal to `net.PRECHECK` and found in `net.PROMPT`.
T1.AC3 = The zero-match and two-match temporary sources each raise instead of guessing; the check fails if the reader silently takes the first match.
T1.AC4 = `grep -n 'asks relay' tests/lifecycle/*.py` shows only prefix assertions and no retyped command used as an input.
T1.AC5 = `jobs.py` imports no pytest and passes `uv run ruff check tests/lifecycle`.
T1.AC6 = `src/superclaude/cli/asks/net.py` is unchanged, so its other consumers keep working: `net.install_net` and `net.create_args` (`net.py:31`, `net.py:77`) and the install test that pins the precheck string (`tests/asks/test_asks.py:460`).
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
Start sha: 2fe49c4f79e539b58e88e3718822a986e667cbaf
Diff against the start snapshot: The diff is saved in full at /tmp/impl-1271/T1-diff.txt (tracked files as `git diff 2fe49c4f79e539b58e88e3718822a986e667cbaf`, new files as full contents); Read it completely before judging.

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
