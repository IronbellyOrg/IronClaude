c9c88e8b7e1993db66cdf4ebce30a314aa6fffe7
Review one task for spec compliance.

Task brief: ## Task 6: Write run files whole, unfinish before rebuilding, and lock the run

Depends on: Task 5

C-0862: add one helper in `scripts/lib/state.py` that writes a file through a temporary file and a rename, and use it for every write into the run folder that replaces a file (in `iterplan.py`, `intake.py`, `live.py`, `cards.py`, `closeout.py`, `qa.py`, `qareads.py`, `apply.py`, `snapshot.py`, `gh.py`); the temporary file ends in `.tmp`, so no folder scan reads one left by a kill. K5: `read_files` in `scripts/lib/handoffs.py` skips `.tmp` files. In `build map`, call `state.clear_from(ctx.run, 7)` before the map is written. L2: in `prepare` of `scripts/lib/qa.py`, call `state.clear_from(run, 9)` after its refusals and before its first write. K1: in `_carryover` of `scripts/iterplan.py`, call `state.clear_from(ctx.run, 1)` before `carryover.tsv` is written, not after. K2: in `_ongoing`, call `state.clear_from(ctx.run, 1)` before `ongoing.tsv` is written, so a stopped write and the count failure both leave wave 1 not ended. K3: in `ruling add`, unfinish the waves the ruling feeds after `rulings.add` (`scripts/lib/rulings.py`) has passed its checks and before it appends the row: `add` takes a callback that it runs between the two, so a refused ruling still moves nothing. L1: run `tables.check_row` on the row before the callback, so a value with a line break or tab is refused before any wave is cleared. K4: in `_apply_links`, outside a dry run, call `state.clear_from(ctx.run, 4)` before `links.apply_links` writes the plan files. L5: in `_pairs`, when no candidate pair is found, call `links.apply_links(ctx.run, {}, False)` after wave 4 is unfinished and before it is ended again (N1). L3: in `approved_run` of `scripts/lib/apply.py`, call `state.clear_from(run, 11)` after the refusals and before the first run-file write; keep the approval. L6: in `_ruling_approve`, call `state.clear_from(run, 10)` after its refusals and before the row is appended to `approvals.tsv`. N2: run `tables.check_row` on the approval row before that clear. In the driver, when `--run` names a folder that holds `state.json`, take an exclusive lock on `.lock` in it inside the error handling, hold it for the whole verb (K6: until the `record.md` line is written) and print one line to the error output while waiting, so two verbs cannot give two rows one id or lose a state change. Where the standard library has no `fcntl`, run without the lock.

Covers: REQ-1778002

Acceptance criteria:
- A test stops a write between the temporary file and the rename: the old file is whole and no temporary file is left behind.
- A test holds the lock and starts a second `ruling add` on the same run: it waits, and the two rows get different ids; it fails on the unchanged code.
- A test makes the map write fail in `build map`: wave 7 is not ended.
- L2: a test runs `prepare qa` after `PLAN.md` changed on a run with a passing review: wave 9 and later are not ended.
- K1: a test stops the write of `carryover.tsv` in `carryover` on a run with later waves ended: wave 1 and every later wave are not ended.
- K2: a test stops the write of `ongoing.tsv` on a run with wave 1 ended, and another makes the row count differ: in both, wave 1 and later are not ended.
- K3: a test stops the append in `ruling add`: the waves the ruling feeds, and later ones, are not ended; a refused ruling appends no row and leaves every wave as it was.
- L1: a test adds a ruling whose value holds a line break on a run with the fed waves ended: it is refused and every wave stays as it was.
- K4: a test stops a plan-file write in `apply links` on a run with wave 4 ended: wave 4 and later are not ended.
- L3: a test repeats `apply --approved` on a run with wave 11 ended and makes it fail: wave 11 is not ended and the approval is kept.
- L5: a test runs `pairs` with no candidate pairs on a run whose link plan files hold rows: `link-dependencies.tsv`, `overlaps.tsv`, `same-owner.tsv` and `connected.tsv` hold no rows, and `questions.tsv` holds the current cards' questions (N1).
- L6: a test stops the append in `ruling approve` on a run with wave 11 ended: wave 10 and later are not ended.
- N2: a test runs `ruling approve` with a `--relayed-by` value that holds a line break on a run with wave 10 ended: it is refused, no row is appended and wave 10 stays ended.
- Files are still created readable by the owner only, and the whole iteration plan test folder passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:253
AC ids: T6.AC1 onward, in the order of the acceptance criteria.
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
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/iterplan.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 19:56:50.308024691 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py	2026-12-27 19:58:42.420467047 +0000
@@ -280,9 +280,21 @@
             {"code": "E-ITER-USAGE", "message": f"{name!r} is not a verb"},
         )
         return 2
