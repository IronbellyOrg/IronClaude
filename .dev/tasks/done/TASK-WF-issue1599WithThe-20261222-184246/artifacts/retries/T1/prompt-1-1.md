e04476caf1c421c9dbded015dba8e91d572b809a
Review one task for spec compliance.

Task brief:
## Task 1: Compute a progress value for running Orca rows

Edit `src/superclaude/cli/sweep/models.py`: add the constants `PROGRESS_ADVANCING = "advancing"`, `PROGRESS_QUIET = "quiet"`, `PROGRESS_UNKNOWN = "unknown"` and `QUIET_AFTER_S = 45 * 60` (a one-line comment says the number is the cap of `Deadline W` in `### Liveness supervision` of `src/superclaude/core/WORKER-CONTRACT.md`), and append the field `progress: str = PROGRESS_UNKNOWN` as the last field of the frozen dataclass `SessionRow` (every construction site passes keywords, so a default at the end breaks none).

Edit `src/superclaude/cli/sweep/classify.py`: add the pure function `progress_of(row, cls, ctx)` next to `_lifecycle` (the module reads no clock, so it uses `ctx.now`). It returns `unknown` unless the row has an Orca observation, its `lifecycle` is `running`, its class is not `C_WAITING` (a worker waiting on a person already wakes the coordinator), and `last_activity` is set and not later than `ctx.now`; otherwise it returns `quiet` when `ctx.now - last_activity` is greater than `QUIET_AFTER_S` seconds and `advancing` when it is not. In `classify_all`, in the loop that builds `ClassifiedRow` (the loop that calls `classify(row, ctx)`), replace the row with `replace(row, progress=progress_of(row, cls, ctx))` after `cls` is final, but only when `forced` is empty: a doubtful transcript join (any forced note) must leave the value `unknown`. Do not change `RULES`, `classify`, `_rule_working`, `_rule_idle` or any class count.

Acceptance criteria:
- T1.AC1: A running Orca row joined to a transcript whose last record is exactly 45 minutes old has `progress` `advancing`; one second older it has `quiet`; a newer record on the same row gives `advancing` again.
- T1.AC2: A row with no joined transcript, a settled row, a row classed `waiting on a person`, a person-started transcript row (no Orca observation) and a row with a forced join note all have `progress` `unknown`.
- T1.AC3: Every existing class, rule, note and summary count in `tests/sweep/test_classify.py` is unchanged (that file keeps passing before its new tests of Task 3 are added); `SessionRow(` at the two construction sites in `classify_all` and in the `row()` helper of `tests/sweep/test_classify.py` still builds.
- T1.AC4: `src/superclaude/cli/sweep/classify.py` still imports only the standard library and `.models`.

Global constraints:

