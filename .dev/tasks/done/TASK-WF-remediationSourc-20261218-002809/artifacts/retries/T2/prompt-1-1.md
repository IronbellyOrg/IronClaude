c2c98007a7a977845be30783bb3bb6b82313b24c
Review one task for spec compliance.

Task brief: Task 2 of the plan. Its text and acceptance criteria (AC ids T2.AC1, T2.AC2, ... in source order, one per bullet under "Acceptance criteria:") follow.
## Task 2: Add the tick level cases to tests/coord_watch/test_module.py

Depends on: Task 1

In `tests/coord_watch/test_module.py`, extend the `scan()` helper with optional keyword arguments that keep every existing call valid: `lifecycle` (a mapping from row id to a lifecycle value written to `detail.dimensions.lifecycle`), `notes` (a mapping from row id to a notes list), `sources` (a list of source dicts) and `observed_at` (default unchanged). Add tests that use the existing `world` fixture and `world.go(...)`.

Cases: a live-shaped first scan (11 settled rows with the unread contract note and gone sources, 2 settled rows with the exit note, one of them rule `terminal_ask`, 3 unscanned `git status` sources) seeds, so `out.reason` is None, the state file exists and `world.calls == []`; running more than `STUCK_TICKS` further scans of the same payload, each with a later `observed_at`, keeps `out.reason` None and sends nothing; the outside-root negative witness (one settled row whose source reads `outside root`) gives `out.reason == "not_seeded"`, no state file and no send; the existing test `test_a_first_scan_that_is_read_but_not_complete_is_not_seeded_and_says_so` and the `stuck_partial` test stay unchanged.

Acceptance criteria:
- The live-shaped first-scan test fails on the unfixed code with `not_seeded` and passes after Task 4.
- The negative witness passes before and after Task 4, so it proves the fix does not seed over a row that must stay unread.
- Existing calls of `scan()` in the file are unchanged and the whole file passes with `uv run pytest tests/coord_watch/test_module.py`.

Global constraints: the plan Constraints section follows.
## Constraints