+    held: list = []
+    try:
+        return _call(name, verb, rest, held)
+    finally:
+        for lock in held:
+            lock.close()
+
+
+def _call(name: str, verb: Verb, rest: list[str], held: list) -> int:
+    """One verb: run it, print its line, log it."""
     run = None
     try:
         args = build_parser(verb, name).parse_args(rest)
+        if args.run and (lock := state.lock_run(args.run)):
+            held.append(lock)
         if verb.needs_run:
             if not args.run:
                 raise UsageError("--run <run dir> is required")
@@ -366,6 +378,14 @@
     prior = rulings.latest(ctx.run, a.kind, a.key)
     if prior:
         rctx["before"] = prior["value"]
+    fed = [
+        int(w) for w, kinds in VOCAB["ruling_kinds_by_wave"].items() if a.kind in kinds
+    ]
+
+    def unfinish():  # a ruling clears the waves it feeds, before it is recorded
+        if fed:
+            state.clear_from(ctx.run, min(fed))
+
     row = rulings.add(
         ctx.run,
         cfg,
@@ -378,12 +398,8 @@
         ctx=rctx,
         supersedes=a.supersedes,
         now=ctx.now,
+        before_append=unfinish,
     )
-    fed = [
-        int(w) for w, kinds in VOCAB["ruling_kinds_by_wave"].items() if a.kind in kinds
-    ]
-    if fed:
-        state.clear_from(ctx.run, min(fed))  # a ruling clears the waves it feeds
     return Result(
         "ok",
         0,
@@ -533,7 +549,7 @@
     tables_read = all(ctx.run.p(n).is_file() for n in ("carryover.tsv", "ongoing.tsv"))
     state.clear_from(ctx.run, 1)  # ended again below, once both tables are rebuilt
     snapshot.write_pull(ctx.run, out)
-    ctx.run.p("refresh.md").write_text(text, encoding="utf-8")
+    state.write_file(ctx.run.p("refresh.md"), text)
     snap = snapshot.load_current(ctx.run)
     if ctx.run.p("carryover.tsv").is_file():
         tables.write(
@@ -577,8 +593,8 @@
     rows = snapshot.carryover_rows(
         ghmod.Gh(cfg), cfg, facts, snap, tables.read(ctx.run.p("board.tsv"))
     )
-    tables.write(ctx.run.p("carryover.tsv"), rows)
     state.clear_from(ctx.run, 1)
+    tables.write(ctx.run.p("carryover.tsv"), rows)
     return Result(
         "ok",
         0,
@@ -603,6 +619,7 @@
             r["in_scope"] and r["key"] == keymod_prefix(k) for r in cfg["repositories"]
         )
     )
+    state.clear_from(ctx.run, 1)  # a count that differs leaves wave 1 not ended too
     tables.write(ctx.run.p("ongoing.tsv"), rows)
     if len(rows) != open_in_scope:
         return Result(
@@ -691,7 +708,7 @@
             ongoing.get(r["key"]),
         )
         ctx.run.p(rel).parent.mkdir(parents=True, exist_ok=True)
-        ctx.run.p(rel).write_text(text, encoding="utf-8")
+        state.write_file(ctx.run.p(rel), text)
         info[r["key"]] = {
             "key": r["key"],
             "title": r["title"],
@@ -728,8 +745,8 @@
     if reused:
         ctx.run.p("cards").mkdir(parents=True, exist_ok=True)
         blocks = [reused[k] for k in sorted(reused, key=keymod.parse_key)]
-        ctx.run.p(cards.REUSED_FILE).write_text(
-            cards.reused_text(ctx.run.id, blocks), encoding="utf-8"
+        state.write_file(
+            ctx.run.p(cards.REUSED_FILE), cards.reused_text(ctx.run.id, blocks)
         )
         manifest += [
             {"key": k, "input_file": info[k]["input"], "batch": cards.REUSED}
@@ -772,7 +789,7 @@
                 {"message": str(exc)},
             )
         ctx.run.p("prompts").mkdir(exist_ok=True)
-        ctx.run.p(prompt_rel).write_text(prompt, encoding="utf-8")
+        state.write_file(ctx.run.p(prompt_rel), prompt)
         jobs.append((wid, prompt_rel, stub_rel, [it["input"] for it in items]))
     tables.write(ctx.run.p("manifest.tsv"), manifest)
     return Result(
@@ -872,7 +889,7 @@
     except ValueError as exc:
         return Result("failed", 1, {"message": str(exc)})
     ctx.run.p("prompts").mkdir(exist_ok=True)
-    ctx.run.p(f"prompts/{wid}.md").write_text(prompt, encoding="utf-8")
+    state.write_file(ctx.run.p(f"prompts/{wid}.md"), prompt)
     return None
 
 
@@ -889,7 +906,7 @@
     if cur.is_file() and cur.read_text(encoding="utf-8").startswith(
         "Status: complete\n"
     ):
-        base.write_text(cur.read_text(encoding="utf-8"), encoding="utf-8")
+        state.write_file(base, cur.read_text(encoding="utf-8"))
     if not base.is_file():
         return Result(
             "failed",
@@ -995,6 +1012,7 @@
     shutil.rmtree(ctx.run.p("stubs", "plan", "links"), ignore_errors=True)
     if not found:
         tables.write(ctx.run.p("plan", "pairs.tsv"), [])
+        links.apply_links(ctx.run, {}, False)  # no judged pair: empty the old ones
         state.end_wave(ctx.run, 4)  # no pairs, no report to check
         return Result(
             "ok",
@@ -1014,8 +1032,9 @@
         for p in ordered
     }
     ctx.run.p("plan", "links").mkdir(parents=True, exist_ok=True)
-    ctx.run.p("plan", "links", "sigs.json").write_text(
-        json.dumps({"issues": isig, "pairs": psig}), encoding="utf-8"
+    state.write_file(
+        ctx.run.p("plan", "links", "sigs.json"),
+        json.dumps({"issues": isig, "pairs": psig}),
     )
     tables.write(
         ctx.run.p("plan", "pairs.tsv"),
@@ -1086,7 +1105,7 @@
                 {"message": str(exc)},
             )
         prompt_rel = f"prompts/{wid}.md"
-        ctx.run.p(prompt_rel).write_text(prompt, encoding="utf-8")
+        state.write_file(ctx.run.p(prompt_rel), prompt)
         jobs.append((wid, prompt_rel, stub_rel, input_rels))
     return Result(
         "ok",
@@ -1170,6 +1189,8 @@
             1,
             {"message": "the link reports are not complete: run check links first"},
         )
+    if not ctx.args.dry_run:
+        state.clear_from(ctx.run, 4)
     changed = links.apply_links(ctx.run, got["pairs"], ctx.args.dry_run)
     if not ctx.args.dry_run:
         state.end_wave(ctx.run, 4)
@@ -1306,9 +1327,9 @@
     ctx.run.p("plan").mkdir(exist_ok=True)
     blob = workmap.dumps(data)
     mp = ctx.run.p("plan", "map.json")
-    mp.write_bytes(blob)
     state.clear_from(ctx.run, 7)
-    ctx.run.p("PLAN.md").write_text(plan, encoding="utf-8")
+    state.write_file(mp, blob)
+    state.write_file(ctx.run.p("PLAN.md"), plan)
     c = data["counts"]
     return Result(
         "ok",
@@ -1397,7 +1418,7 @@
             stale.unlink()  # a person or story that left the plan has no file
     for rel, text in files.items():
         ctx.run.p(rel).parent.mkdir(parents=True, exist_ok=True)
-        ctx.run.p(rel).write_text(text, encoding="utf-8")
+        state.write_file(ctx.run.p(rel), text)
     return Result(
         "ok",
         0,
@@ -1488,9 +1509,9 @@
         "live-drift.md"
     )  # the drift as text, one line each; absent when the read is clean
     if lines:
-        drift_file.write_text(
+        state.write_file(
+            drift_file,
             "# Drift since the snapshot\n\n" + "".join(f"- {ln}\n" for ln in lines),
-            encoding="utf-8",
         )
     else:
         drift_file.unlink(missing_ok=True)
@@ -1553,8 +1574,8 @@
     if changed:
         state.clear_from(ctx.run, 9)  # the review and approval stood on the old plan
     tables.write(target, plan.rows)
-    ctx.run.p("start-left.txt").write_text(
-        "".join(f"{x}\n" for x in plan.start_left), encoding="utf-8"
+    state.write_file(
+        ctx.run.p("start-left.txt"), "".join(f"{x}\n" for x in plan.start_left)
     )
     qa.record_inputs(ctx.run)  # last: what the plan was built from
     kinds = [writeplan.classify(r) for r in plan.rows]
@@ -1703,7 +1724,7 @@
             1,
             {"problems": len(problems), "first": problems[0]},
         )
-    run.p("approval-brief.md").write_text(text, encoding="utf-8")
+    state.write_file(run.p("approval-brief.md"), text)
     line = brief.approval_line(run)
     return Result(
         "wait",
@@ -1816,19 +1837,19 @@
         tables.read(run.p("approvals.tsv")) if run.p("approvals.tsv").is_file() else []
     )
     aid = f"A{len(existing) + 1}"
-    tables.append(
-        run.p("approvals.tsv"),
-        {
-            "id": aid,
-            "time": a.at,
-            "approver": a.by,
-            "plan_code": code,
-            "line": parsed["line"],
-            "channel": a.channel,
-            "relayed_by": a.relayed_by.strip(),
-            "without": ",".join(parsed["without"]),
-        },
-    )
+    row = {
+        "id": aid,
+        "time": a.at,
+        "approver": a.by,
+        "plan_code": code,
+        "line": parsed["line"],
+        "channel": a.channel,
+        "relayed_by": a.relayed_by.strip(),
+        "without": ",".join(parsed["without"]),
+    }
+    tables.check_row("approvals.tsv", row)  # a refused row unfinishes nothing
+    state.clear_from(run, 10)
+    tables.append(run.p("approvals.tsv"), row)
     state.end_wave(run, 10)
     state.set_approval(run, aid)
     return Result(
@@ -1950,7 +1971,7 @@
     values = closeout.values_for(run, a.stop or None)
     block = closeout.render_block(values)
     if a.final:
-        run.p("result.md").write_text(block, encoding="utf-8")
+        state.write_file(run.p("result.md"), block)
     resume = state.next_wave(run)
     kv = {
         "run": run.id,
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/apply.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/apply.py	2026-12-27 19:56:50.303024582 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py	2026-12-27 19:58:42.426467178 +0000
@@ -69,7 +69,7 @@
     old = mark.read_text(encoding="utf-8").strip() if mark.is_file() else ""
     if old and old != code and run.p(LOG).is_file():
         run.p(LOG).rename(run.p(f"apply-log.{old}.tsv"))
-    mark.write_text(code + "\n", encoding="utf-8")
+    state.write_file(mark, code + "\n")
 
 
 def outcomes(run: state.Run) -> dict:
@@ -248,7 +248,7 @@
         lines.append(f"- {r['action id']} {r['story key']} {r['kind']}: {d} {extra}")
     kinds = "write already-correct left-alone drift restricted closed off".split()
     counts = {k: sum(v[1] == k for v in verdicts) for k in kinds}
-    run.p(DRY).write_text("\n".join(lines) + "\n", encoding="utf-8")
+    state.write_file(run.p(DRY), "\n".join(lines) + "\n")
     return {"rows": len(rows), **{k.replace("-", "_"): v for k, v in counts.items()}}
 
 
@@ -584,6 +584,7 @@
     keep, out = filtered(all_rows, cfg, approval)
     project = project_of(g, cfg, facts)
     line = render.fenced(approval["line"], 500)
+    state.clear_from(run, 11)  # the approval stays; the wave ends again on success
     notes(run, f"\n## {state.iso(now)} approval {approval['id']}\n\nThe line: {line}\n")
     for r, why in out:
         notes(run, f"- not run: {r['action id']} {r['story key']} {r['kind']}: {why}")
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/cards.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/cards.py	2026-12-27 19:56:50.303024582 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py	2026-12-27 19:56:50.455027889 +0000
@@ -446,7 +446,7 @@
     """Write a stub for a worker and keep a copy under `stubs/`: the checker compares the filled file with that copy."""
     for base in (run.p(rel), run.p("stubs", rel)):
         base.parent.mkdir(parents=True, exist_ok=True)
-        base.write_text(text, encoding="utf-8")
+        state.write_file(base, text)
 
 
 def batch_state(run: state.Run, stub_rel: str) -> tuple[str, str | None]:
@@ -539,4 +539,4 @@
     f = run.p(rel)
     head, sep, rest = f.read_text(encoding="utf-8").partition("\n")
     if head != "Status: complete":
-        f.write_text("Status: complete" + sep + rest, encoding="utf-8")
+        state.write_file(f, "Status: complete" + sep + rest)
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/closeout.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/closeout.py	2026-12-27 19:56:50.304024604 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py	2026-12-27 19:56:50.460027998 +0000
@@ -191,5 +191,5 @@
     """`status --final`: the record's first line `Status: complete`, and wave 13 ended."""
     head, sep, rest = state.record_text(run).partition("\n")
     if head != "Status: complete":
-        run.p("record.md").write_text("Status: complete" + sep + rest, encoding="utf-8")
+        state.write_file(run.p("record.md"), "Status: complete" + sep + rest)
     state.end_wave(run, FINAL_WAVE)
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/gh.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/gh.py	2026-12-27 19:56:50.303024582 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py	2026-12-27 19:56:50.514029173 +0000
@@ -21,6 +21,8 @@
 from email.utils import parsedate_to_datetime
 from pathlib import Path
 
+from . import state
+
 TRIES = 3
 TIMEOUT_SECONDS = 60
 with open(
@@ -623,7 +625,7 @@
                         4,
                     )
             file = Path(args[5])
-            file.write_text(input_text, encoding="utf-8")
+            state.write_file(file, input_text)
             os.chmod(file, 0o600)
         if self.validate_write(args, tmp_dir) != call_name:
             raise GhError(
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/handoffs.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/handoffs.py	2026-12-27 19:56:50.304024604 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py	2026-12-27 19:56:50.525029412 +0000
@@ -297,7 +297,7 @@
     for folder in FOLDERS:
         if (base / folder).is_dir():
             for f in sorted((base / folder).iterdir()):
-                if f.is_file():
+                if f.is_file() and f.suffix != ".tmp":
                     out[f"handoff/{folder}/{f.name}"] = f.read_text(encoding="utf-8")
     if (base / "stories.json").is_file():
         out["handoff/stories.json"] = (base / "stories.json").read_text(
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/intake.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/intake.py	2026-12-27 19:56:50.304024604 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py	2026-12-27 19:56:54.382113337 +0000
@@ -359,8 +359,8 @@
 
 # ---------------------------------------------------------------- writing the run
 def write_facts(run: state.Run, facts: dict) -> None:
-    run.p("facts.json").write_text(
-        json.dumps(facts, indent=2, sort_keys=True) + "\n", encoding="utf-8"
+    state.write_file(
+        run.p("facts.json"), json.dumps(facts, indent=2, sort_keys=True) + "\n"
     )
 
 
@@ -370,7 +370,7 @@
     run = state.create_run(
         Path(cfg["run_root"]).expanduser(), facts["iteration"]["title"], now
     )
-    run.p("config.lock.json").write_bytes(Path(loaded["path"]).read_bytes())
+    state.write_file(run.p("config.lock.json"), Path(loaded["path"]).read_bytes())
     text = (SKILL_BASE / "templates" / "record.md").read_text(encoding="utf-8")
     for k, v in {
         "built_at": state.iso(now),
@@ -381,6 +381,6 @@
         "models": f"session={session_model}; workers and reviewers: none started",
     }.items():
         text = text.replace("{{RF_PLACEHOLDER:%s}}" % k, v)
-    run.p("record.md").write_text(text, encoding="utf-8")
+    state.write_file(run.p("record.md"), text)
     write_facts(run, facts)
     return run
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/links.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/links.py	2026-12-27 19:56:50.303024582 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/links.py	2026-12-27 19:56:50.524029391 +0000
@@ -248,9 +248,7 @@
     issues = {**kept.get("issues", {}), **old_issue}
     pairs = {**kept.get("pairs", {}), **old_pair}
     kept_file.parent.mkdir(parents=True, exist_ok=True)
-    kept_file.write_text(
-        json.dumps({"issues": issues, "pairs": pairs}), encoding="utf-8"
-    )
+    state.write_file(kept_file, json.dumps({"issues": issues, "pairs": pairs}))
     return issues, pairs
 
 
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/live.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/live.py	2026-12-27 19:56:50.304024604 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py	2026-12-27 19:56:54.383113359 +0000
@@ -363,8 +363,8 @@
         "drift": drift_lines,
         "plan_digest": _digest(run),
     }
-    (folder / f"{stamp}.json").write_text(
-        json.dumps(doc, indent=2, sort_keys=True) + "\n", encoding="utf-8"
+    state.write_file(
+        folder / f"{stamp}.json", json.dumps(doc, indent=2, sort_keys=True) + "\n"
     )
     return [f"live/{stamp}.tsv", f"live/{stamp}.json"]
 
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/qa.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/qa.py	2026-12-27 19:56:50.304024604 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py	2026-12-27 19:58:42.423467112 +0000
@@ -60,7 +60,7 @@
 
 def record_inputs(run: state.Run) -> None:
     """Written by `plan-writes` after the write plan itself, so a stop leaves a record that does not match."""
-    run.p(INPUTS).write_text(json.dumps(plan_inputs(run)) + "\n", encoding="utf-8")
+    state.write_file(run.p(INPUTS), json.dumps(plan_inputs(run)) + "\n")
 
 
 def plan_stale(run: state.Run) -> str | None:
@@ -203,12 +203,13 @@
         raise QaRefused("E-ITER-LIVE-STALE", reason, 4)
     n = next_round(run, recheck)
     text = candidate_text(run)
+    state.clear_from(run, 9)  # a new round must pass before the wave counts again
     live_files = qareads.run_reads(run, cfg, g)
     report_rel, cand_rel, prompt_rel = rel(n)
     for stale in rel(2) if n == 1 else ():  # a new first round drops an old re-check
         run.p(stale).unlink(missing_ok=True)
     run.p("prompts").mkdir(exist_ok=True)
-    run.p(cand_rel).write_text(text, encoding="utf-8")
+    state.write_file(run.p(cand_rel), text)
     stub = (TEMPLATES / "qa-report.md").read_text(encoding="utf-8")
     machine = {
         "m_round": str(n),
@@ -230,7 +231,7 @@
         "RUN_FILES": bullet(READS["run_files"]),
         "CHECKS": checks.strip(),
     }
-    run.p(prompt_rel).write_text(cards.fill_prompt(template, values), encoding="utf-8")
+    state.write_file(run.p(prompt_rel), cards.fill_prompt(template, values))
     return {"round": n, "candidate": cand_rel, "worker": f"qa-plan-r{n}"}
 
 
@@ -256,7 +257,7 @@
         raise QaRefused("", f"{len(bad)} problem(s), first: {bad[0]}", 1)
     if not text.startswith("Status: complete\n"):
         flipped = "Status: complete\n" + text.split("\n", 1)[1]
-        run.p(report_rel).write_text(flipped, encoding="utf-8")
+        state.write_file(run.p(report_rel), flipped)
     if verdict_of(text) == "PASS":
         state.end_wave(run, 9)
     hard = sum(f["grade"] == "blocking" for f in findings)
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/qareads.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qareads.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/qareads.py	2026-12-27 19:56:50.304024604 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qareads.py	2026-12-27 19:56:50.469028194 +0000
@@ -103,5 +103,5 @@
         out += ["", f"### {key}", cards._data("comments", text)]
     path = run.p("qa", "live", "plan", "reads.md")
     path.parent.mkdir(parents=True, exist_ok=True)
-    path.write_text("\n".join(out) + "\n", encoding="utf-8")
+    state.write_file(path, "\n".join(out) + "\n")
     return ["qa/live/plan/reads.md"]
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/rulings.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/rulings.py	2026-12-27 19:56:50.304024604 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py	2026-12-27 19:58:42.430467265 +0000
@@ -238,6 +238,7 @@
     ctx: dict | None = None,
     supersedes: str = "",
     now: datetime | None = None,
+    before_append=None,
 ) -> dict:
     """Append one ruling; returns the row. Refuses with E-ITER-RULING-INVALID (exit 2; exit 4 for a missing approver quote)."""
     ctx = ctx or {}
@@ -288,5 +289,8 @@
         "by": who,
         "supersedes": supersedes,
     }
+    tables.check_row(FILE, row)  # a refused row unfinishes nothing
+    if before_append:
+        before_append()
     tables.append(run.p(FILE), row)
     return row
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/snapshot.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/snapshot.py	2026-12-27 19:56:50.305024626 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py	2026-12-27 19:58:07.719710470 +0000
@@ -17,7 +17,7 @@
 
 from . import gh as ghmod
 from . import keys as keymod
-from . import render, tables
+from . import render, state, tables
 
 SKILL_BASE = Path(__file__).resolve().parents[2]
 with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
@@ -386,13 +386,11 @@
     snap = run.p("snapshot", out["stamp"])
     snap.mkdir(parents=True)
     for name, body in out["json"].items():
-        (snap / name).write_text(
-            json.dumps(body, indent=1, sort_keys=True) + "\n", encoding="utf-8"
-        )
+        state.write_file(snap / name, json.dumps(body, indent=1, sort_keys=True) + "\n")
     run.p("snapshot", "current").unlink(missing_ok=True)
     for name, rows in files.items():
         tables.write(run.p(name), rows)
-    run.p("snapshot", "current").write_text(out["stamp"] + "\n", encoding="utf-8")
+    state.write_file(run.p("snapshot", "current"), out["stamp"] + "\n")
     return list(files) + ["snapshot/current"]
 
 
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/state.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
--- /tmp/ic1778/p3/snap/T6/sc-iteration-plan-protocol/scripts/lib/state.py	2026-12-27 19:56:50.305024626 +0000
+++ src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py	2026-12-27 19:56:54.382113337 +0000
@@ -12,6 +12,8 @@
 import json
 import os
 import re
+import sys
+import tempfile
 from datetime import datetime, timezone
 from pathlib import Path
 
@@ -96,10 +98,40 @@
 
 
 # ---------------------------------------------------------------- the waves
+def write_file(path, data) -> None:
+    """Replace a run file whole: a temporary file (mode 0600, ending `.tmp`), then a rename."""
+    path = Path(path)
+    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".write-", suffix=".tmp")
+    try:
+        with os.fdopen(fd, "wb") as fh:
+            fh.write(data.encode("utf-8") if isinstance(data, str) else data)
+        os.replace(tmp, path)
+    finally:
+        if os.path.exists(tmp):
+            os.unlink(tmp)
+
+
+def lock_run(folder):
+    """Hold `.lock` of a run folder until the returned file is closed, so two verbs never read and write it at once.
+    None for a folder that is not a run, and where the standard library has no `fcntl`."""
+    try:
+        import fcntl
+    except ImportError:
+        return None
+    if not (Path(folder) / "state.json").is_file():
+        return None
+    fh = open(Path(folder) / ".lock", "a", encoding="utf-8")
+    try:
+        fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
+    except BlockingIOError:
+        sys.stderr.write("iterplan: waiting for another step on this run to finish\n")
+        sys.stderr.flush()
+        fcntl.flock(fh, fcntl.LOCK_EX)
+    return fh
+
+
 def save_state(run: Run, state: dict) -> None:
-    tmp = run.p("state.json.tmp")
-    tmp.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
-    os.replace(tmp, run.p("state.json"))
+    write_file(run.p("state.json"), json.dumps(state, indent=2, sort_keys=True) + "\n")
 
 
 def load_state(run: Run) -> dict:
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/iteration_plan/test_checks_cards_buckets_links.py tests/skills/iteration_plan/test_checks_cards_buckets_links.py
--- /tmp/ic1778/p3/snap/T6/iteration_plan/test_checks_cards_buckets_links.py	2026-12-27 19:56:50.310024734 +0000
+++ tests/skills/iteration_plan/test_checks_cards_buckets_links.py	2026-12-27 19:58:07.555706895 +0000
@@ -669,3 +669,32 @@
     titles = {"WEB-12": "a", "WEB-13": "b"}
     found = links.candidate_pairs(keys, titles, {"WEB-12": text}, {})
     assert bool(found) is referred
+
+
+def test_a_stopped_link_write_leaves_wave_4_not_ended(box, capsys, monkeypatch):
+    to_links_wave(box, capsys)
+    fill_report(box)
+    assert box.drive(capsys, "check links")[0] == 0
+    state.end_wave(box.run, 4)
+    real = tables.write
+
+    def last_link_file_stops(path, *args, **kwargs):
+        if str(path).endswith("connected.tsv"):
+            raise RuntimeError("stopped")
+        return real(path, *args, **kwargs)
+
+    monkeypatch.setattr(links.tables, "write", last_link_file_stops)
+    assert box.drive(capsys, "apply links")[0] == 2
+    assert not state.ended(box.run, 4)
+
+
+def test_pairs_with_no_candidate_empties_the_old_link_files(box, capsys):
+    assert to_links_wave(box, capsys, related=False)[0] == 0
+    old = box.run.p("plan", "link-dependencies.tsv")
+    header = old.read_text()
+    old.write_text(header + "left over\n")
+    assert box.drive(capsys, "pairs")[0] == 0
+    assert old.read_text() == header
+    for name in ("overlaps", "same-owner", "connected"):
+        assert len(box.run.p("plan", f"{name}.tsv").read_text().splitlines()) == 1
+    assert box.run.p("plan", "questions.tsv").is_file()
diff -ru -x __pycache__ /tmp/ic1778/p3/snap/T6/iteration_plan/test_map.py tests/skills/iteration_plan/test_map.py
--- /tmp/ic1778/p3/snap/T6/iteration_plan/test_map.py	2026-12-27 19:56:50.310024734 +0000
+++ tests/skills/iteration_plan/test_map.py	2026-12-27 19:58:07.550706786 +0000
@@ -803,3 +803,21 @@
     values = {"ONE": "see {{TWO}} and {{NOBODY}}", "TWO": "x"}
     out = planrecord.fill("a {{ONE}} b {{TWO}}", values)
     assert out == "a see {{TWO}} and {{NOBODY}} b x"
+
+
+def test_a_stopped_map_write_leaves_wave_7_not_ended(box, capsys, monkeypatch):
+    state.end_wave(box, 6)
+    inp = mkmap({"WEB-1": story("lou")})
+    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)
+    assert drive(box, capsys)[0] == 0
+    state.end_wave(box, 7)
+    real = state.write_file
+
+    def map_write_stops(path, data):
+        if str(path).endswith("map.json"):
+            raise RuntimeError("stopped")
+        return real(path, data)
+
+    monkeypatch.setattr(state, "write_file", map_write_stops)
+    assert drive(box, capsys)[0] == 2
+    assert not state.ended(box, 7)
Only in tests/skills/iteration_plan: test_run_writes.py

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
