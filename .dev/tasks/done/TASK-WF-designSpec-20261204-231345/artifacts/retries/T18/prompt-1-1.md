7d9b327ef6e00ee7d792c43a34c5d74c9c78ec18
Review one task for spec compliance.

Task brief: ## Task 18: Add the title field, parse it, and create testsession.py

Depends on: Task 17

Stop rule first: if `./artifacts/u3-gate-decision.md` is missing, does not say go, or lists no `SUPPRESSED` entry, write `./artifacts/u3-skipped.md` saying Tasks 18 to 21 were not started and why, and end this task and Tasks 19 to 21 as complete by decision. Otherwise confirm that U1 is merged into `origin/integration`, then branch from today's `origin/integration` (the test below imports `paid_test_title`, which Task 4 adds in U1). Source sections 5.2 and 5.1 (U3-R2). In `src/superclaude/cli/sweep/models.py` add `title: str | None = None` to `OrcaObservation` after `agent_wait_since`. In `src/superclaude/cli/sweep/probes.py` make `parse_worker_show` set `title=_text(_get(show, "terminal", "title"))` (missing or non-string gives `None`, the function never raises, no new Orca call). Create `src/superclaude/cli/sweep/testsession.py` with `PAID_TEST_TITLE = re.compile(rf"^paid-test:({RUN_ID_RE}):")` (`RUN_ID_RE` imported from `.probes`), `NOTE_TEST_SESSION = "paid-test session (title flag)"`, `SUPPRESSED: frozenset[str]` set from the gate decision, and `test_session_reason(row)` returning a reason only when the row is an `orca:` row, its title matches from the start, and the Run id in the title equals `row.orca.run`. Set `test_session_reason.__test__ = False` so pytest does not collect the public function, and have tests call it as a module attribute. Dependents of `parse_worker_show` to keep green: `_run_rows` in `probes.py`, the tests in `tests/sweep/test_probes_allowlist.py` and `_sweep_key` in `tests/observe/test_sweep_join.py`.


Acceptance criteria (only the first applies, as its own text says; the other bullets of the task do not apply when ./artifacts/u3-skipped.md exists):
T18.AC1: Checked first: when `./artifacts/u3-skipped.md` exists, the only checks are that the file exists and that no U3 file changed, and the remaining bullets do not apply (M-3).
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: 7d9b327ef6e00ee7d792c43a34c5d74c9c78ec18
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t18-u3-files.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t18-u3-files.log
new file mode 100644
index 000000000..bc7522e07
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t18-u3-files.log
@@ -0,0 +1,4 @@
+$ git status --short -- src/superclaude/cli/sweep tests/sweep
+rc=0
+$ git diff --stat HEAD -- src/superclaude/cli/sweep tests/sweep
+rc=0 (no output between the commands and the rc lines means no change)
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u3-skipped.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u3-skipped.md
new file mode 100644
index 000000000..dcff4d79c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u3-skipped.md
@@ -0,0 +1,9 @@
+# U3 skipped (Tasks 18 to 21, issue 1142)
+
+Tasks 18 to 21 were not started. Task 18's stop rule says to write this file when `./artifacts/u3-gate-decision.md` does not say go or lists no `SUPPRESSED` entry.
+
+- The gate decision (`./artifacts/u3-gate-decision.md:3`) is **deferred**, not go, and it lists no `SUPPRESSED` entry (`./artifacts/u3-gate-decision.md:9`).
+- Why: the one paid rerun stopped after C1 and C2 failed, so case C4, which saves the title and sweep captures, never ran (`./artifacts/rerun-report.md:31-39`).
+- No U3 file was changed: `src/superclaude/cli/sweep/` and `tests/sweep/` carry no edit from this plan (check output in `./artifacts/t18-u3-files.log`).
+
+Tasks 18, 19, 20 and 21 end as complete by decision. U3 starts only if a later decision says go, after U1 is merged.

Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): this task is ended by decision and writes no source file. Live files to read: .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u3-skipped.md, .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/u3-gate-decision.md, .dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/artifacts/t18-u3-files.log (the output of git status and git diff over src/superclaude/cli/sweep and tests/sweep). For Task 18 the diff above is empty when the work files already existed at the start snapshot; an empty diff whose AC is met by a cited live-source path:line is compliant.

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