- Edit only the files named in the tasks: `src/superclaude/cli/coord_watch/observation.py`, `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py`, `tests/sweep/test_watch_contract.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/cli/sweep/probes.py`, `classify.py`, `contract.py`, `models.py`, `src/superclaude/cli/coord_watch/changes.py`, `pending.py`, `module.py` or any documentation file in this change; the issue says to stop and ask first if another file is needed.
- Every exemption compares by exact equality: the lifecycle value `"settled"`, the note strings `NOTE_EXITED_UNREADABLE` and `NOTE_CONTRACT_UNREADABLE`, and the reason text `worktree removed: contract gone`. No prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact equality only. Exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned`, and the unchanged `startswith(UNREAD_NOTES)` trigger, are allowed (MF-2).
- Do not change the rule for a transcript or `claude project` source, a worker-list source, a cut worker-show, `outside root`, `kept copy refused: ...`, or any other note; do not touch `ASK_SOURCE_PREFIXES`.
- Reading the Git state of a large worktree (the 8 MiB `check-attr` output limit in `probes.py`) is deferred: an unscanned `git status` source already does not block seeding, and the deferral is recorded in the pull request, not fixed here.
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The reduced live payload `./artifacts/live-payload-reduced.json`, the replay script `./artifacts/replay_tick.py` and the unfixed-code witness `./artifacts/hc1-negative-witness-unfixed.txt` already exist there.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include every file listed in these tasks.

Start sha: c2c98007a7a977845be30783bb3bb6b82313b24c

Diff against the start snapshot: output of `git diff c2c98007a7a977845be30783bb3bb6b82313b24c -- tests/coord_watch/test_module.py` follows, then the full contents of any untracked file in the touched set, then the Codegraph context block.
diff --git a/tests/coord_watch/test_module.py b/tests/coord_watch/test_module.py
index 73bc47678..31b181814 100644
--- a/tests/coord_watch/test_module.py
+++ b/tests/coord_watch/test_module.py
@@ -27,7 +27,11 @@ from superclaude.cli.coord_watch import module, state
 from superclaude.cli.coord_watch.changes import HEALTH_LIMIT, STUCK_TICKS
 from superclaude.cli.engine import orca
 from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
-from superclaude.cli.sweep.classify import NOTE_TRANSCRIPT_UNREADABLE
+from superclaude.cli.sweep.classify import (
+    NOTE_CONTRACT_UNREADABLE,
+    NOTE_EXITED_UNREADABLE,
+    NOTE_TRANSCRIPT_UNREADABLE,
+)
 from superclaude.cli.sweep.models import JSON_SCHEMA_VERSION
 
 RUN = "run_0123456789ab"  # the coordinator Run of the fixture
@@ -38,23 +42,46 @@ BASE = [("orca:d1", "working", None)]
 ASKING = [*BASE, ("orca:d2", "waiting", "a")]
 
 
-def scan(root, rows, runs=(RUN,), window="6h"):
+def scan(
+    root,
+    rows,
+    runs=(RUN,),
+    window="6h",
+    *,
+    lifecycle=None,
+    notes=None,
+    rules=None,
+    sources=None,
+    observed_at="2026-12-14T10:00:00Z",
+):
+    """A hand-built scan. The keywords (all by row id, default as before) set what a row carries:
+    ``lifecycle`` its ``detail.dimensions.lifecycle``, ``notes`` its notes and ``rules`` its rule."""
+    lifecycle, notes, rules = lifecycle or {}, notes or {}, rules or {}
     return {
         "schema_version": JSON_SCHEMA_VERSION,
-        "observed_at": "2026-12-14T10:00:00Z",
+        "observed_at": observed_at,
         "window": window,
         "scope": {"root": str(root), "runs": list(runs)},
-        "sources": [],
+        "sources": list(sources or []),
         "rows": [
             {
                 "row_id": row_id,
                 "class": cls,
                 "waiting_kind": kind,
-                "rule": "running",
+                "rule": rules.get(row_id, "running"),
                 "policy": None,
                 "person_started": False,
-                "detail": {"dimensions": {"result": None}},
-                "notes": [],
+                "detail": {
+                    "dimensions": {
+                        "result": None,
+                        **(
+                            {"lifecycle": lifecycle[row_id]}
+                            if row_id in lifecycle
+                            else {}
+                        ),
+                    }
+                },
+                "notes": list(notes.get(row_id, [])),
             }
             for row_id, cls, kind in rows
         ],
@@ -338,6 +365,78 @@ def test_a_row_that_stays_unread_for_six_scans_is_stuck_partial_until_it_is_read
     assert world.calls == []
 
 
+# --- settled rows whose worktree was removed (issue 1443) -------------------------------------------------
+
+GONE = "worktree removed: contract gone"
+
+
+def src(name, unscanned):
+    return {
+        "name": name,
+        "coverage": "unscanned",
+        "age_seconds": None,
+        "unscanned": unscanned,
+    }
+
+
+def live_shaped(world, observed_at="2026-12-14T10:00:00Z", *, outside_root=False):
+    """The shape of the live sweep of 2026-12-17: 11 settled rows with the contract note and the gone
+    source (three of them name it twice), 2 settled rows with the exit note (one is a terminal ask) and
+    3 large worktrees whose git status was not read. Nothing in it can be read again."""
+    gone_ids = [f"orca:g{n}" for n in range(11)]
+    rows = [(i, "could not determine", None) for i in gone_ids]
+    rows += [
+        ("orca:x1", "could not determine", None),
+        ("orca:x2", "waiting on a person", "a"),
+    ]
+    notes = {i: [NOTE_CONTRACT_UNREADABLE] for i in gone_ids}
+    notes["orca:x1"] = [NOTE_EXITED_UNREADABLE]
+    notes["orca:x2"] = [NOTE_EXITED_UNREADABLE]
+    sources = [src(f"contract g{n}", GONE) for n in range(11)]
+    sources += [src(f"contract g{n}", GONE) for n in (1, 2, 3)]
+    sources += [
+        src(f"git status /wt/large{n}", "worktree not readable") for n in range(3)
+    ]
+    if outside_root:
+        sources[0] = src("contract g0", "outside root")
+    return world.scan(
+        rows,
+        lifecycle={row_id: "settled" for row_id, _, _ in rows},
+        notes=notes,
+        rules={"orca:x2": "terminal_ask"},
+        sources=sources,
+        observed_at=observed_at,
+    )
+
+
+def test_a_live_shaped_first_scan_seeds_and_sends_nothing(world):
+    out = world.go(live_shaped(world))
+
+    assert (out.ok, out.reason) == (True, None)
+    assert (world.folder / state.STATE_NAME).exists()
+    assert world.calls == []
+
+
+def test_a_live_shaped_scan_seen_again_and_again_is_never_stuck_and_sends_nothing(
+    world,
+):
+    scans = STUCK_TICKS + 2
+    reasons = [
+        world.go(live_shaped(world, f"2026-12-14T10:{n * 5:02d}:00Z")).reason
+        for n in range(scans)
+    ]
+
+    assert reasons == [None] * scans
+    assert world.calls == []
+
+
+def test_a_live_shaped_scan_with_one_outside_root_row_is_not_seeded(world):
+    out = world.go(live_shaped(world, outside_root=True))
+
+    assert (out.ok, out.reason) == (True, "not_seeded")
+    assert world.calls == [] and not (world.folder / state.STATE_NAME).exists()
+
+
 def test_a_scan_that_cannot_be_read_is_input_unusable(world):
     world.go(world.scan(BASE))
 

Codegraph context
index_state: fresh
checked_at: 2026-12-18T00:33:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1443
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1443
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): none found; Q2b ran on the Grep/Read floor.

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
