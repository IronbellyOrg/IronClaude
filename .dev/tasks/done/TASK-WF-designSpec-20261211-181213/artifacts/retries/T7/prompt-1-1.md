1036692a2578f00422f6456592e0113a22a3d046
Review one task for spec compliance.

Task brief: (Task 7 text and AC ids follow)

## Task 7: Create the eval runner `.dev/issues/1271/eval/run_arms.py` and run eval point E2

Covers: REQ-1271007

Depends on: Task 6

Create `.dev/issues/1271/eval/run_arms.py` (about 120 lines; run as `uv run python .dev/issues/1271/eval/run_arms.py`; `.dev/` is outside ruff). Design section 7 is the specification.

It builds the targets: `HEAD` (the working tree `src/`; frozen as `git rev-parse HEAD:src` plus a sha256 over the sorted `(path, sha256)` list of `tests/lifecycle/**`, because the new tests are uncommitted); `T-49014b66e` and `T-pre1274` unpacked with `git archive 49014b66e src` and `git archive e5f44a46b src` (a `git archive` pipe done from Python: no shell, no worktree, no git state change) into a scratch folder given as an argument; and four mutants made from a HEAD export, each by string replacement that fails with an error naming the anchor unless the anchor text occurs exactly once: M1 in `own_project_asks` replaces `            if key in own:` (`src/superclaude/cli/asks/relay.py:128`) with `            if True:`; M2 in `finish_relay` replaces `        row["delivery"] = "delivered" if ok else "uncertain"` (`src/superclaude/cli/asks/store.py:194`) with `        row["delivery"] = "open"`; M3 in `_resolve_run` replaces the two lines `found = relay.discover_project_run()` and `return found.run_id, found.message` (`src/superclaude/cli/asks/commands.py:53-54`) with `return None, ""`; M4 in `pending_relays` drops the filter `and r.get("run_id") in (None, run_id)` (`store.py:158`). PR 977 is recorded as "not executable: predates `asks/relay.py`" (it changed only `.dev` files) and replaced by `T-pre1274` and M3.

It runs a cell (an arm and a target) three times each: process arms with `LIFECYCLE_SUPERCLAUDE_SRC=<tree>/src` and `LIFECYCLE_EVIDENCE_DIR=<scratch>/evidence/<cell>/<run>`, in-process arms with `PYTHONPATH=<tree>/src` and `LIFECYCLE_EVIDENCE_DIR=<scratch>/evidence/<cell>/<run>`, through `uv run pytest <selection> -p no:cacheprovider --junitxml=<scratch>/...`. Before the first run on a tree it prints `superclaude.__file__` with the same environment as proof the tree answered. It reads each tree's commands with `jobs.job_from_net_source`. Validity (source section 7.3), applied mechanically from the evidence files: a red counts as a detection only if T0 is green on the same tree; the tree's precondition holds (T0 green proves the ask is in the `sweep-result`); the receipts show the defect signature, meaning the `asks relay` process started a `sweep run` child without `--run` in a case whose command had no `--run` and whose binding reply was no-binding; for ALT-c, which starts no child, the signature is its own record `alt-c-stub.json` in that run's evidence folder, showing that the command had no `--run`, that `probes.bind_run` was configured to raise the no-binding error and that the `run_sweep` stub received `None`, and a missing or incomplete record earns no credit; ALT-c's tree conditions are read from A1's T0 cell on the same tree; and no `rejected` line exists. Three more rules of source section 7.3 apply: a cell needs at least one completed historical scan on its tree before it can earn detection credit; the L1 to L3 cases are left out of the historical arithmetic; and an invalid result, or a case that cannot qualify on that tree, counts as no information, never as a miss. A collection error, an import error, a missing attribute or a rejected call is invalid; more than one invalid run of three makes the cell inconclusive; a tree whose expected-green cells go red, or that cannot import or scan the ask, is `HARNESS_BLOCKED`. Verdicts: red 3 of 3 is detects, green 3 of 3 is misses, mixed is unstable (fix the test or fake and rerun the whole cell; two unstable rounds in one cell stop the eval and go to the owner). It writes only under the scratch folder and `.dev/issues/1271/eval/`, and emits `results.json` and a Markdown table.

Eval point E2: run R1 (`test_fresh_session`) and the control on HEAD, `T-pre1274` and M3, three runs each, and write the verdicts to `./artifacts/e2-r1.md`. If R1 is invalid or blocked on `T-pre1274` or on M3, stop and send a `DECISION NEEDED:` line to re-plan.

Acceptance criteria:
- Pointing the runner at a copy of `src/superclaude/cli/asks/store.py` where the M2 anchor occurs twice, or zero times, fails with an error that names the anchor; with the real files all four mutants build and each differs from HEAD in exactly the anchored lines.
- `./artifacts/e2-r1.md` lists the three trees with `n/3` verdicts, the validity notes, and the printed `superclaude.__file__` per tree; R1 is green 3 of 3 on HEAD.
- The runner leaves the repository untouched: `git status --short` shows no change under `src/`, `tests/asks/`, `tests/sweep/` or `tests/paid/`, and the unpacked trees exist only under the scratch folder.
- The mutated anchors still match the code they were written from: `relay.py:128`, `store.py:194`, `commands.py:53-54` and `store.py:158` (callers that keep working untouched: `relay._scan` at `relay.py:308`, `relay.send` at `relay.py:345`, `relay_command` at `commands.py:82`).

AC ids:
T7.AC1 = Pointing the runner at a copy of `src/superclaude/cli/asks/store.py` where the M2 anchor occurs twice, or zero times, fails with an error that names the anchor; with the real files all four mutants build and each differs from HEAD in exactly the anchored lines.
T7.AC2 = `./artifacts/e2-r1.md` lists the three trees with `n/3` verdicts, the validity notes, and the printed `superclaude.__file__` per tree; R1 is green 3 of 3 on HEAD.
T7.AC3 = The runner leaves the repository untouched: `git status --short` shows no change under `src/`, `tests/asks/`, `tests/sweep/` or `tests/paid/`, and the unpacked trees exist only under the scratch folder.
T7.AC4 = The mutated anchors still match the code they were written from: `relay.py:128`, `store.py:194`, `commands.py:53-54` and `store.py:158` (callers that keep working untouched: `relay._scan` at `relay.py:308`, `relay.send` at `relay.py:345`, `relay_command` at `commands.py:82`).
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
Start sha: 1036692a2578f00422f6456592e0113a22a3d046
Diff against the start snapshot: The diff is saved in full at /tmp/impl-1271/T7-diff.txt (tracked files as `git diff 1036692a2578f00422f6456592e0113a22a3d046`, new files as full contents); Read it completely before judging.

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
