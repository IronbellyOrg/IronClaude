c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7
Review one task for spec compliance.

Task brief: ## Task 5: Decide whether the write plan is current by content

C-0863: `plan-writes` in `scripts/iterplan.py` records beside `apply-plan.tsv`, in `apply-plan.inputs.json`, the hash of `plan/map.json`, of `rulings.tsv`, and the name of the newest live read it was built from and the hash of both its files. L4: write the record after `apply-plan.tsv` and `start-left.txt`. `plan_stale` in `scripts/lib/qa.py` compares these with the files and no longer compares change times; a run without the record is stale, so `plan-writes` is run again. Remove the time-keeping lines this makes unused.

Covers: REQ-1778002

Acceptance criteria:
- A test changes only the file times of the map, the rulings and the read: the plan stays current; it changes the content and restores the old time: the plan is stale. It fails on the unchanged code.
- A new live read, a new ruling, a rebuilt map and a missing record are each stale.
- L4: a test changes the inputs and stops `plan-writes` between `apply-plan.tsv` and the record: the plan is stale.
- `test_review_loop.py`, `test_apply.py`, `test_rulings.py` and `test_replay_fixture.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253
AC ids: T5.AC1 onward, in the order of the acceptance criteria.
Global constraints: ## Constraints

- This plan is part 3 of 3 and delivers one pull request. Part 3 is C-0726, C-0823, C-0824, C-0826, C-0827, C-0828, C-0829, C-0862 and C-0863. Parts 1 and 2 merged as pull requests 2032 and 2038.
- The security finding C-0861 stays open and documented; nothing is built for it.
- No sub-issue and no follow-up issue is filed. The pull request refers to the issue with "Refs", never with a closing word.
- Edit under `src/superclaude/` only, then `make sync-dev`. Nothing under `.claude/` is staged. No new dependency; the skill scripts stay standard library only.
- No file format a later step or another skill reads changes its meaning. A run folder made today stays usable; the only step it may have to repeat is `plan-writes`.
- Exit codes keep their meaning.
- The full `make test` is not run locally; the hosted checks are the full gate.

Paths below are under `src/superclaude/skills/sc-iteration-plan-protocol/`; tests are under `tests/skills/iteration_plan/`.
Start sha: c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7
Diff against the start snapshot: (paths are in the working tree at the repository root)
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T5/sc-iteration-plan-protocol/data/error-codes.json src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
--- /tmp/ic1778/p3/snap/T5/sc-iteration-plan-protocol/data/error-codes.json	2026-12-27 19:51:53.411593408 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json	2026-12-27 19:51:53.489595089 +0000
@@ -129,7 +129,7 @@
     {
       "code": "E-ITER-LIVE-STALE",
       "wave": "9-11",
-      "when": "there is no live read, the map or the rulings changed after the newest live read, the newest live read found drift, `apply-plan.tsv` is missing or older than the map, the rulings or the newest live read (also in `prepare qa`), `brief` builds plan rows that differ from the file, or at wave 11 the newest live read is not later than the approval; a plain `apply` (the dry run) makes none of these checks",
+      "when": "there is no live read, the map or the rulings changed after the newest live read, the newest live read found drift, `apply-plan.tsv` is missing or was not made from the current map, rulings and newest live read (also in `prepare qa`), `brief` builds plan rows that differ from the file, or at wave 11 the newest live read is not later than the approval; a plain `apply` (the dry run) makes none of these checks",
       "effect": "stop",
       "exit": 4
     },
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T5/sc-iteration-plan-protocol/scripts/iterplan.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
--- /tmp/ic1778/p3/snap/T5/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 19:51:53.417593537 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 19:51:53.489595089 +0000
@@ -1306,10 +1306,7 @@
     ctx.run.p("plan").mkdir(exist_ok=True)
     blob = workmap.dumps(data)
     mp = ctx.run.p("plan", "map.json")
-    if (
-        not mp.is_file() or mp.read_bytes() != blob
-    ):  # an unchanged map keeps its time: `qa.plan_stale` compares times
-        mp.write_bytes(blob)
+    mp.write_bytes(blob)
     state.clear_from(ctx.run, 7)
     ctx.run.p("PLAN.md").write_text(plan, encoding="utf-8")
     c = data["counts"]
@@ -1556,12 +1553,10 @@
     if changed:
         state.clear_from(ctx.run, 9)  # the review and approval stood on the old plan
     tables.write(target, plan.rows)
-    os.utime(
-        ctx.run.p("apply-plan.tsv")
-    )  # written now, even when its bytes did not change: `qa.plan_stale` compares times
     ctx.run.p("start-left.txt").write_text(
         "".join(f"{x}\n" for x in plan.start_left), encoding="utf-8"
     )
+    qa.record_inputs(ctx.run)  # last: what the plan was built from
     kinds = [writeplan.classify(r) for r in plan.rows]
     return Result(
         "ok",
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T5/sc-iteration-plan-protocol/scripts/lib/qa.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py
--- /tmp/ic1778/p3/snap/T5/sc-iteration-plan-protocol/scripts/lib/qa.py	2026-12-27 19:51:53.414593473 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py	2026-12-27 19:51:57.015671066 +0000
@@ -18,7 +18,7 @@
 
 PARTS = ("PLAN.md", "apply-plan.tsv")
 PLAN_STALE = (
-    "apply-plan.tsv is missing or older than the last build or ruling: run "
+    "apply-plan.tsv is missing or was not made from the current map, rulings and live read: run "
     "`live`, then `plan-writes`, and prepare the review again"
 )
 DECISION = (
@@ -28,6 +28,7 @@
 )
 BLOCKING = "E-ITER-REVIEW-BLOCKING"
 STALE = "E-ITER-REVIEW-STALE"
+INPUTS = "apply-plan.inputs.json"
 FENCE = re.compile(r"```findings-v1\n(.*?)```", re.S)
 
 
@@ -40,18 +41,38 @@
         self.exit_code, self.wait = exit_code, wait
 
 
+def _hash(path) -> str:
+    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "absent"
+
+
+def plan_inputs(run: state.Run) -> dict:
+    """What a write plan is built from, by content: the map, the rulings and both files of the newest live read."""
+    reads = live.reads_in_order(run)
+    newest = reads[-1] if reads else None
+    return {
+        "map": _hash(run.p("plan", "map.json")),
+        "rulings": _hash(run.p("rulings.tsv")),
+        "read": newest.name if newest else "absent",
+        "read-summary": _hash(newest) if newest else "absent",
+        "read-rows": _hash(newest.with_suffix(".tsv")) if newest else "absent",
+    }
+
+
+def record_inputs(run: state.Run) -> None:
+    """Written by `plan-writes` after the write plan itself, so a stop leaves a record that does not match."""
+    run.p(INPUTS).write_text(json.dumps(plan_inputs(run)) + "\n", encoding="utf-8")
+
+
 def plan_stale(run: state.Run) -> str | None:
-    """`apply-plan.tsv` is missing, or older than the map, rulings or newest read."""
-    plan, reads = run.p("apply-plan.tsv"), live.reads_in_order(run)
-    if not plan.is_file() or not reads:
+    """`apply-plan.tsv` is missing, or was not built from the current map, rulings and newest live read."""
+    record = run.p(INPUTS)
+    if not run.p("apply-plan.tsv").is_file() or not record.is_file():
+        return PLAN_STALE
+    try:
+        built_from = json.loads(record.read_text(encoding="utf-8"))
+    except ValueError:
         return PLAN_STALE
-    made = plan.stat().st_mtime_ns
-    newer = [run.p("plan", "map.json"), run.p("rulings.tsv"), reads[-1]]
-    return (
-        PLAN_STALE
-        if any(f.is_file() and f.stat().st_mtime_ns > made for f in newer)
-        else None
-    )
+    return None if built_from == plan_inputs(run) else PLAN_STALE
 
 
 # ---------------------------------------------------------------- the rounds
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T5/iteration_plan/test_apply.py tests/skills/iteration_plan/test_apply.py
--- /tmp/ic1778/p3/snap/T5/iteration_plan/test_apply.py	2026-12-27 19:51:53.419593580 +0000
+++ tests/skills/iteration_plan/test_apply.py	2026-12-27 19:51:53.490595110 +0000
@@ -2,6 +2,7 @@
 """`apply` (wave 11): the dry run, the refusals before any write, and the rows of an approved run with their log."""
 
 import json
+import os
 import re
 import sys
 import types
@@ -21,7 +22,7 @@
 sys.path.insert(0, str(SKILL / "scripts"))
 from lib import apply as applymod  # noqa: E402
 from lib import gh as ghmod  # noqa: E402
-from lib import state, tables  # noqa: E402
+from lib import live, qa, state, tables  # noqa: E402
 
 from .conftest import FakeGh  # noqa: E402
 from .snapworld import World, issue, item, single  # noqa: E402
@@ -853,3 +854,45 @@
     monkeypatch.setattr(tables, "write", stop)
     assert verb(capsys, planned, "plan-writes")[0] == 2
     assert not state.ended(planned, 9)
+
+
+def _touch(run, seconds):
+    for rel in ("plan/map.json", "rulings.tsv"):
+        os.utime(run.p(rel), (seconds, seconds))
+    newest = live.reads_in_order(run)[-1]
+    os.utime(newest, (seconds, seconds))
+
+
+def test_the_write_plan_is_current_by_content_not_by_file_time(planned):
+    assert qa.plan_stale(planned) is None
+    _touch(planned, 4_000_000_000)
+    assert qa.plan_stale(planned) is None
+    for rel in ("plan/map.json", "rulings.tsv"):
+        path = planned.p(rel)
+        before = path.read_bytes()
+        path.write_bytes(before + b"\n")
+        os.utime(path, (1, 1))
+        assert qa.plan_stale(planned) == qa.PLAN_STALE, rel
+        path.write_bytes(before)
+    newest = live.reads_in_order(planned)[-1]
+    later = newest.with_name("29990101T000000Z.json")
+    later.write_bytes(newest.read_bytes())
+    assert qa.plan_stale(planned) == qa.PLAN_STALE
+    later.unlink()
+    assert qa.plan_stale(planned) is None
+    planned.p("apply-plan.inputs.json").unlink()
+    assert qa.plan_stale(planned) == qa.PLAN_STALE
+
+
+def test_plan_writes_stopped_before_its_record_leaves_the_plan_stale(
+    planned, capsys, monkeypatch
+):
+    add_ruling(planned, "note", "WEB-12", "later", "R9")
+    assert run_live(planned, capsys)[0] == 0
+
+    def stop(run):
+        raise RuntimeError("stopped")
+
+    monkeypatch.setattr(qa, "record_inputs", stop)
+    assert verb(capsys, planned, "plan-writes")[0] == 2
+    assert qa.plan_stale(planned) == qa.PLAN_STALE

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
