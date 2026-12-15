ada216daac6f92597b03598d849b8b3aed3b4f6b
Review one task for spec compliance.

Task brief: (Task 14 text and AC ids follow)

## Task 14: Write `docs/developer-guide/lifecycle-matrix.md`

Covers: REQ-1271002

Depends on: Task 13

Create `docs/developer-guide/lifecycle-matrix.md` (about 90 lines; plain English, in the style of the sibling page `docs/developer-guide/orchestration-cli-internals.md`). Design section 9, phase P7 is the specification. Follow the decision line of Task 13: if the matrix is adopted, write the page as below; if a competitor is adopted, the page maps the seven rows to that competitor's checks and says which rows it does not cover; if the outcome is NO ADOPTION, do not run Tasks 14 and 15 and record that in eval.md (the source names a shipped document only for the matrix and competitor outcomes). Content:

- The table of the cases of design section 6: for the control and each of the seven rows (fresh session, restart, unbound, one Run, several Runs, several projects, installed copy older than source) the test id, the input, the expected result and the stated limit, in the same words the tests use. Add the producer-backed cases and the three bound-then-binding-lost cases.
- A case-to-acceptance crosswalk table: each of the seven acceptance criteria of the issue named by what it asks in words and mapped to the cases and the eval report that meet it (no ID strings are needed in the page).
- An inventory line: ask-relay is the only recurring job covered, and the page makes no claim about any other job.
- The statement that the Run-ledger shapes (zero, one, several, pruned-empty) reach the unmodified command only through the bound-then-binding-lost path, and that "no single Run to send to" is therefore described only there; do not copy the sentence of `docs/developer-guide/orchestration-cli-internals.md:50` and do not describe the old unbound failure as current.
- The limits: restart means a new process pair over persisted files, not an Orca restart; row R7 proves only which `superclaude` `PATH` picks, not a package upgrade or `superclaude install`; how Orca's precheck runner executes the command string is not verified (`src/superclaude/cli/asks/net.py:46-47`); the environment shape (`ORCA_CLI_COMMAND` unset, `orca-ide` versus `orca`, `superclaude` missing from `PATH`) and the launch directory are handed to issue 1272; the real-host observation shows read-only lookup compatibility only.
- Isolation guarantees (environment from scratch, everything under `tmp_path`), the measured runtime of the module from `.dev/issues/1271/eval.md`, the per-process time limit of 20 seconds (raised to 30 seconds only if CI shows timeouts, with a note on the page), and how to run it: `uv run pytest tests/lifecycle`, with `LIFECYCLE_SUPERCLAUDE_SRC` and `LIFECYCLE_EVIDENCE_DIR` explained. If the eval showed the foreign-transcript check misses a defect in the relay's own project filter (mutant M1), say that the filter is pinned in-process at `tests/asks/test_asks.py:59`.

Acceptance criteria:
- `grep -c` finds all seven row names (fresh session, restart, unbound, one Run, several Runs, several projects, installed copy older than source) in the page, each mapped to a test id that exists in the adopted option's test file (`tests/lifecycle/test_launch_paths.py` when the matrix is adopted) or marked as not covered by it.
- The text "no single Run to send to" appears only inside the bound-then-binding-lost description, and the page names ask-relay as the only recurring job covered without implying coverage of any other.
- Every limit listed above is present, and the page states that no test carries an expected-failure mark.
- The page lies under `docs/` (outside ruff) and contains no absolute path, host name, user name or credential.

AC ids:
T14.AC1 = `grep -c` finds all seven row names (fresh session, restart, unbound, one Run, several Runs, several projects, installed copy older than source) in the page, each mapped to a test id that exists in the adopted option's test file (`tests/lifecycle/test_launch_paths.py` when the matrix is adopted) or marked as not covered by it.
T14.AC2 = The text "no single Run to send to" appears only inside the bound-then-binding-lost description, and the page names ask-relay as the only recurring job covered without implying coverage of any other.
T14.AC3 = Every limit listed above is present, and the page states that no test carries an expected-failure mark.
T14.AC4 = The page lies under `docs/` (outside ruff) and contains no absolute path, host name, user name or credential.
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
Start sha: ada216daac6f92597b03598d849b8b3aed3b4f6b
Diff against the start snapshot: The diff is saved in full at /tmp/impl-1271/T14-diff.txt (tracked files as `git diff ada216daac6f92597b03598d849b8b3aed3b4f6b`, new files as full contents); Read it completely before judging.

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