- Owner answers (quoted in `./source.md`): D1-a (progress value plus the existing change wake), D2-a (a refusing gate plus one sentence in WC-10), D3 read as drop. No repository text holds the coordinator's own timed sweep (it lives in the coordinator's session and memory notes), so D3 removes no repository text: `### WC-16. Coordinator loop` in `src/superclaude/core/WORKER-CONTRACT.md` already says no session schedules the pass, and it stays word for word (`tests/skills/test_worker_contract.py` pins it). The coordinator drops its own timed sweep only after a quiet wake has reached it in a live run; the executor reports that sentence in its completion message to the coordinator (never in the three-line result file) and does nothing else about it.
- Dependency on issue 1614 (the sweep row-reader fix, open, its worktree is at the same commit as this branch and has no pull request). Do not edit `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/ledger.py`. Tasks 1 to 10 build and test the progress value from synthetic sweep input and do not need 1614. The live end-to-end check in Task 2 needs it: when the branch lacks the 1614 fix, that check is recorded as `not run` and the executor tells the coordinator, who decides whether to merge `origin/integration` again; the pull request body then uses the weaker issue line.
- Allowed files (from the source): `src/superclaude/cli/sweep/{classify,models,report}.py`, `src/superclaude/cli/coord_watch/observation.py`, one new script under `src/superclaude/hooks/scripts/`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/core/WORKER-CONTRACT.md`, and their tests under `tests/sweep/`, `tests/coord_watch/`, `tests/hooks/`. One line outside that list is needed: the script-name list in `tests/cli/test_install_hooks.py` (the installer test fixture writes one fake source per script name, and a name with no source is reported as a failed copy). The source says to stop and ask the owner when a diff would leave the allowed files, so Task 8 makes that one-line edit only when the plan approval the executor received names that file; without that, the executor stops at Task 8 and ends its message with a `DECISION NEEDED:` line that names the file and the reason. `src/superclaude/cli/sweep/contract.py` is not edited: the watcher reads the new path without it being in `WATCH_CONSUMED_FIELDS`, the way issue 1443 did for `lifecycle`, because a quiet publication tick still hands the watcher the fresh scan (`quiet_step` in `src/superclaude/cli/sweep/module.py`). The coordinator-protocol skill files `refs/wake.md` and `refs/watch.md` are scaffolding placeholders owned by a later child of issue 716 and are not edited; the coordinator procedure goes into WORKER-CONTRACT.md, where the liveness rules already live. Keep the whole diff under 900 changed lines.
- Not delivered by this plan: the concise-shape worker-list fixture and its tie test (the criterion for tests names them) belong to the row-reader fix of issue 1614, which owns `tests/sweep/fixtures/`. Unless that fix and its fixture are on the branch when the pull request is made, the pull request names issue 1599 with the weaker `Refs` line, never `Fixes`.
- Known limit, kept on purpose: a row that is first seen already quiet (a first seed, a restart, or a row that joins the baseline while quiet) is adopted silently by the existing seed and join rules of `changes.py`; only a change after the row is in the baseline sends a wake. A worker that is first seen as `could not determine` is still announced once after the existing 10-minute hold.
- A progress value of `quiet` is a request to inspect. It never changes a row's class, rule, class counts or `waiting_kind`, and the statement that a stalled worker is proved only by Orca stays as it is.
- Existing tests pin exact shapes that the new key and the new registration change. Besides the tests named in the tasks, the executor runs the whole of `tests/sweep/`, `tests/coord_watch/` and `tests/hooks/` after each code task and updates every expectation that fails only because of `progress` or the new Bash registration, in those folders.
- The launch-level guard of a claimed session may refuse an edit under `src/superclaude/hooks/`. If it does, stop that task, report it as blocked with the refused path, and never work around the guard.
- Never stage anything under `.claude/`; `make sync-dev` writes its copies there and they stay unstaged.

Start sha: e04476caf1c421c9dbded015dba8e91d572b809a
Diff against the start snapshot:
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index 3b2c4f175..e96b7ac66 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -19,6 +19,15 @@ from .scope import ProjectScope
 
 JSON_SCHEMA_VERSION = 1
 
+# The progress value of a running Orca row (issue 1599): ``quiet`` when its joined transcript shows no
+# activity for more than QUIET_AFTER_S seconds, ``advancing`` when it does, ``unknown`` when it cannot be
+# said. ``quiet`` is a request to inspect, never a stall proof. The 45 minutes are the cap of Deadline W in
+# "Liveness supervision" of WORKER-CONTRACT.md.
+PROGRESS_ADVANCING = "advancing"
+PROGRESS_QUIET = "quiet"
+PROGRESS_UNKNOWN = "unknown"
+QUIET_AFTER_S = 45 * 60
+
 # Shared by ``probes`` (which reads a contract through a row's report folder) and
 # ``classify`` (which attaches that contract to the row), so the two cannot drift.
 CONTRACT_FILE = "return-contract.yaml"
@@ -313,6 +322,8 @@ class SessionRow:
     ask_coverage_excluded: bool = False
     # The real launch folder of the transcript (``TranscriptTail.launch_folder``); None without a transcript.
     transcript_folder: str | None = None
+    # Issue 1599: ``PROGRESS_*``; set by ``classify_all`` for a running Orca row, ``unknown`` elsewhere.
+    progress: str = PROGRESS_UNKNOWN
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index 4cb88ce23..d8e2666b4 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -16,6 +16,10 @@ from pathlib import Path
 from .models import (
     CLASSES,
     PACKAGE_STATES,
+    PROGRESS_ADVANCING,
+    PROGRESS_QUIET,
+    PROGRESS_UNKNOWN,
+    QUIET_AFTER_S,
     SHOW_CAP_REASON,
     TIME_BUDGET_REASON,
     WC4_KEYS,
@@ -970,6 +974,27 @@ def _lifecycle(orca: OrcaObservation | None) -> str:
     return "settled" if _settled(orca) else "running"
 
 
+def progress_of(row: SessionRow, cls: Classification, ctx: SweepContext) -> str:
+    """The progress value of a row (issue 1599): ``quiet`` is a request to inspect, never a stall proof.
+
+    Only a running Orca row that is not waiting on a person (that wake already exists) and has a joined
+    transcript with a usable ``last_activity`` gets ``advancing`` or ``quiet``; anything else is
+    ``unknown``. The class, rule and counts are never changed by this value.
+    """
+    last = row.last_activity
+    if (
+        row.orca is None
+        or row.lifecycle != "running"
+        or cls.class_name == C_WAITING
+        or last is None
+        or last > ctx.now
+    ):
+        return PROGRESS_UNKNOWN
+    if (ctx.now - last).total_seconds() > QUIET_AFTER_S:
+        return PROGRESS_QUIET
+    return PROGRESS_ADVANCING
+
+
 def _health(contract: ContractRecord | None) -> str:
     # REPORT:1248: a failed contract gives "failed result"; liveness "unverifiable" and
     # everything else give "unknown" ("no issue observed" has no Phase 1 source).
@@ -1148,6 +1173,8 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             cls = replace(cls, notes=_unique(cls.notes + forced))
         elif forced:
             cls = _force_unknown(cls, forced)
+        if not forced:  # a doubtful join of the row to its transcript leaves ``unknown`` (issue 1599)
+            row = replace(row, progress=progress_of(row, cls, ctx))
         wt = None
         if row.orca is not None and row.orca.worktree_path is not None:
             wt = by_path.get(_norm(row.orca.worktree_path))
Codegraph context
index_state: fresh; checked_at: 2026-12-22T18:49:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b, Grep and Read floor): SessionRow( is built with keywords at src/superclaude/cli/sweep/classify.py (two sites in classify_all), tests/sweep/test_classify.py row() and tests/sweep/test_report.py srow; the new field has a default, so none breaks.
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
