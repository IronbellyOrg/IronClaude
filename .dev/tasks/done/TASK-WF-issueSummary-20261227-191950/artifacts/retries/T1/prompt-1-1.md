c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7
Review one task for spec compliance.

Task brief: ## Task 1: Unfinish waves before writing, and never mix two pulls

C-0726: in `_refresh` of `scripts/iterplan.py`, call `state.clear_from(ctx.run, 1)` before `snapshot.write_pull`, and end wave 1 again when both `carryover.tsv` and `ongoing.tsv` existed and were rebuilt, whether or not it was ended before (N1). In `pull`, `select`, `assign` and `plan-writes`, clear the verb's own wave and later ones after its checks pass and before its first write (`plan-writes` clears from wave 9, and only when the write plan changes, as today; N2). C-0829: in `write_pull` of `scripts/lib/snapshot.py`, render every table first (a refused row then changes nothing), then remove `snapshot/current`, write the tables, and write `current` last. A pull stopped part way then leaves no current snapshot, which `carryover`, `ongoing` and `prepare` refuse; make `_live` refuse it too (today it only looks for `keys.tsv`). `pull` without `--refresh` recovers. Correct the module text that promises the previous snapshot stays current.

Covers: REQ-1778002

Acceptance criteria:
- A test makes a live read fail inside `pull --refresh` after the snapshot is written: the run resumes at wave 1 and the approval is cleared; a refresh that succeeds, also after a failed one, resumes at wave 2 (N1). The first part fails on the unchanged code.
- A test stops the first write of `pull`, `select`, `assign` and `plan-writes`: the verb's wave is not ended, nor is wave 9 for `plan-writes` (N2).
- After an interrupted pull, `live` refuses.
- A test stops `write_pull` after some tables: `load_current` answers none; a refused row leaves the previous snapshot current and its tables unchanged. It fails on the unchanged code.
- `test_pull_and_refresh.py` and `test_never_overwrite.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253
AC ids: T1.AC1 onward, in the order of the acceptance criteria.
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
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T1/sc-iteration-plan-protocol/refs/refresh.md src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
--- /tmp/ic1778/p3/snap/T1/sc-iteration-plan-protocol/refs/refresh.md	2026-12-27 19:31:54.279918507 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md	2026-12-27 19:32:24.261589936 +0000
@@ -2,7 +2,7 @@
 
 A run takes hours, and issues close, open and change meanwhile. Refresh after wave 1 has ended, and again before approval when `live` reports drift.
 
-1. `pull --refresh --run <run dir>`: takes a new snapshot (a new stamp, the old one stays on disk) and reads `carryover.tsv` and `ongoing.tsv` again from it. It writes `refresh.md`: the issues closed since, opened since and changed since (a later `updated_at`), the default branch of each repository read again, and the live state of every pull request a card names. It marks waves 2 and later not ended; wave 1 stays as it was.
+1. `pull --refresh --run <run dir>`: takes a new snapshot (a new stamp, the old one stays on disk) and reads `carryover.tsv` and `ongoing.tsv` again from it. It writes `refresh.md`: the issues closed since, opened since and changed since (a later `updated_at`), the default branch of each repository read again, and the live state of every pull request a card names. It marks waves 2 and later not ended; wave 1 is marked not ended while it writes and ended again once both tables are rebuilt.
 2. Rerun from `prepare` (`refs/cards.md`). The card key makes this cheap: a card whose issue did not change is copied, a closed issue drops out, and workers start only for the opened and the changed issues. Read `refresh.md` for pull requests that merged or closed since a card was written, and for a default branch that changed: a card is judged again only when its issue changed, so tell the approver what `refresh.md` shows about pull requests.
 3. `check cards`, then `prepare place` and `check buckets` (`refs/themes.md`): new issues go into existing or new themes, and no earlier theme line changes. When no theme file exists yet, use `prepare merge`.
 4. Run waves 4 to 8 again (`pairs` to `check handoffs`). `pairs` keeps the judgment of a pair whose two issues did not change (and of an issue's `touches` line) and starts workers only for the slices that still hold a new or changed pair (`refs/links.md`). Then the review and the approval. A change of the plan makes an earlier approval refuse.
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T1/sc-iteration-plan-protocol/scripts/iterplan.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
--- /tmp/ic1778/p3/snap/T1/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 19:31:54.291918776 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 19:36:46.702461341 +0000
@@ -507,8 +507,8 @@
         )
     if old is not None:
         return _refresh(ctx, cfg, facts, g, old, out)
+    state.clear_from(ctx.run, 1)  # before the first write: a stop leaves less finished
     snapshot.write_pull(ctx.run, out)
-    state.clear_from(ctx.run, 1)
     return Result(
         "ok",
         0,
@@ -530,6 +530,8 @@
     known = {r["repo"].lower() for r in cfg["repositories"]}
     named = snapshot.named_pull_requests(cards.load_cards(ctx.run), known)
     text, counts = snapshot.refresh_text(g, cfg, facts, ctx.run.id, old, out, named)
+    tables_read = all(ctx.run.p(n).is_file() for n in ("carryover.tsv", "ongoing.tsv"))
+    state.clear_from(ctx.run, 1)  # ended again below, once both tables are rebuilt
     snapshot.write_pull(ctx.run, out)
     ctx.run.p("refresh.md").write_text(text, encoding="utf-8")
     snap = snapshot.load_current(ctx.run)
@@ -544,7 +546,8 @@
         tables.write(
             ctx.run.p("ongoing.tsv"), snapshot.ongoing_rows(g, cfg, facts, snap)
         )
-    state.clear_from(ctx.run, 2)
+    if tables_read:
+        state.end_wave(ctx.run, 1)  # waves 2 and later stay not ended
     return Result(
         "ok",
         0,
@@ -1210,6 +1213,7 @@
             {"problems": len(problems), "first": problems[0]},
         )
     ctx.run.p("plan").mkdir(exist_ok=True)
+    state.clear_from(ctx.run, 5)
     tables.write(ctx.run.p("plan", "selection.tsv"), rows)
     state.end_wave(ctx.run, 5)
     kept = sum(r["in_out"] == "in" for r in rows)
@@ -1245,6 +1249,7 @@
                 "message": "a selected story has no candidate: fix the input and rerun from wave 5",
             },
         )
+    state.clear_from(ctx.run, 6)
     tables.write(ctx.run.p("plan", "assignment.tsv"), out.rows)
     tables.write(ctx.run.p("plan", "themes.tsv"), out.themes)
     state.end_wave(ctx.run, 6)
@@ -1453,7 +1458,7 @@
             )
         return Result("ok", 0, {"fresh": "yes"})
     cfg, facts = ctx.config(), _facts(ctx)
-    if not ctx.run.p("keys.tsv").is_file():
+    if snapshot.load_current(ctx.run) is None or not ctx.run.p("keys.tsv").is_file():
         return _no_snapshot()
     absent = live.missing_plan_files(ctx.run)
     if absent:
@@ -1545,17 +1550,18 @@
             {"message": f"the live read does not cover {absent[0]}: run live again"},
         )
     plan = writeplan.build(inp)
-    changed = tables.write(ctx.run.p("apply-plan.tsv"), plan.rows)
+    target = ctx.run.p("apply-plan.tsv")
+    new_text = tables.render("apply-plan.tsv", plan.rows)
+    changed = not target.is_file() or target.read_text(encoding="utf-8") != new_text
+    if changed:
+        state.clear_from(ctx.run, 9)  # the review and approval stood on the old plan
+    tables.write(target, plan.rows)
     os.utime(
         ctx.run.p("apply-plan.tsv")
     )  # written now, even when its bytes did not change: `qa.plan_stale` compares times
     ctx.run.p("start-left.txt").write_text(
         "".join(f"{x}\n" for x in plan.start_left), encoding="utf-8"
     )
-    if changed:
-        state.clear_from(
-            ctx.run, 9
-        )  # the review and the approval stood on the old write plan
     kinds = [writeplan.classify(r) for r in plan.rows]
     return Result(
         "ok",
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T1/sc-iteration-plan-protocol/scripts/lib/snapshot.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py
--- /tmp/ic1778/p3/snap/T1/sc-iteration-plan-protocol/scripts/lib/snapshot.py	2026-12-27 19:31:54.287918686 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py	2026-12-27 19:38:23.497624804 +0000
@@ -2,7 +2,8 @@
 
 `pull` reads every configured repository (open issues, and the pull requests that are open or merged since the ending iteration
 began) and the Project's items, counts again live, and only when the second count agrees writes `snapshot/<stamp>/` and the
-TSVs and then, last, `snapshot/current`. A failed or partial pull leaves the previous snapshot current. `carryover` and `ongoing`
+TSVs and then, last, `snapshot/current`. A refused row leaves the previous snapshot and its tables as they were; a pull stopped while writing leaves no current
+snapshot, never a mix of two. `carryover` and `ongoing`
 read the current snapshot; the comments of a carried-over issue and the branch names of a repository are read live. Every call
 is a read through `lib/gh.py`. No person, repository or branch name is typed here.
 """
@@ -359,12 +360,6 @@
 
 def write_pull(run, out: dict) -> list[str]:
     """Write the new snapshot folder and the TSVs, then `snapshot/current` last. Returns the run-relative files written."""
-    snap = run.p("snapshot", out["stamp"])
-    snap.mkdir(parents=True)
-    for name, body in out["json"].items():
-        (snap / name).write_text(
-            json.dumps(body, indent=1, sort_keys=True) + "\n", encoding="utf-8"
-        )
     files = {
         "keys.tsv": out["keys"],
         "issues.tsv": out["issues"],
@@ -375,6 +370,15 @@
         "known.tsv": out["known"],
     }
     for name, rows in files.items():
+        tables.render(name, rows)  # every refusal happens before anything moves
+    snap = run.p("snapshot", out["stamp"])
+    snap.mkdir(parents=True)
+    for name, body in out["json"].items():
+        (snap / name).write_text(
+            json.dumps(body, indent=1, sort_keys=True) + "\n", encoding="utf-8"
+        )
+    run.p("snapshot", "current").unlink(missing_ok=True)
+    for name, rows in files.items():
         tables.write(run.p(name), rows)
     run.p("snapshot", "current").write_text(out["stamp"] + "\n", encoding="utf-8")
     return list(files) + ["snapshot/current"]
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T1/iteration_plan/test_apply.py tests/skills/iteration_plan/test_apply.py
--- /tmp/ic1778/p3/snap/T1/iteration_plan/test_apply.py	2026-12-27 19:31:54.301919000 +0000
+++ tests/skills/iteration_plan/test_apply.py	2026-12-27 19:38:23.504624960 +0000
@@ -839,3 +839,17 @@
     applymod.notes(run, "second")
     text = (tmp_path / "apply-notes.md").read_text(encoding="utf-8")
     assert text == "# Apply notes\nfirst\nsecond\n"
+
+
+def test_a_stopped_write_of_a_changed_write_plan_leaves_wave_9_not_ended(
+    planned, capsys, monkeypatch
+):
+    planned.p("apply-plan.tsv").write_text("another plan\n")
+    state.end_wave(planned, 9)
+
+    def stop(*args, **kwargs):
+        raise RuntimeError("stopped")
+
+    monkeypatch.setattr(tables, "write", stop)
+    assert verb(capsys, planned, "plan-writes")[0] == 2
+    assert not state.ended(planned, 9)
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T1/iteration_plan/test_assign.py tests/skills/iteration_plan/test_assign.py
--- /tmp/ic1778/p3/snap/T1/iteration_plan/test_assign.py	2026-12-27 19:31:54.301919000 +0000
+++ tests/skills/iteration_plan/test_assign.py	2026-12-27 19:38:23.504624960 +0000
@@ -269,3 +269,19 @@
         not box.p("plan", "assignment.tsv").exists()
         and not box.p("plan", "themes.tsv").exists()
     )
+
+
+def test_a_stopped_first_write_of_assign_leaves_its_wave_not_ended(
+    box, capsys, monkeypatch
+):
+    state.end_wave(box, 5)
+    state.end_wave(box, 6)
+    inp = mk({"WEB-1": {"theme": "A"}})
+    monkeypatch.setattr(assignment, "load_inputs", lambda run, cfg, facts: inp)
+
+    def stop(*args, **kwargs):
+        raise RuntimeError("stopped")
+
+    monkeypatch.setattr(tables, "write", stop)
+    assert drive(box, capsys)[0] == 2
+    assert not state.ended(box, 6)
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T1/iteration_plan/test_pull_and_refresh.py tests/skills/iteration_plan/test_pull_and_refresh.py
--- /tmp/ic1778/p3/snap/T1/iteration_plan/test_pull_and_refresh.py	2026-12-27 19:31:54.302919022 +0000
+++ tests/skills/iteration_plan/test_pull_and_refresh.py	2026-12-27 19:38:23.503624938 +0000
@@ -354,3 +354,84 @@
             ("sample-org/web", 7),
         }
     )  # a bare number is the card's own repository; a repository that is not configured is not read
+
+
+def _stop(*args, **kwargs):
+    raise RuntimeError("stopped")
+
+
+def test_a_refresh_that_fails_resumes_at_wave_1_and_the_next_one_at_wave_2(
+    world, tmp_path, monkeypatch, capsys
+):
+    run = make_run(tmp_path, world, monkeypatch)
+    for verb in ("pull", "carryover", "ongoing"):
+        assert drive(capsys, run, verb)[0] == 0
+    state.set_approval(run, "A1")
+    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(hours=3))
+    with monkeypatch.context() as m:
+        m.setattr(iterplan.snapshot, "ongoing_rows", _stop)
+        assert drive(capsys, run, "pull", "--refresh")[0] == 2
+    assert state.ended_waves(run) == []
+    assert state.load_state(run)["approval"] is None
+    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(hours=4))
+    assert drive(capsys, run, "pull", "--refresh")[0] == 0
+    assert state.ended_waves(run) == [1]
+
+
+def test_a_stopped_first_write_of_a_pull_leaves_no_wave_ended(
+    world, tmp_path, monkeypatch, capsys
+):
+    run = make_run(tmp_path, world, monkeypatch)
+    for verb in ("pull", "carryover", "ongoing"):
+        assert drive(capsys, run, verb)[0] == 0
+    monkeypatch.setattr(iterplan.snapshot, "write_pull", _stop)
+    assert drive(capsys, run, "pull")[0] == 2
+    assert state.ended_waves(run) == []
+
+
+def test_a_pull_stopped_while_writing_leaves_no_current_snapshot(
+    world, tmp_path, monkeypatch, capsys
+):
+    run = make_run(tmp_path, world, monkeypatch)
+    assert drive(capsys, run, "pull")[0] == 0
+    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(hours=1))
+    real, done = tables.write, []
+
+    def third_write_stops(path, rows, name=None):
+        if len(done) == 2:
+            _stop()
+        done.append(path)
+        return real(path, rows, name)
+
+    with monkeypatch.context() as m:
+        m.setattr(tables, "write", third_write_stops)
+        assert drive(capsys, run, "pull")[0] == 2
+    assert len(done) == 2
+    assert iterplan.snapshot.load_current(run) is None
+    for verb in ("live", "carryover"):
+        code, line = drive(capsys, run, verb)
+        assert code == 1 and "E-ITER-SNAPSHOT-COUNT" in line, line
+
+
+def test_a_refused_row_keeps_the_previous_snapshot(
+    world, tmp_path, monkeypatch, capsys
+):
+    run = make_run(tmp_path, world, monkeypatch)
+    assert drive(capsys, run, "pull")[0] == 0
+    names = ("keys", "issues", "board", "fields", "parents", "blocked-by", "known")
+    before = {n: run.p(f"{n}.tsv").read_bytes() for n in names}
+    current = run.p("snapshot", "current").read_text()
+    stamps = sorted(f.name for f in run.p("snapshot").iterdir())
+    monkeypatch.setattr(state, "utc_now", lambda: NOW + timedelta(hours=1))
+    real = tables.render
+
+    def last_table_refused(name, rows):
+        if name == "known.tsv":
+            _stop()
+        return real(name, rows)
+
+    monkeypatch.setattr(tables, "render", last_table_refused)
+    assert drive(capsys, run, "pull")[0] == 2
+    assert {n: run.p(f"{n}.tsv").read_bytes() for n in names} == before
+    assert run.p("snapshot", "current").read_text() == current
+    assert sorted(f.name for f in run.p("snapshot").iterdir()) == stamps
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T1/iteration_plan/test_select.py tests/skills/iteration_plan/test_select.py
--- /tmp/ic1778/p3/snap/T1/iteration_plan/test_select.py	2026-12-27 19:31:54.309919179 +0000
+++ tests/skills/iteration_plan/test_select.py	2026-12-27 19:38:23.503624938 +0000
@@ -291,3 +291,19 @@
 def card_text(key, **changes):
     fields = {**CARD, **changes}
     return f"## {key}\n" + "".join(f"{k}: {v}\n" for k, v in fields.items())
+
+
+def test_a_stopped_first_write_of_select_leaves_its_wave_not_ended(
+    box, capsys, monkeypatch
+):
+    state.end_wave(box, 4)
+    state.end_wave(box, 5)
+    inp = build({"WEB-1": {}})
+    monkeypatch.setattr(selection, "load_inputs", lambda run, cfg, facts: inp)
+
+    def stop(*args, **kwargs):
+        raise RuntimeError("stopped")
+
+    monkeypatch.setattr(tables, "write", stop)
+    assert drive(box, capsys)[0] == 2
+    assert not state.ended(box, 5)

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
