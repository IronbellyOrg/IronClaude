f7a7bdb30fe3067acc75f7c1d6a20d899f58af98
Review one task for spec compliance.

Task brief: ## Task 26: Build close and return (wave 13) and the status verb

Depends on: Task 4, Task 7, Task 8, Task 25

Extend `iterplan.py` with `status [--final]`; create `<skill>/templates/build/status.md` and `<skill>/templates/build/result.md` (class B). Implement design section 12: `status` runs every end check, says where to resume and writes one new `status/<stamp>.md` from live reads per call (the design lists the status verb under I-1 and per-call status reports under I-3 and contradicts itself, design-spec.md lines 110, 459, 925 and 927; build the verb with one report per call and record the choice in the result file); `status --final` closes the run, writes the record line "ClickUp: not called (not built in this version)" (the config loader already accepts `clickup_skill`), flips `record.md`'s first line last, releases the lock, and prints the nine-key block rendered from `templates/build/result.md` as the last output (keys `run`, `wave`, `outcome`, `plan`, `board`, `published`, `escalations`, `stop`, `next`); the block never names an agent or model. Outcome rules: `complete` when nothing waits on a person; `partial` with one-sentence `escalations` and a `next`, and with the escalation `wave <n> is not built` for each of waves 8, 11 and 12 in I-1 (their `ends_<wave>()` hold from the intake lines of Task 8); `stopped` with the `stop` code. `board` counts only written, unchanged, closed, restricted and mismatches, and no `left-alone` row counts as written, unchanged or a mismatch. Waits print no block and end with one line starting `DECISION NEEDED:`. Create `test_render_status.py` (it includes the check that `render.py` output holds no em dash and no bare issue number) and `tests/skills/test_iteration_plan_return_contract.py` with fixtures `normal.md`, `partial.md` and `early_stop.md`.

Acceptance criteria:
- `test_iteration_plan_return_contract.py` shows exactly nine keys in order, the block printed last and once, `partial` with the three `wave <n> is not built` escalations for an I-1 run whose `record.md` came from a real `intake`, `stopped` carrying its `E-ITER` code, a usage stop and `E-ITER-NOT-A-PERSON-SESSION` printing no block, and `clickup_skill` set to `none`, to an uninstalled skill and to a default each leaving the single line "ClickUp: not called" with the outcome unchanged.
- `test_render_status.py` shows no bare issue number and no em dash in `status` and `render.py` output, and a new status file per call.
- The block's `plan` is the 12-hex plan code or null.

AC ids (source order):
T26.AC1: `test_iteration_plan_return_contract.py` shows exactly nine keys in order, the block printed last and once, `partial` with the three `wave <n> is not built` escalations for an I-1 run whose `record.md` came from a real `intake`, `stopped` carrying its `E-ITER` code, a usage stop and `E-ITER-NOT-A-PERSON-SESSION` printing no block, and `clickup_skill` set to `none`, to an uninstalled skill and to a default each leaving the single line "ClickUp: not called" with the outcome unchanged.
T26.AC2: `test_render_status.py` shows no bare issue number and no em dash in `status` and `render.py` output, and a new status file per call.
T26.AC3: The block's `plan` is the 12-hex plan code or null.
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: f7a7bdb30fe3067acc75f7c1d6a20d899f58af98
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index c14d6512d..45155e957 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -29,6 +29,7 @@ from lib import (  # noqa: E402
     assignment,
     brief,
     cards,
+    closeout,
     config,
     intake,
     links,
@@ -79,6 +80,7 @@ class Result:
     errors: list = field(default_factory=list)
     extra: dict = field(default_factory=dict)
     wait: str = ""                                # exit 5: the one DECISION NEEDED line
+    block: str = ""                               # the result block (`status`): printed last, after the ITERPLAN line
     run: object = None                            # a verb that makes or reopens the run (intake) hands it to the driver
 
 
@@ -144,10 +146,12 @@ def line(verb: str, status: str, kv: dict) -> str:
     return " ".join(["ITERPLAN", verb, status] + [f"{k}={fmt_value(v)}" for k, v in kv.items()])
 
 
-def emit(verb: str, status: str, kv: dict, wait: str = "") -> None:
+def emit(verb: str, status: str, kv: dict, wait: str = "", block: str = "") -> None:
     sys.stdout.write(line(verb, status, kv) + "\n")
     if wait:
         sys.stdout.write(wait.rstrip("\n") + "\n")
+    if block:                                       # the result block is the last output, and printed once
+        sys.stdout.write(block.rstrip("\n") + "\n")
     sys.stdout.flush()
 
 
@@ -279,7 +283,7 @@ def main(argv: list[str] | None = None) -> int:
     kv = dict(result.kv)
     if run:
         kv.setdefault("run", run.id)
-    emit(name, result.status, kv, result.wait)
+    emit(name, result.status, kv, result.wait, result.block)
     try:
         _finish(run, verb, result, held)
     except KNOWN_ERRORS + (OSError,) as exc:
@@ -1245,5 +1249,58 @@ def _approve(ctx: Ctx, cfg: dict) -> Result:
 register("ruling approve", _ruling_approve, 10, _ruling_approve_args)
 
 
+# ---------------------------------------------------------------- close and return (wave 13) and the status report
+def _status_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument("--final", action="store_true", help="close the run: the ClickUp record line, result.md, the record's first line last, the lock released")
+    p.add_argument("--stop", default="", help="an E-ITER code of a stop: print its result block (for a stop before any run, leave --run out)")
+
+
+def _status_inputs(ctx: Ctx, run: state.Run) -> tuple:
+    """(config, facts) of a run, or (None, None) when the run has not got far enough to hold them: a report is still written."""
+    sub = Ctx(ctx.args, run, ctx.session, ctx.now)
+    try:
+        return sub.config(), _facts(sub)
+    except (state.StateError, OSError, ValueError, KeyError):
+        return None, None
+
+
+def _write_status(ctx: Ctx, run: state.Run, values: dict) -> str:
+    cfg, facts = _status_inputs(ctx, run)
+    path, stamp = closeout.new_status_path(run, ctx.now)
+    path.write_text(closeout.status_text(run, cfg, facts, values, closeout.held_waves(run), stamp, state.iso(ctx.now)), encoding="utf-8")
+    return f"status/{path.name}"
+
+
+def _status(ctx: Ctx) -> Result:
+    """`status`: every end check, where the run resumes, a new `status/<stamp>.md` from a live read, and the result block last. `--final` closes the run.
+    One report per call (the design lists the verb under I-1 and per-call reports under I-3; this build writes one per call)."""
+    a = ctx.args
+    if a.stop in closeout.WAIT_CODES:                                                       # a wait prints no block and ends in one DECISION NEEDED line
+        return Result("wait", 5, {"code": a.stop}, wait=closeout.wait_line(a.stop))
+    if a.stop and not closeout.prints_block(a.stop):
+        return Result("stopped", 2, {"code": a.stop, "message": "this stop prints no result block"})
+    if not a.run:
+        if not a.stop or a.final:
+            raise UsageError("--run <run dir> is required (only `--stop <code>` without --final may leave it out, for a stop before any run)")
+        values = closeout.values_for(None, a.stop)
+        return Result("ok", 0, {"outcome": "stopped", "stop": a.stop}, block=closeout.render_block(values))
+    run = state.open_run(a.run)
+    if a.final:
+        first = closeout.values_for(run, a.stop or None)
+        run.p("result.md").write_text(closeout.render_block(first), encoding="utf-8")        # ends_13 needs it beside the record's flipped first line
+        closeout.close(run, ctx.session)
+    values = closeout.values_for(run, a.stop or None)
+    block = closeout.render_block(values)
+    if a.final:
+        run.p("result.md").write_text(block, encoding="utf-8")
+    report = _write_status(ctx, run, values)
+    kv = {"run": run.id, "outcome": values["outcome"], "wave": "none" if values["wave"] is None else values["wave"], "plan": values["plan"] or "none",
+          "report": report, "final": "yes" if a.final else "no", "next": values["next"] or "none"}
+    return Result("ok", 0, kv, block=block)
+
+
+register("status", _status, None, _status_args, needs_run=False)
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
new file mode 100644
index 000000000..5e99468a1
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
@@ -0,0 +1,274 @@
+"""Wave 13 and the `status` verb (design section 12): the end checks, where a run resumes, what waits on a person, the status report and the
+result block of nine keys that every stop and every `status` prints last. Standard library only.
+
+The block never names an agent or a model. A usage stop and `E-ITER-NOT-A-PERSON-SESSION` print no block.
+"""
+from __future__ import annotations
+
+import json
+import re
+from pathlib import Path
+from types import SimpleNamespace
+
+from . import gh as ghmod
+from . import keys as keymod
+from . import live, planrecord, render, review, snapshot, state, tables
+
+TEMPLATES = state.SKILL_BASE / "templates" / "build"
+BLOCK_KEYS = ("run", "wave", "outcome", "plan", "board", "published", "escalations", "stop", "next")
+OUTCOMES = ("complete", "partial", "stopped")
+NO_BLOCK = ("E-ITER-NOT-A-PERSON-SESSION", "E-ITER-USAGE")
+BOARD_KEYS = ("written", "unchanged", "closed", "restricted", "mismatches")
+# apply-journal.tsv state -> board count; `left-alone` is never written, unchanged or a mismatch, so it counts nowhere
+JOURNAL_COUNT = {"verified": "written", "already-correct": "unchanged", "skipped-closed": "closed", "restricted": "restricted", "drift": "mismatches", "failed": "mismatches"}
+CLICKUP_LINE = "ClickUp: not called (not built in this version)"
+NEXT_UNBUILT = "install a later increment of the skill, then resume this run"
+
+
+with open(state.SKILL_BASE / "data" / "error-codes.json", encoding="utf-8") as _fh:
+    CODES = {c["code"]: c for c in json.load(_fh)["codes"]}
+WAIT_CODES = tuple(code for code, entry in CODES.items() if entry["exit"] == 5)        # the waits that carry a code: they print no block
+
+
+def prints_block(code: str | None) -> bool:
+    """Every stop prints the block, last and once, except a usage stop, a session that is not a person's and a wait (a wait ends in one DECISION NEEDED line)."""
+    return code not in NO_BLOCK and code not in WAIT_CODES
+
+
+def wait_line(code: str) -> str:
+    entry = CODES.get(code, {})
+    return f"DECISION NEEDED: {code} waits for a person ({entry.get('when', 'see the error table')}): {entry.get('effect', 'wait for the approver')}."
+
+
+# ---------------------------------------------------------------- what the run holds
+def held_waves(run: state.Run) -> dict:
+    """{wave: its end check holds}; a check that cannot read its files does not hold."""
+    out = {}
+    for w in state.WAVES:
+        try:
+            out[w] = bool(state.ENDS[w](run))
+        except (state.StateError, tables.TablesError, OSError, ValueError, KeyError):
+            out[w] = False
+    return out
+
+
+def last_wave(held: dict) -> int | None:
+    """The last wave reached: the end checks of every wave up to it hold (a later wave that holds on its own, by an unbuilt line, does not count)."""
+    last = None
+    for w in state.WAVES:
+        if not held[w]:
+            break
+        last = w
+    return last
+
+
+def unbuilt_waves(run: state.Run) -> list:
+    return [w for w in state.UNBUILT_WAVES if state.has_unbuilt_line(run, w)]
+
+
+def plan_code_or_none(run: state.Run) -> str | None:
+    return state.plan_code(run) if run.p("plan", "map.json").is_file() else None
+
+
+def published(run: state.Run) -> str | None:
+    folder = run.p("publish")
+    subs = sorted(p.name for p in folder.iterdir() if p.is_dir()) if folder.is_dir() else []
+    return f"publish/{subs[0]}" if subs else None
+
+
+def board_counts(run: state.Run) -> dict:
+    """The five counts of the apply journal: written, unchanged, closed, restricted and mismatches. A journal row `left-alone` counts nowhere."""
+    counts = dict.fromkeys(BOARD_KEYS, 0)
+    p = run.p("apply-journal.tsv")
+    if p.is_file():
+        lines = p.read_text(encoding="utf-8").splitlines()
+        head = lines[0].split("\t") if lines else []
+        if "state" in head:
+            i = head.index("state")
+            for ln in lines[1:]:
+                cells = ln.split("\t")
+                if len(cells) > i and cells[i] in JOURNAL_COUNT:
+                    counts[JOURNAL_COUNT[cells[i]]] += 1
+    return counts
+
+
+def stop_of(run: state.Run, forced: str | None = None) -> str | None:
+    if forced:
+        return forced
+    stopped = state.load_state(run).get("stopped")
+    return stopped["code"] if stopped else None
+
+
+def escalations(run: state.Run, held: dict) -> list:
+    """[(one sentence "<item>: <why it waits and the one next step>", the next action)] in the order a person meets them."""
+    out: list = []
+    wave, reason = state.next_wave(run)
+    code = plan_code_or_none(run)
+    if wave is not None and wave not in state.UNBUILT_WAVES:
+        if wave == 10:
+            action = "run `brief`, read it, then record the approver's exact line with `ruling approve`"
+            out.append((f"approval: the approver has not answered plan code {code or 'none yet'}: {action}.", action))
+        else:
+            action = f"run the verbs of wave {wave} and check again with `status`"
+            out.append((f"wave {wave} has not ended ({reason}): {action}.", action))
+    rows = review.blocking_rows(run) if run.p("qa").is_dir() else []
+    if rows:
+        names = ", ".join(f"{r['target']}:{r['lid']}" for r in rows)
+        action = f"fix {names} with rulings and a rebuild, then run a new review round"
+        out.append((f"review rows {names} count as missing, safety or data-loss and are not resolved: {action}.", action))
+    for n in unbuilt_waves(run):
+        out.append((f"wave {n} is not built: this version of the skill ends before it, so it waits for a later increment: {NEXT_UNBUILT}.", NEXT_UNBUILT))
+    return out
+
+
+def outcome_of(stop: str | None, items: list) -> str:
+    return "stopped" if stop else ("partial" if items else "complete")
+
+
+def values_for(run: state.Run | None, stop: str | None = None) -> dict:
+    """The nine values of the block for a run (or for a stop before any run)."""
+    if run is None:
+        return {"run": None, "wave": None, "outcome": "stopped", "plan": None, "board": dict.fromkeys(BOARD_KEYS, 0), "published": None, "escalations": [],
+                "stop": stop, "next": "fix the cause the message names, then run the command again"}
+    held = held_waves(run)
+    stop = stop_of(run, stop)
+    items = [] if stop else escalations(run, held)
+    nxt = None
+    if stop:
+        nxt = "reinstall the skill if a file changed, then start a new run with intake" if stop == "E-ITER-OVERWRITE-REFUSED" else "fix the cause the message names, then resume"
+    elif items:
+        nxt = next((a for t, a in items if a != NEXT_UNBUILT), items[0][1])
+    return {"run": run.id, "wave": last_wave(held), "outcome": outcome_of(stop, items), "plan": plan_code_or_none(run), "board": board_counts(run),
+            "published": published(run), "escalations": [t for t, _ in items], "stop": stop, "next": nxt}
+
+
+# ---------------------------------------------------------------- the block
+def scalar(value) -> str:
+    if value is None:
+        return "null"
+    if isinstance(value, bool):
+        return "true" if value else "false"
+    if isinstance(value, int):
+        return str(value)
+    return json.dumps(str(value), ensure_ascii=False)
+
+
+def render_block(values: dict) -> str:
+    """The nine keys, in order, rendered from templates/build/result.md; no wide dash and no bare issue number leaves it."""
+    tpl = (TEMPLATES / "result.md").read_text(encoding="utf-8")
+    board = "{" + ", ".join(f"{k}: {int(values['board'][k])}" for k in BOARD_KEYS) + "}"
+    fields = {"RUN": scalar(values["run"]), "WAVE": scalar(values["wave"]), "OUTCOME": values["outcome"], "PLAN": scalar(values["plan"]), "BOARD": board,
+              "PUBLISHED": scalar(values["published"]), "ESCALATIONS": "[" + ", ".join(scalar(e) for e in values["escalations"]) + "]",
+              "STOP": scalar(values["stop"]), "NEXT": scalar(values["next"])}
+    for k, v in fields.items():
+        tpl = tpl.replace("{{%s}}" % k, v)
+    return render.check_text(clean(tpl))
+
+
+def clean(text: str) -> str:
+    """Owner-facing text: no wide dash, no `#123`, no `PR 123` outside a full reference."""
+    text = text.replace(render.EM_DASH, "-").replace(render.EN_DASH, "-")
+    text = re.sub(r"(?<![A-Za-z0-9._/-])#(\d+)", r"number \1", text)
+    return re.sub(r"(?<!/)\bPR (\d+)", r"pull request \1", text)
+
+
+# ---------------------------------------------------------------- the status report
+def end_check_table(run: state.Run, held: dict) -> str:
+    rows = [[w, "yes" if held[w] else "no", "not built in this version" if state.has_unbuilt_line(run, w) else ""] for w in state.WAVES]
+    return planrecord.table(["Wave", "End check holds", "Note"], rows)
+
+
+def review_lines(run: state.Run) -> str:
+    if not run.p("qa").is_dir():
+        return "No review round has been prepared."
+    out = []
+    for target in review.TARGETS:
+        info = review.loop_state(run, target)
+        out.append(f"{target}: {review.status_word(run, target)}, {info['rounds']} rounds, open rows that count as missing, safety or data-loss: "
+                   f"{', '.join(b['lid'] for b in info['blocking']) or 'none'}")
+    return planrecord.bullets(out)
+
+
+def approval_lines(run: state.Run) -> str:
+    p = run.p("approvals.tsv")
+    rows = tables.read(p) if p.is_file() else []
+    current = [r for r in rows if r["plan_hash"] == state.plan_hash(run)]
+    if not rows:
+        return "No approval is recorded."
+    if current:
+        return f"Approved by {current[-1]['approver']} on {current[-1]['time']} for plan code {current[-1]['plan_code']}, which is the plan code now."
+    return f"The last approval is for plan code {rows[-1]['plan_code']}; the plan code now is {state.plan_code(run)}, so it no longer matches."
+
+
+def live_text(run: state.Run, cfg: dict | None, facts: dict | None, stamp: str) -> str:
+    """One fresh read of GitHub against the plan; a read that cannot run says so and the report is still written."""
+    if cfg is None or not run.p("keys.tsv").is_file() or live.missing_plan_files(run):
+        return "No live read: the plan files it compares with are not built yet."
+    try:
+        got = live.read(run, cfg, facts, ghmod.Gh(cfg), stamp)
+        baseline = live.previous_projection(run)
+        keys = [r["key"] for r in got["rows"]]
+        lines = live.drift(baseline if baseline is not None else live.snapshot_projection(run, keys), got["rows"], got["new_issues"])
+    except (ghmod.GhError, snapshot.SnapshotError, tables.TablesError, keymod.KeysError, OSError, KeyError, ValueError) as exc:
+        return f"The live read failed: {getattr(exc, 'message', None) or exc}"
+    return f"{len(keys)} stories read now; {len(lines)} differences from what the plan stands on.\n\n" + planrecord.bullets(lines)
+
+
+def status_text(run: state.Run, cfg: dict | None, facts: dict | None, values: dict, held: dict, stamp: str, read_at: str) -> str:
+    wave, reason = state.next_wave(run)
+    where = "Nothing is left to resume." if wave is None else f"Resume at wave {wave} ({reason})."
+    tpl = (TEMPLATES / "status.md").read_text(encoding="utf-8")
+    shown = {"RUN_ID": run.id, "READ_AT": read_at, "OUTCOME": values["outcome"], "WHERE": where, "CHECKS": end_check_table(run, held), "REVIEWS": review_lines(run),
+             "APPROVAL": approval_lines(run), "LIVE": live_text(run, cfg, facts, stamp), "ESCALATIONS": planrecord.bullets(values["escalations"])}
+    for k, v in shown.items():
+        tpl = tpl.replace("{{%s}}" % k, v)
+    text = clean(tpl)
+    try:
+        shim = SimpleNamespace(cfg=cfg, keys={r["key"]: r for r in tables.read(run.p("keys.tsv"))} if run.p("keys.tsv").is_file() else {})
+        return planrecord.finish(shim, text) if cfg else render.check_text(text)
+    except render.RenderError as exc:
+        return clean(text) + f"\n\n(owner-facing check: {exc.message})\n"
+
+
+def new_status_path(run: state.Run, now) -> tuple[Path, str]:
+    """`status/<stamp>.md`, one new file per call: a second call in the same second takes the next number."""
+    folder = run.p("status")
+    folder.mkdir(exist_ok=True)
+    stamp = now.strftime("%Y%m%dT%H%M%SZ")
+    n, name = 1, stamp
+    while (folder / f"{name}.md").exists():
+        n += 1
+        name = f"{stamp}-{n}"
+    return folder / f"{name}.md", name
+
+
+# ---------------------------------------------------------------- closing the run
+def close(run: state.Run, session: str) -> None:
+    """`status --final`: the ClickUp line (once), then the record's first line last, then the lock. The caller writes `result.md` before and after."""
+    holder = state.lock_holder(run)
+    if holder is None:
+        return
+    if holder["session"] != session and not state.load_state(run).get("stopped"):
+        raise state.StateError("E-ITER-RUN-LOCKED", "another session holds this run; resume with --take-over", 4)
+    if not any(ln.startswith("ClickUp:") for ln in state.record_text(run).split("\n")):
+        state.append_record(run, CLICKUP_LINE)
+    text = state.record_text(run)
+    head, sep, rest = text.partition("\n")
+    if head != "Status: complete":
+        run.p("record.md").write_text("Status: complete" + sep + rest, encoding="utf-8")
+    state.release_lock(run)
+
+
+def parse_block(text: str) -> dict:
+    """The nine keys of the last yaml block of a text (a small reader for the block this module writes, used by tests and the contract)."""
+    blocks = re.findall(r"```yaml\n(.*?)```", text, re.S)
+    if not blocks:
+        raise ValueError("no yaml block")
+    lines = blocks[-1].splitlines()
+    if lines[0] != "iteration_plan_return:":
+        raise ValueError("the block needs the single root key")
+    out = {}
+    for ln in lines[1:]:
+        k, _, v = ln.strip().partition(": ")
+        out[k] = v
+    return out
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/result.md b/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/result.md
new file mode 100644
index 000000000..47e0d46b6
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/result.md
@@ -0,0 +1,12 @@
+```yaml
+iteration_plan_return:
+  run: {{RUN}}
+  wave: {{WAVE}}
+  outcome: {{OUTCOME}}
+  plan: {{PLAN}}
+  board: {{BOARD}}
+  published: {{PUBLISHED}}
+  escalations: {{ESCALATIONS}}
+  stop: {{STOP}}
+  next: {{NEXT}}
+```
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/status.md b/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/status.md
new file mode 100644
index 000000000..6aa1ecece
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/templates/build/status.md
@@ -0,0 +1,29 @@
+# Status of run {{RUN_ID}}
+
+Read at: {{READ_AT}}
+
+Outcome: {{OUTCOME}}
+
+## Where it resumes
+
+{{WHERE}}
+
+## End checks
+
+{{CHECKS}}
+
+## Reviews
+
+{{REVIEWS}}
+
+## Approval
+
+{{APPROVAL}}
+
+## Live read
+
+{{LIVE}}
+
+## Waiting on a person
+
+{{ESCALATIONS}}
diff --git a/tests/skills/fixtures/iteration_plan_return/early_stop.md b/tests/skills/fixtures/iteration_plan_return/early_stop.md
new file mode 100644
index 000000000..d81a94362
--- /dev/null
+++ b/tests/skills/fixtures/iteration_plan_return/early_stop.md
@@ -0,0 +1,14 @@
+A stop before any run was made: the team file is missing.
+
+```yaml
+iteration_plan_return:
+  run: null
+  wave: null
+  outcome: stopped
+  plan: null
+  board: {written: 0, unchanged: 0, closed: 0, restricted: 0, mismatches: 0}
+  published: null
+  escalations: []
+  stop: "E-ITER-CONFIG-MISSING"
+  next: "fix the cause the message names, then run the command again"
+```
diff --git a/tests/skills/fixtures/iteration_plan_return/normal.md b/tests/skills/fixtures/iteration_plan_return/normal.md
new file mode 100644
index 000000000..d96d2d366
--- /dev/null
+++ b/tests/skills/fixtures/iteration_plan_return/normal.md
@@ -0,0 +1,14 @@
+A run that finished with nothing waiting on a person (a later increment than I-1: the unbuilt waves are built).
+
+```yaml
+iteration_plan_return:
+  run: "iteration-4-20261212-0600"
+  wave: 13
+  outcome: complete
+  plan: "0a1b2c3d4e5f"
+  board: {written: 14, unchanged: 3, closed: 1, restricted: 0, mismatches: 0}
+  published: "publish/plans"
+  escalations: []
+  stop: null
+  next: null
+```
diff --git a/tests/skills/fixtures/iteration_plan_return/partial.md b/tests/skills/fixtures/iteration_plan_return/partial.md
new file mode 100644
index 000000000..900affa67
--- /dev/null
+++ b/tests/skills/fixtures/iteration_plan_return/partial.md
@@ -0,0 +1,14 @@
+An I-1 run closed with `status --final`: three waves are not built in this version, so the outcome is partial.
+
+```yaml
+iteration_plan_return:
+  run: "iteration-4-20261212-0600"
+  wave: 12
+  outcome: partial
+  plan: "0a1b2c3d4e5f"
+  board: {written: 0, unchanged: 0, closed: 0, restricted: 0, mismatches: 0}
+  published: null
+  escalations: ["wave 8 is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run.", "wave 11 is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run.", "wave 12 is not built: this version of the skill ends before it, so it waits for a later increment: install a later increment of the skill, then resume this run."]
+  stop: null
+  next: "install a later increment of the skill, then resume this run"
+```
diff --git a/tests/skills/iteration_plan/test_render_status.py b/tests/skills/iteration_plan/test_render_status.py
new file mode 100644
index 000000000..44b4a0b33
--- /dev/null
+++ b/tests/skills/iteration_plan/test_render_status.py
@@ -0,0 +1,101 @@
+"""The owner-facing text of `status` and of `render.py` (design section 7, REQ 8.5, and section 12): an issue is always `<repository> #<number> (<title>)`,
+no dash wider than a hyphen appears, and every `status` call writes a new report from a live read."""
+import iterplan  # noqa: E402
+import pytest
+from lib import closeout, intake, render, state  # noqa: E402
+
+from .snapworld import issue
+from .test_ongoing_live import live_box as live_run  # noqa: E402,F401
+from .test_ongoing_live import world  # noqa: E402,F401
+
+EM, EN = chr(0x2014), chr(0x2013)
+
+
+@pytest.fixture
+def live_box(live_run):  # noqa: F811
+    """The live-read run, with the unbuilt-wave lines of the record that a real intake writes."""
+    intake.ensure_unbuilt_lines(live_run)
+    return live_run
+
+
+def status(run, capsys, *extra):
+    code = iterplan.main(["status", "--run", str(run.path), "--session", "s1", *extra])
+    return code, capsys.readouterr().out
+
+
+def report_files(run):
+    return sorted(run.p("status").glob("*.md")) if run.p("status").is_dir() else []
+
+
+# ---------------------------------------------------------------- render.py
+def test_an_issue_and_a_pull_request_are_always_named_in_full():
+    assert render.issue_ref("sample-org/web", 12, "Fix the  total\n today") == "sample-org/web #12 (Fix the total today)"
+    assert render.pr_ref("sample-org/web", 7, "Tidy") == "sample-org/web PR 7 (Tidy)"
+    for text in (render.issue_ref("sample-org/web", 12, "Fix"), render.pr_ref("sample-org/web", 7, "Tidy")):
+        assert render.problems(text) == [] and render.check_text(text) == text
+
+
+@pytest.mark.parametrize("text,fragment", [
+    (f"a wide dash {EM} here", "a dash wider than a hyphen"),
+    (f"a range 1{EN}2", "a dash wider than a hyphen"),
+    ("see #12 for it", "a bare issue number"),
+    ("see PR 7 for it", "a bare pull request number"),
+    ("sample-org/web #12 (Fix) and #13", "a bare issue number"),                              # a good reference does not excuse another bare number
+])
+def test_text_with_a_wide_dash_or_a_bare_number_is_refused(text, fragment):
+    assert any(fragment in p for p in render.problems(text))
+    with pytest.raises(render.RenderError):
+        render.check_text(text)
+
+
+def test_a_time_is_shown_in_the_configured_zone_with_its_label():
+    assert render.time_label("2026-12-12T05:56:00Z", "Europe/Lisbon").startswith("2026-12-12 05:56 ") and "(Europe/Lisbon)" in render.time_label("2026-12-12T05:56:00Z", "Europe/Lisbon")
+    assert render.problems(render.time_label("2026-12-12T05:56:00Z", "Asia/Tokyo")) == []
+
+
+# ---------------------------------------------------------------- the status report
+def test_every_status_call_writes_a_new_report_from_a_live_read_and_prints_the_block(world, live_box, capsys):  # noqa: F811
+    code, out = status(live_box, capsys)
+    assert code == 0 and out.rstrip().endswith("```") and len(report_files(live_box)) == 1
+    first = report_files(live_box)[0].read_text(encoding="utf-8")
+    for heading in ("# Status of run", "## Where it resumes", "## End checks", "## Reviews", "## Approval", "## Live read", "## Waiting on a person"):
+        assert heading in first, heading
+    assert "stories read now" in first and "| Wave | End check holds | Note |" in first and "not built in this version" in first
+    assert "No approval is recorded." in first and "No review round has been prepared." in first
+    code, out = status(live_box, capsys)
+    code, out2 = status(live_box, capsys)
+    assert len(report_files(live_box)) == 3 and len({f.name for f in report_files(live_box)}) == 3                  # a new file per call, even in the same second
+    assert report_files(live_box)[0].read_text(encoding="utf-8") == first                                         # an earlier report is never rewritten
+
+
+def test_the_report_and_the_block_hold_no_wide_dash_and_no_bare_issue_number(world, live_box, capsys):  # noqa: F811
+    world.issues["sample-org/web"][0] = issue(12, ["lou-sample"], title=f"Fix the total {EM} see #99 and PR 7")
+    code, out = status(live_box, capsys)
+    report = report_files(live_box)[0].read_text(encoding="utf-8")
+    assert code == 0
+    for text in (report, out):
+        assert render.problems(text) == [], render.problems(text)
+        assert EM not in text and EN not in text
+
+
+def test_a_live_read_that_fails_is_said_in_the_report_and_the_report_is_still_written(world, live_box, capsys, monkeypatch):  # noqa: F811
+    def broken(*a, **k):
+        raise closeout.ghmod.GhError("E-ITER-GH-READ", "a GitHub read failed 3 times: gh api (HTTP 500)", 3)
+
+    monkeypatch.setattr(closeout.live, "read", broken)
+    code, out = status(live_box, capsys)
+    assert code == 0 and "The live read failed:" in report_files(live_box)[0].read_text(encoding="utf-8")
+
+
+def test_a_run_without_the_plan_files_says_there_is_no_live_read(world, live_box, capsys):  # noqa: F811
+    live_box.p("plan", "assignment.tsv").unlink()
+    code, out = status(live_box, capsys)
+    assert code == 0 and "No live read: the plan files it compares with are not built yet." in report_files(live_box)[0].read_text(encoding="utf-8")
+
+
+def test_status_says_where_the_run_resumes_and_what_waits_on_a_person(world, live_box, capsys):  # noqa: F811
+    code, out = status(live_box, capsys)
+    report = report_files(live_box)[0].read_text(encoding="utf-8")
+    wave, reason = state.next_wave(live_box)
+    assert f"Resume at wave {wave} ({reason})." in report
+    assert "wave 8 is not built" in report and "wave 11 is not built" in report and "wave 12 is not built" in report
diff --git a/tests/skills/test_iteration_plan_return_contract.py b/tests/skills/test_iteration_plan_return_contract.py
new file mode 100644
index 000000000..9878f75ee
--- /dev/null
+++ b/tests/skills/test_iteration_plan_return_contract.py
@@ -0,0 +1,234 @@
+"""The result block of the iteration planning skill (design section 12, REQ 12.4): one root key, exactly nine keys, printed last and once.
+
+Every check is a function of a text, so each negative test breaks one thing in a copy and asserts that the same check raises. The real `status`
+verb is run on a run made by a real `intake` (a fake `gh`, as in tests/skills/iteration_plan/test_intake.py): its block passes the same check.
+"""
+from __future__ import annotations
+
+import re
+import sys
+from pathlib import Path
+
+import pytest
+import yaml
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SKILL = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+import iterplan  # noqa: E402
+from lib import closeout, state  # noqa: E402
+
+from .iteration_plan.test_intake import engine, intake, runs, world  # noqa: E402,F401
+
+FIXTURES = Path(__file__).resolve().parent / "fixtures" / "iteration_plan_return"
+ROOT_KEY = "iteration_plan_return"
+KEYS = ["run", "wave", "outcome", "plan", "board", "published", "escalations", "stop", "next"]
+BOARD = ["written", "unchanged", "closed", "restricted", "mismatches"]
+OUTCOMES = {"complete", "partial", "stopped"}
+FENCE = re.compile(r"```yaml\n(.*?)```", re.DOTALL)
+NAMES_AN_AGENT = re.compile(r"\b(claude|sonnet|opus|haiku|iterplan-worker|agent|model)\b", re.I)
+
+
+def check_block(text: str, *, last: bool = True) -> dict:
+    """Parse the last yaml block; with last=True nothing but whitespace may follow it and it must be the only one."""
+    blocks = FENCE.findall(text)
+    assert blocks, "no yaml block"
+    if last:
+        assert len(blocks) == 1, "more than one yaml block"
+        assert text.rstrip().endswith("```"), "text after the block"
+    data = yaml.safe_load(blocks[-1])
+    assert list(data) == [ROOT_KEY], "the block needs the single root key"
+    body = data[ROOT_KEY]
+    assert list(body) == KEYS, f"keys must be exactly {KEYS}, got {list(body)}"
+    assert body["outcome"] in OUTCOMES, "outcome is not complete, partial or stopped"
+    assert body["run"] is None or (isinstance(body["run"], str) and body["run"])
+    if body["run"] is None:
+        assert body["outcome"] == "stopped" and body["wave"] is None, "only a stop may precede the run"
+    assert body["wave"] is None or (isinstance(body["wave"], int) and not isinstance(body["wave"], bool) and 0 <= body["wave"] <= 13)
+    assert body["plan"] is None or (isinstance(body["plan"], str) and re.fullmatch(r"[0-9a-f]{12}", body["plan"])), "plan is the 12 hex plan code or null"
+    assert isinstance(body["board"], dict) and list(body["board"]) == BOARD
+    assert all(isinstance(v, int) and not isinstance(v, bool) and v >= 0 for v in body["board"].values())
+    assert body["published"] is None or (isinstance(body["published"], str) and body["published"])
+    assert isinstance(body["escalations"], list) and all(isinstance(e, str) and ": " in e for e in body["escalations"]), "an escalation is `<item>: <one sentence>`"
+    assert body["stop"] is None or (isinstance(body["stop"], str) and body["stop"].startswith("E-ITER-"))
+    assert (body["outcome"] == "stopped") == (body["stop"] is not None), "stop holds a code exactly when the outcome is stopped"
+    if body["outcome"] == "partial":
+        assert body["escalations"] and isinstance(body["next"], str) and body["next"], "a partial outcome has escalations and a next action"
+    if body["outcome"] == "complete":
+        assert body["escalations"] == [] and body["next"] is None
+    assert body["next"] is None or isinstance(body["next"], str)
+    assert not NAMES_AN_AGENT.search(blocks[-1]), "the block never names an agent or a model"
+    assert not re.search(f"[{chr(0x2013)}{chr(0x2014)}]", blocks[-1]), "no dash wider than a hyphen"
+    return body
+
+
+def fixture(name: str) -> str:
+    return (FIXTURES / f"{name}.md").read_text(encoding="utf-8")
+
+
+# ---------------------------------------------------------------- the fixtures
+@pytest.mark.parametrize("name,outcome", [("normal", "complete"), ("partial", "partial"), ("early_stop", "stopped")])
+def test_each_fixture_is_a_block_of_nine_keys_in_order(name, outcome):
+    assert check_block(fixture(name))["outcome"] == outcome
+
+
+def test_the_partial_fixture_names_the_three_unbuilt_waves_and_the_early_stop_has_no_run():
+    body = check_block(fixture("partial"))
+    assert [e.split(":")[0] for e in body["escalations"]] == ["wave 8 is not built", "wave 11 is not built", "wave 12 is not built"]
+    stop = check_block(fixture("early_stop"))
+    assert stop["run"] is None and stop["wave"] is None and stop["plan"] is None and stop["stop"] == "E-ITER-CONFIG-MISSING"
+
+
+@pytest.mark.parametrize("name,change,why", [
+    ("normal", lambda t: t.replace("  wave: 13\n", ""), "keys must be exactly"),
+    ("normal", lambda t: t.replace("  outcome: complete\n", "  outcome: complete\n  extra: 1\n"), "keys must be exactly"),
+    ("normal", lambda t: t.replace("wave: 13\n  outcome: complete\n  plan:", "outcome: complete\n  wave: 13\n  plan:"), "keys must be exactly"),
+    ("normal", lambda t: t.replace("iteration_plan_return", "other_return"), "single root key"),
+    ("normal", lambda t: t.replace("outcome: complete", "outcome: done"), "outcome is not"),
+    ("normal", lambda t: t.replace('"0a1b2c3d4e5f"', '"0a1b2c"'), "12 hex"),
+    ("normal", lambda t: t.replace("mismatches: 0", "mismatches: -1"), ""),
+    ("normal", lambda t: t.replace("written: 14, ", ""), ""),
+    ("normal", lambda t: t.rstrip() + "\n\nAnd a closing remark.\n", "text after the block"),
+    ("normal", lambda t: t + "\n" + FENCE.findall(t)[0].join(["```yaml\n", "```\n"]), "more than one yaml block"),
+    ("partial", lambda t: t.replace('stop: null', 'stop: "E-ITER-CONFIG-INVALID"'), "exactly when the outcome is stopped"),
+    ("partial", lambda t: t.replace('next: "install a later increment of the skill, then resume this run"', "next: null"), "has escalations and a next action"),
+    ("partial", lambda t: t.replace('escalations: ["wave 8', 'escalations: ["", "wave 8'), "<item>"),
+    ("partial", lambda t: t.replace("this run.", "this run, agent sonnet.", 1), "never names an agent or a model"),
+    ("partial", lambda t: t.replace("is not built:", f"is not built {chr(0x2014)}", 1), ""),
+    ("early_stop", lambda t: t.replace("outcome: stopped", "outcome: partial"), ""),
+    ("early_stop", lambda t: t.replace('stop: "E-ITER-CONFIG-MISSING"', "stop: null"), ""),
+])
+def test_a_broken_copy_of_a_fixture_fails_the_same_check(name, change, why):
+    broken = change(fixture(name))
+    assert broken != fixture(name)
+    with pytest.raises((AssertionError, KeyError, yaml.YAMLError)) as err:
+        check_block(broken)
+    assert why in str(err.value)
+
+
+# ---------------------------------------------------------------- the real verb on a run made by a real intake
+def status(capsys, run_dir, *extra):
+    code = iterplan.main(["status", "--run", str(run_dir), "--session", "s1", *extra])
+    return code, capsys.readouterr().out
+
+
+def made_run(world, engine, tmp_path, capsys, edit=None):  # noqa: F811
+    code, line, _ = intake(capsys, tmp_path, edit=edit)
+    assert code == 0, line
+    return state.open_run(runs(tmp_path)[0])
+
+
+def test_status_of_an_i1_run_is_partial_with_the_three_unbuilt_waves_and_the_block_is_last_and_once(world, engine, tmp_path, capsys):  # noqa: F811
+    run = made_run(world, engine, tmp_path, capsys)
+    code, out = status(capsys, run.path)
+    assert code == 0 and out.count("iteration_plan_return:") == 1 and out.rstrip().endswith("```")
+    lines = out.splitlines()
+    assert lines[0].startswith("ITERPLAN status ok ") and sum(ln.startswith("ITERPLAN ") for ln in lines) == 1
+    body = check_block(out[out.index("```yaml"):])
+    assert body["run"] == run.id and body["outcome"] == "partial" and body["stop"] is None and body["wave"] == 0 and body["plan"] is None
+    unbuilt = [e for e in body["escalations"] if re.match(r"wave (8|11|12) is not built", e)]
+    assert [e.split(":")[0] for e in unbuilt] == ["wave 8 is not built", "wave 11 is not built", "wave 12 is not built"]
+    assert body["escalations"][0].startswith("wave 1 has not ended") and body["board"] == dict.fromkeys(BOARD, 0) and body["published"] is None
+
+
+def test_the_plan_is_the_12_hex_plan_code_once_a_map_exists_and_null_before(world, engine, tmp_path, capsys):  # noqa: F811
+    run = made_run(world, engine, tmp_path, capsys)
+    assert check_block(status(capsys, run.path)[1])["plan"] is None
+    run.p("plan").mkdir(exist_ok=True)
+    run.p("plan", "map.json").write_text('{"stories": {}}', encoding="utf-8")
+    body = check_block(status(capsys, run.path)[1])
+    assert body["plan"] == state.plan_code(run) and re.fullmatch(r"[0-9a-f]{12}", body["plan"])
+
+
+def test_a_stopped_run_prints_its_code(world, engine, tmp_path, capsys):  # noqa: F811
+    run = made_run(world, engine, tmp_path, capsys)
+    st = state.load_state(run)
+    st["stopped"] = {"code": "E-ITER-OVERWRITE-REFUSED", "reason": "installed file changed during a worker wave: x"}
+    state.save_state(run, st)
+    code, out = status(capsys, run.path)
+    body = check_block(out[out.index("```yaml"):])
+    assert code == 0 and body["outcome"] == "stopped" and body["stop"] == "E-ITER-OVERWRITE-REFUSED" and body["escalations"] == [] and "reinstall" in body["next"]
+
+
+def test_a_stop_named_on_the_command_line_prints_its_block_with_or_without_a_run(world, engine, tmp_path, capsys):  # noqa: F811
+    code = iterplan.main(["status", "--stop", "E-ITER-CONFIG-MISSING"])
+    out = capsys.readouterr().out
+    body = check_block(out[out.index("```yaml"):])
+    assert code == 0 and body["run"] is None and body["outcome"] == "stopped" and body["stop"] == "E-ITER-CONFIG-MISSING"
+    run = made_run(world, engine, tmp_path, capsys)
+    code, out = status(capsys, run.path, "--stop", "E-ITER-GH-AUTH")
+    assert check_block(out[out.index("```yaml"):])["stop"] == "E-ITER-GH-AUTH" and check_block(out[out.index("```yaml"):])["run"] == run.id
+
+
+def test_a_usage_stop_and_a_session_that_is_not_a_person_print_no_block(world, engine, tmp_path, capsys):  # noqa: F811
+    for argv in (["status"], ["status", "--bogus"], ["status", "--final"], ["status", "--stop", "E-ITER-NOT-A-PERSON-SESSION"],
+                 ["status", "--run", "/nowhere/at/all", "--stop", "E-ITER-NOT-A-PERSON-SESSION"]):
+        code = iterplan.main(argv)
+        out = capsys.readouterr().out
+        assert code == 2 and "iteration_plan_return" not in out and "```" not in out, argv
+    assert closeout.prints_block("E-ITER-CONFIG-MISSING") and not closeout.prints_block("E-ITER-USAGE") and not closeout.prints_block("E-ITER-NOT-A-PERSON-SESSION")
+
+
+@pytest.mark.parametrize("code_word", ["E-ITER-REVIEW-CAP", "E-ITER-ROLE-UNRESOLVED"])
+def test_a_wait_prints_no_block_and_ends_with_one_decision_needed_line(code_word, world, engine, tmp_path, capsys):  # noqa: F811
+    run = made_run(world, engine, tmp_path, capsys)
+    for argv in (["status", "--stop", code_word], ["status", "--run", str(run.path), "--stop", code_word, "--session", "s1"]):
+        code = iterplan.main(argv)
+        out = capsys.readouterr().out
+        lines = out.rstrip().splitlines()
+        assert code == 5 and "iteration_plan_return" not in out and "```" not in out, argv
+        assert lines[0].startswith("ITERPLAN status wait ") and lines[-1].startswith("DECISION NEEDED:") and code_word in lines[-1]
+        assert sum(ln.startswith("DECISION NEEDED:") for ln in lines) == 1
+    assert closeout.WAIT_CODES == ("E-ITER-ROLE-UNRESOLVED", "E-ITER-REVIEW-CAP") and not closeout.prints_block("E-ITER-REVIEW-CAP")
+    assert closeout.prints_block("E-ITER-GH-AUTH")                                           # a stop that is not a wait still prints its block
+
+
+def test_final_closes_the_run_writes_the_result_and_prints_the_block_last(world, engine, tmp_path, capsys):  # noqa: F811
+    run = made_run(world, engine, tmp_path, capsys)
+    code, out = status(capsys, run.path, "--final")
+    assert code == 0 and out.rstrip().endswith("```") and out.count("iteration_plan_return:") == 1
+    body = check_block(out[out.index("```yaml"):])
+    assert body["outcome"] == "partial"
+    record = run.p("record.md").read_text(encoding="utf-8")
+    assert record.split("\n", 1)[0] == "Status: complete" and record.count("ClickUp: not called (not built in this version)") == 1
+    assert not run.p("run.lock").exists() and state.ENDS[13](run)
+    assert check_block(run.p("result.md").read_text(encoding="utf-8")) == body
+    code, again = status(capsys, run.path, "--final")                                      # closing twice changes nothing
+    assert code == 0 and check_block(again[again.index("```yaml"):]) == body
+    assert run.p("record.md").read_text(encoding="utf-8").count("ClickUp: not called") == 1
+
+
+@pytest.mark.parametrize("name,edit", [
+    ("none", lambda raw: raw.update(clickup_skill="none")),
+    ("an uninstalled skill", lambda raw: raw.update(clickup_skill="iteration-clickup-never-installed")),
+    ("the default", lambda raw: None),
+])
+def test_clickup_skill_none_uninstalled_or_default_leaves_one_not_called_line_and_the_same_outcome(name, edit, world, engine, tmp_path, capsys):  # noqa: F811
+    run = made_run(world, engine, tmp_path, capsys, edit=edit)
+    before = check_block(status(capsys, run.path)[1])
+    code, out = status(capsys, run.path, "--final")
+    assert code == 0
+    body = check_block(out[out.index("```yaml"):])
+    lines = [ln for ln in run.p("record.md").read_text(encoding="utf-8").split("\n") if ln.startswith("ClickUp:")]
+    assert len(lines) == 1 and lines[0].startswith("ClickUp: not called")
+    assert body["outcome"] == before["outcome"] == "partial" and body["escalations"] == before["escalations"]
+
+
+def test_the_board_counts_only_written_unchanged_closed_restricted_and_mismatches_and_no_left_alone_row(world, engine, tmp_path, capsys):  # noqa: F811
+    run = made_run(world, engine, tmp_path, capsys)
+    rows = ["verified"] * 3 + ["already-correct"] * 2 + ["skipped-closed", "restricted", "drift", "failed"] + ["left-alone"] * 4 + ["intent"]
+    run.p("apply-journal.tsv").write_text("action id\tstate\tnote\n" + "".join(f"a-{i}\t{s}\tn\n" for i, s in enumerate(rows)), encoding="utf-8")
+    body = check_block(status(capsys, run.path)[1])
+    assert body["board"] == {"written": 3, "unchanged": 2, "closed": 1, "restricted": 1, "mismatches": 2}
+
+
+def test_complete_is_the_outcome_only_when_nothing_waits_on_a_person():
+    assert closeout.outcome_of(None, []) == "complete" and closeout.outcome_of(None, [("x: y", "z")]) == "partial" and closeout.outcome_of("E-ITER-X", []) == "stopped"
+    values = {"run": "r", "wave": 13, "outcome": "complete", "plan": "0a1b2c3d4e5f", "board": dict.fromkeys(BOARD, 0), "published": None, "escalations": [], "stop": None,
+              "next": None}
+    assert check_block(closeout.render_block(values))["outcome"] == "complete"
+
+
+def test_the_block_template_is_a_class_b_template_with_only_its_markers():
+    text = (SKILL / "templates" / "build" / "result.md").read_text(encoding="utf-8")
+    assert sorted(re.findall(r"\{\{([A-Z]+)\}\}", text)) == sorted(k.upper() for k in KEYS) and "@@" not in text and "RF_PLACEHOLDER" not in text


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 97b6cbcf5..45155e957 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -1275,6 +1275,8 @@ def _status(ctx: Ctx) -> Result:
     """`status`: every end check, where the run resumes, a new `status/<stamp>.md` from a live read, and the result block last. `--final` closes the run.
     One report per call (the design lists the verb under I-1 and per-call reports under I-3; this build writes one per call)."""
     a = ctx.args
+    if a.stop in closeout.WAIT_CODES:                                                       # a wait prints no block and ends in one DECISION NEEDED line
+        return Result("wait", 5, {"code": a.stop}, wait=closeout.wait_line(a.stop))
     if a.stop and not closeout.prints_block(a.stop):
         return Result("stopped", 2, {"code": a.stop, "message": "this stop prints no result block"})
     if not a.run:
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
index 22ede32c9..5e99468a1 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py
@@ -25,9 +25,19 @@ CLICKUP_LINE = "ClickUp: not called (not built in this version)"
 NEXT_UNBUILT = "install a later increment of the skill, then resume this run"
 
 
+with open(state.SKILL_BASE / "data" / "error-codes.json", encoding="utf-8") as _fh:
+    CODES = {c["code"]: c for c in json.load(_fh)["codes"]}
+WAIT_CODES = tuple(code for code, entry in CODES.items() if entry["exit"] == 5)        # the waits that carry a code: they print no block
+
+
 def prints_block(code: str | None) -> bool:
-    """Every stop prints the block, last and once, except a usage stop and a session that is not a person's."""
-    return code not in NO_BLOCK
+    """Every stop prints the block, last and once, except a usage stop, a session that is not a person's and a wait (a wait ends in one DECISION NEEDED line)."""
+    return code not in NO_BLOCK and code not in WAIT_CODES
+
+
+def wait_line(code: str) -> str:
+    entry = CODES.get(code, {})
+    return f"DECISION NEEDED: {code} waits for a person ({entry.get('when', 'see the error table')}): {entry.get('effect', 'wait for the approver')}."
 
 
 # ---------------------------------------------------------------- what the run holds
diff --git a/tests/skills/test_iteration_plan_return_contract.py b/tests/skills/test_iteration_plan_return_contract.py
index a3f49d79d..9878f75ee 100644
--- a/tests/skills/test_iteration_plan_return_contract.py
+++ b/tests/skills/test_iteration_plan_return_contract.py
@@ -169,6 +169,20 @@ def test_a_usage_stop_and_a_session_that_is_not_a_person_print_no_block(world, e
     assert closeout.prints_block("E-ITER-CONFIG-MISSING") and not closeout.prints_block("E-ITER-USAGE") and not closeout.prints_block("E-ITER-NOT-A-PERSON-SESSION")
 
 
+@pytest.mark.parametrize("code_word", ["E-ITER-REVIEW-CAP", "E-ITER-ROLE-UNRESOLVED"])
+def test_a_wait_prints_no_block_and_ends_with_one_decision_needed_line(code_word, world, engine, tmp_path, capsys):  # noqa: F811
+    run = made_run(world, engine, tmp_path, capsys)
+    for argv in (["status", "--stop", code_word], ["status", "--run", str(run.path), "--stop", code_word, "--session", "s1"]):
+        code = iterplan.main(argv)
+        out = capsys.readouterr().out
+        lines = out.rstrip().splitlines()
+        assert code == 5 and "iteration_plan_return" not in out and "```" not in out, argv
+        assert lines[0].startswith("ITERPLAN status wait ") and lines[-1].startswith("DECISION NEEDED:") and code_word in lines[-1]
+        assert sum(ln.startswith("DECISION NEEDED:") for ln in lines) == 1
+    assert closeout.WAIT_CODES == ("E-ITER-ROLE-UNRESOLVED", "E-ITER-REVIEW-CAP") and not closeout.prints_block("E-ITER-REVIEW-CAP")
+    assert closeout.prints_block("E-ITER-GH-AUTH")                                           # a stop that is not a wait still prints its block
+
+
 def test_final_closes_the_run_writes_the_result_and_prints_the_block_last(world, engine, tmp_path, capsys):  # noqa: F811
     run = made_run(world, engine, tmp_path, capsys)
     code, out = status(capsys, run.path, "--final")
Earlier blocking findings of this start (empty on the first review): F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:20 anchor="Waits print no block and end with one line starting `DECISION NEEDED:`." chk=n,n,n,y family=wait-prints-block first=start origin=new: NO_BLOCK holds only the usage code and the not-a-person code, so status --stop of a wait code prints a full block and no DECISION NEEDED line
Saved-probe re-check hit locations (may be empty): F1.2: recheck closeout.WAIT_CODES, prints_block and wait_line, the wait branch of status in iterplan.py and the new wait test in test_iteration_plan_return_contract.py.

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
