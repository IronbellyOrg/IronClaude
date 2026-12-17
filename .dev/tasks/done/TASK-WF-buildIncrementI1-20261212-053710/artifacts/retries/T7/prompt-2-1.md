14a149d351809595080ea197e6d5f809d777c66a
Review one task for spec compliance.

Task brief: ## Task 7: Build the driver core

Depends on: Task 4, Task 5, Task 6

Create `<skill>/scripts/iterplan.py`: one argparse program with a verb per mechanical step, exit codes 0 to 5 as design section 8, one `ITERPLAN <verb> <status> key=value ...` line per verb, logging to `record.md`, a hashed receipt per verb, holding the run lock for every verb after `intake`, `--rebuild` backups, and the shared verbs `ruling add --kind K --key KEY [--value V] --reason R --source S [--by ID]`, `ruling list`, and `quiet <file>` (still for 90 seconds or the 20-minute deadline passed, thresholds from `data/thresholds.json`). Each later verb task registers its verb in this file. Create `test_shared_code_import.py`.

Acceptance criteria:
- `test_shared_code_import.py` runs the driver by the `uv run --no-project python` form from a different working directory and shows `scripts/lib/` imports resolve.
- Every verb prints exactly one `ITERPLAN` line, a verb outside the I-1 set exits 2 saying it is not built in this version, and a verb run without holding the lock exits 4 with `E-ITER-RUN-LOCKED`.
- `ruling add` and `ruling list` work against a temporary run folder and are covered by `test_rulings.py` cases added in this task.

AC ids (source order):
T7.AC1: `test_shared_code_import.py` runs the driver by the `uv run --no-project python` form from a different working directory and shows `scripts/lib/` imports resolve.
T7.AC2: Every verb prints exactly one `ITERPLAN` line, a verb outside the I-1 set exits 2 saying it is not built in this version, and a verb run without holding the lock exits 4 with `E-ITER-RUN-LOCKED`.
T7.AC3: `ruling add` and `ruling list` work against a temporary run folder and are covered by `test_rulings.py` cases added in this task.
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
Start sha: 14a149d351809595080ea197e6d5f809d777c66a
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
new file mode 100644
index 000000000..83ff13c91
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -0,0 +1,329 @@
+#!/usr/bin/env python3
+"""iterplan.py: the one driver of the iteration planning skill (design section 8, REQ 7.1 to 7.3).
+
+Always run from the installed skill, from any working directory:
+
+    uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> [...]
+
+Every verb prints exactly one `ITERPLAN <verb> <status> key=value ...` line (a wait, exit 5, adds one `DECISION NEEDED:` line
+after it), logs one line to record.md, and writes a hashed receipt that state.json is rebuilt from (every call of a verb that
+holds the run lock; a call refused for the lock writes nothing into the run). Verbs after `intake` hold the run lock; a verb that
+declares output files refuses to overwrite one a worker started unless `--rebuild` backs it up first. Exit codes: 0 done; 1 a check failed or a write did not read back; 2 usage, config or run-folder error;
+3 a GitHub read failed after three tries; 4 refused by a guard; 5 needs a person. Standard library only.
+"""
+from __future__ import annotations
+
+import argparse
+import json
+import os
+import sys
+from dataclasses import dataclass, field
+from pathlib import Path
+from typing import Callable
+
+# The library is found from this file, never from the working directory.
+sys.path.insert(0, str(Path(__file__).resolve().parent))
+
+from lib import config, rulings, state, tables  # noqa: E402
+from lib.branches import BranchError  # noqa: E402
+from lib.gh import GhError  # noqa: E402
+from lib.keys import KeysError  # noqa: E402
+from lib.tables import TablesError  # noqa: E402
+
+KNOWN_ERRORS = (state.StateError, rulings.RulingError, config.ConfigError, GhError, TablesError, KeysError, BranchError)
+
+# Every verb of REQ 7.5. A verb in this list that no module has registered is "not built in this version".
+ALL_VERBS = [
+    "intake", "pull", "carryover", "ongoing", "prepare", "prepare merge", "prepare place", "prepare qa", "check qa",
+    "check cards", "check buckets", "pairs", "check links", "apply links", "select", "assign", "build map", "check map",
+    "build handoffs", "check handoffs", "ruling add", "ruling list", "live", "plan-writes", "brief", "ruling approve",
+    "apply", "ready-check", "publish-prep", "status", "prs", "worker", "quiet",
+]
+# Verbs of waves this version leaves unbuilt: the wave whose "not built" line the run record gets (state.UNBUILT_WAVES).
+NOT_BUILT_WAVE = {"build handoffs": 8, "check handoffs": 8, "apply": 11, "ready-check": 11, "publish-prep": 12,
+                  "prepare place": None, "prs": None}
+
+
+# ---------------------------------------------------------------- results and registry
+@dataclass
+class Result:
+    status: str = "ok"
+    exit_code: int = 0
+    kv: dict = field(default_factory=dict)
+    inputs: list = field(default_factory=list)    # run-relative paths hashed into the receipt
+    outputs: list = field(default_factory=list)   # run-relative paths hashed into the receipt
+    errors: list = field(default_factory=list)
+    extra: dict = field(default_factory=dict)
+    wait: str = ""                                # exit 5: the one DECISION NEEDED line
+
+
+@dataclass
+class Verb:
+    name: str
+    run: Callable
+    wave: int | None = None
+    add_args: Callable | None = None
+    needs_run: bool = True       # False only for verbs that make the run (intake)
+    writes: tuple = ()           # run-relative files this verb writes: a file a worker started is refused unless --rebuild
+
+
+VERBS: dict[str, Verb] = {}
+
+
+def register(name: str, run: Callable, wave: int | None = None, add_args: Callable | None = None,
+             needs_run: bool = True, writes: tuple = ()) -> None:
+    if name not in ALL_VERBS:
+        raise ValueError(f"{name!r} is not a verb of the driver")
+    VERBS[name] = Verb(name, run, wave, add_args, needs_run, tuple(writes))
+
+
+class UsageError(Exception):
+    def __init__(self, message: str):
+        self.message = message
+        super().__init__(message)
+
+
+class _Parser(argparse.ArgumentParser):
+    def error(self, message):  # argparse would print usage and exit 2 without an ITERPLAN line
+        raise UsageError(message)
+
+
+@dataclass
+class Ctx:
+    args: argparse.Namespace
+    run: state.Run | None
+    session: str
+    now: object = None
+
+    def config(self) -> dict:
+        """The validated team file the run was made with (run/config.lock.json, written by intake)."""
+        p = self.run.p("config.lock.json")
+        if not p.is_file():
+            raise state.StateError("E-ITER-RUN-NOT-FOUND", "the run has no config.lock.json (intake has not run)", 2)
+        try:
+            return config.validate(json.loads(p.read_text(encoding="utf-8")))
+        except ValueError as exc:
+            raise state.StateError("E-ITER-RUN-NOT-FOUND", f"config.lock.json is not readable: {exc}", 2) from None
+
+
+# ---------------------------------------------------------------- output
+def fmt_value(value) -> str:
+    text = str(value)
+    if text == "" or any(c.isspace() or c in '"=' for c in text):
+        return json.dumps(text.replace("\n", " "))
+    return text
+
+
+def line(verb: str, status: str, kv: dict) -> str:
+    return " ".join(["ITERPLAN", verb, status] + [f"{k}={fmt_value(v)}" for k, v in kv.items()])
+
+
+def emit(verb: str, status: str, kv: dict, wait: str = "") -> None:
+    sys.stdout.write(line(verb, status, kv) + "\n")
+    if wait:
+        sys.stdout.write(wait.rstrip("\n") + "\n")
+    sys.stdout.flush()
+
+
+# ---------------------------------------------------------------- parsing
+def split_verb(argv: list[str]) -> tuple[str | None, list[str]]:
+    """The verb is the first word, or the first two when they name a two-word verb (`check cards`, `ruling add`)."""
+    if not argv or argv[0].startswith("-"):
+        return None, argv
+    if len(argv) > 1 and f"{argv[0]} {argv[1]}" in ALL_VERBS:
+        return f"{argv[0]} {argv[1]}", argv[2:]
+    return argv[0], argv[1:]
+
+
+def session_id(explicit: str | None) -> str:
+    """The person's session: `--session`, else ITERPLAN_SESSION, else the plain word `session`."""
+    return explicit or os.environ.get("ITERPLAN_SESSION") or "session"
+
+
+def build_parser(verb: Verb | None, name: str) -> argparse.ArgumentParser:
+    p = _Parser(prog=f"iterplan.py {name}", add_help=True)
+    p.add_argument("--run", help="the run folder" + ("" if verb is None or verb.needs_run else " (made by this verb)"))
+    p.add_argument("--session", help="this session's id (else ITERPLAN_SESSION)")
+    if verb is not None and verb.writes:
+        p.add_argument("--rebuild", action="store_true", help="overwrite a file a worker started, after backing it up")
+    if verb is not None and verb.add_args:
+        verb.add_args(p)
+    return p
+
+
+# ---------------------------------------------------------------- the run of one verb
+def _hash_paths(run: state.Run, rels: list) -> dict:
+    return {rel: state.sha256_file(run.p(rel)) for rel in rels}
+
+
+def _record(run: state.Run, verb: str, result: Result) -> None:
+    kv = " ".join(f"{k}={fmt_value(v)}" for k, v in result.kv.items())
+    state.append_record(run, f"{state.iso(state.utc_now())} {verb} {result.status} exit={result.exit_code}" + (f" {kv}" if kv else ""))
+
+
+RECEIPT_STATUS = {0: "ok", 1: "failed", 2: "error", 3: "error", 4: "refused", 5: "wait"}
+
+
+def _finish(run: state.Run | None, verb: Verb, result: Result, held: bool) -> None:
+    """One record line and one hashed receipt for every call of a verb that held the run lock.
+
+    Only a done verb (exit 0) or a failed check (exit 1) carries its wave: a refusal or a wait must never move a wave's
+    status, so its receipt has no wave and names the verb's wave in `extra`. A call refused for the lock writes nothing
+    into the run, which another session may hold.
+    """
+    if run is None or not held or not run.p("state.json").exists():
+        return
+    _record(run, verb.name, result)
+    wave = verb.wave if result.exit_code in (0, 1) else None
+    extra = dict(result.extra) if wave is not None or verb.wave is None else {**result.extra, "verb_wave": verb.wave}
+    state.write_receipt(run, verb.name, wave, RECEIPT_STATUS[result.exit_code], _hash_paths(run, result.inputs),
+                        _hash_paths(run, result.outputs), result.errors, extra)
+
+
+def _error_result(exc: Exception) -> Result:
+    code = getattr(exc, "code", None) or "E-ITER-USAGE"
+    message = getattr(exc, "message", None) or str(exc)
+    return Result("error", getattr(exc, "exit_code", 2), {"code": code, "message": message}, errors=[f"{code}: {message}"])
+
+
+def not_built(name: str, argv: list[str]) -> int:
+    """A verb of a later increment: exit 2 saying so; with a held run it also writes the wave's not-built line (wave 13 reads it)."""
+    wave = NOT_BUILT_WAVE.get(name)
+    message = state.UNBUILT_LINE.format(n=wave) if wave is not None else f"verb {name} is not built in this version"
+    try:
+        known = _loose(argv)
+        if known.get("run") and wave is not None:
+            run = state.open_run(known["run"])
+            state.hold(run, session_id(known.get("session")))
+            if not state.has_unbuilt_line(run, wave):
+                state.append_record(run, message)
+    except KNOWN_ERRORS:
+        pass  # the verb is not built either way; a run problem is reported by the verbs that are
+    emit(name, "not-built", {"message": message})
+    return 2
+
+
+def _loose(argv: list[str]) -> dict:
+    """--run and --session from the arguments of a verb that is not built (its own flags are not parsed)."""
+    known: dict = {}
+    for i, tok in enumerate(argv):
+        if tok in ("--run", "--session") and i + 1 < len(argv):
+            known[tok[2:]] = argv[i + 1]
+        elif tok.startswith(("--run=", "--session=")):
+            k, _, v = tok[2:].partition("=")
+            known[k] = v
+    return known
+
+
+def main(argv: list[str] | None = None) -> int:
+    argv = list(sys.argv[1:] if argv is None else argv)
+    name, rest = split_verb(argv)
+    if name is None:
+        emit("-", "error", {"code": "E-ITER-USAGE", "message": "usage: iterplan.py <verb> --run <run dir> [...]"})
+        return 2
+    if name not in ALL_VERBS:
+        emit(name, "error", {"code": "E-ITER-USAGE", "message": f"{name!r} is not a verb"})
+        return 2
+    verb = VERBS.get(name)
+    if verb is None:
+        return not_built(name, rest)
+    run = None
+    held = False
+    try:
+        args = build_parser(verb, name).parse_args(rest)
+        session = session_id(args.session)
+        if verb.needs_run:
+            if not args.run:
+                raise UsageError("--run <run dir> is required")
+            run = state.open_run(args.run)
+            state.hold(run, session)
+            held = True
+            for rel in verb.writes:
+                state.check_overwrite(run, name, rel, args.rebuild)
+        result = verb.run(Ctx(args, run, session, state.utc_now()))
+    except UsageError as exc:
+        result = Result("error", 2, {"code": "E-ITER-USAGE", "message": exc.message})
+    except KNOWN_ERRORS as exc:
+        result = _error_result(exc)
+    kv = dict(result.kv)
+    if run:
+        kv.setdefault("run", run.id)
+    emit(name, result.status, kv, result.wait)
+    try:
+        _finish(run, verb, result, held)
+    except KNOWN_ERRORS + (OSError,) as exc:
+        sys.stderr.write(f"iterplan: could not log the verb: {exc}\n")
+        return result.exit_code or 1
+    return result.exit_code
+
+
+# ---------------------------------------------------------------- shared verbs: ruling add, ruling list, quiet
+def ruling_context(run: state.Run) -> dict:
+    """What a ruling's value is checked against, read from files the run already holds (absent files give empty facts)."""
+    ctx: dict = {"assignees": {}, "proposed_merges": {}, "candidates": {}}
+    on = run.p("ongoing.tsv")
+    if on.is_file():
+        for row in tables.read(on):
+            ctx["assignees"][row["key"]] = [a for a in row["assignees"].replace(",", " ").split() if a]
+    mp = run.p("plan", "map.json")
+    if mp.is_file():
+        try:
+            ctx["proposed_merges"] = json.loads(mp.read_text(encoding="utf-8")).get("task_merge_proposals", {})
+        except ValueError:
+            pass
+    return ctx
+
+
+def _ruling_add_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument("--kind", required=True)
+    p.add_argument("--key", required=True)
+    p.add_argument("--value", default="")
+    p.add_argument("--reason", required=True)
+    p.add_argument("--source", required=True)
+    p.add_argument("--by")
+    p.add_argument("--supersedes", default="")
+
+
+def _ruling_add(ctx: Ctx) -> Result:
+    a = ctx.args
+    cfg = ctx.config()
+    rctx = ruling_context(ctx.run)
+    prior = rulings.latest(ctx.run, a.kind, a.key)
+    if prior:
+        rctx["before"] = prior["value"]
+    row = rulings.add(ctx.run, cfg, a.kind, a.key, a.value, a.reason, a.source, by=a.by, ctx=rctx, supersedes=a.supersedes, now=ctx.now)
+    return Result("ok", 0, {"id": row["id"], "kind": row["kind"], "key": row["key"], "by": row["by"],
+                            "plan_hash": state.plan_code(ctx.run)}, outputs=["rulings.tsv"])
+
+
+def _ruling_list_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument("--kind")
+
+
+def _ruling_list(ctx: Ctx) -> Result:
+    rows = rulings.list_rulings(ctx.run, ctx.args.kind)
+    for r in rows:
+        sys.stdout.write("\t".join(r[c] for c in ("id", "time", "kind", "key", "value", "by", "supersedes")) + "\n")
+    return Result("ok", 0, {"count": len(rows)})
+
+
+def _quiet_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument("file", help="a file in the run folder")
+    p.add_argument("--started-at", type=float, help="epoch seconds when the worker started (for the deadline)")
+
+
+def _quiet(ctx: Ctx) -> Result:
+    target = ctx.run.p(ctx.args.file)
+    if not target.is_file():
+        raise state.StateError("E-ITER-RUN-NOT-FOUND", f"{ctx.args.file} is not a file in the run folder", 2)
+    code, label = state.quiet_status(target, started_at=ctx.args.started_at)
+    return Result("ok" if code == 0 else label, code, {"label": label})
+
+
+register("ruling add", _ruling_add, None, _ruling_add_args)
+register("ruling list", _ruling_list, None, _ruling_list_args)
+register("quiet", _quiet, None, _quiet_args)
+
+
+if __name__ == "__main__":
+    sys.exit(main())
diff --git a/tests/skills/iteration_plan/test_driver.py b/tests/skills/iteration_plan/test_driver.py
new file mode 100644
index 000000000..3b4a86f21
--- /dev/null
+++ b/tests/skills/iteration_plan/test_driver.py
@@ -0,0 +1,179 @@
+"""iterplan.py driver core: one ITERPLAN line per verb, exit codes, the run lock, not-built verbs, receipts, quiet."""
+import os
+import shutil
+import sys
+import time
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+import iterplan  # noqa: E402
+from lib import state  # noqa: E402
+
+SAMPLE = Path(__file__).parent / "fixtures" / "team-sample.json"
+NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
+
+
+@pytest.fixture
+def run(tmp_path):
+    r = state.create_run(tmp_path / "runs", "Iteration 4", NOW, "s1")
+    shutil.copy(SAMPLE, r.path / "config.lock.json")
+    return r
+
+
+def drive(capsys, *argv):
+    code = iterplan.main(list(argv))
+    out = capsys.readouterr().out
+    lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
+    return code, lines, out
+
+
+def test_every_verb_prints_exactly_one_iterplan_line(run, capsys):
+    for argv in (["ruling", "list"], ["quiet", "config.lock.json"], ["ruling", "add", "--kind", "route", "--key", "WEB-12",
+                 "--value", "manual", "--reason", "r", "--source", "s"], ["nonsense"], ["apply"], []):
+        code, lines, _ = drive(capsys, *argv, *(["--run", str(run.path), "--session", "s1"] if argv and argv[0] != "nonsense" else []))
+        assert len(lines) == 1, (argv, lines)
+        assert lines[0].split()[0] == "ITERPLAN"
+
+
+def test_a_verb_outside_the_i1_set_exits_2_saying_it_is_not_built_in_this_version(run, capsys):
+    code, lines, _ = drive(capsys, "apply", "--run", str(run.path), "--session", "s1")
+    assert code == 2 and "not-built" in lines[0] and "wave 11 not built in this version" in lines[0]
+    assert "wave 11 not built in this version" in state.record_text(run).split("\n")
+    drive(capsys, "apply", "--run", str(run.path), "--session", "s1")  # repeat-safe: the line is written once
+    assert state.record_text(run).count("wave 11 not built in this version") == 1
+    for verb, wave in (("build handoffs", 8), ("publish-prep", 12)):
+        code, lines, _ = drive(capsys, *verb.split(), "--run", str(run.path), "--session", "s1")
+        assert code == 2 and f"wave {wave} not built in this version" in lines[0]
+    assert state.has_unbuilt_line(run, 8) and state.has_unbuilt_line(run, 12)
+
+
+def test_a_verb_of_no_unbuilt_wave_writes_no_wave_line(run, capsys):
+    code, lines, _ = drive(capsys, "prs", "--run", str(run.path), "--session", "s1")
+    assert code == 2 and "not built in this version" in lines[0]
+    assert "not built in this version" not in state.record_text(run)
+
+
+def test_an_unknown_verb_and_a_bad_flag_are_usage_errors(run, capsys):
+    code, lines, _ = drive(capsys, "frobnicate")
+    assert code == 2 and "E-ITER-USAGE" in lines[0]
+    code, lines, _ = drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "s1", "--bogus")
+    assert code == 2 and "E-ITER-USAGE" in lines[0]
+    code, lines, _ = drive(capsys, "ruling", "list")
+    assert code == 2 and "--run" in lines[0]
+    code, lines, _ = drive(capsys, "ruling", "list", "--run", str(run.path.parent / "nope"))
+    assert code == 2 and "E-ITER-RUN-NOT-FOUND" in lines[0]
+
+
+def test_a_verb_without_the_lock_exits_4_with_run_locked(run, capsys):
+    code, lines, _ = drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "someone-else")
+    assert code == 4 and "E-ITER-RUN-LOCKED" in lines[0]
+    state.release_lock(run)
+    code, lines, _ = drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "s1")
+    assert code == 4 and "E-ITER-RUN-LOCKED" in lines[0]
+    code, lines, _ = drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "s1")
+    assert len(lines) == 1
+
+
+def test_the_session_comes_from_the_flag_or_the_environment(run, capsys, monkeypatch):
+    monkeypatch.setenv("ITERPLAN_SESSION", "s1")
+    assert drive(capsys, "ruling", "list", "--run", str(run.path))[0] == 0
+    monkeypatch.setenv("ITERPLAN_SESSION", "other")
+    assert drive(capsys, "ruling", "list", "--run", str(run.path))[0] == 4
+    assert drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "s1")[0] == 0
+
+
+def test_a_stopped_run_refuses_every_verb(run, capsys):
+    st = state.load_state(run)
+    st["stopped"] = {"code": "E-ITER-OVERWRITE-REFUSED", "reason": "installed file changed"}
+    state.save_state(run, st)
+    code, lines, _ = drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "s1")
+    assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in lines[0]
+
+
+def test_a_done_verb_logs_to_the_record_and_writes_a_hashed_receipt(run, capsys):
+    code, lines, _ = drive(capsys, "ruling", "add", "--kind", "route", "--key", "WEB-12", "--value", "manual", "--reason", "r",
+                           "--source", "s", "--run", str(run.path), "--session", "s1")
+    assert code == 0 and "id=R1" in lines[0]
+    assert " ruling add ok exit=0 " in state.record_text(run)
+    rec = state.latest(run, "ruling add")
+    assert rec["status"] == "ok" and rec["output_hashes"]["rulings.tsv"] == state.sha256_file(run.p("rulings.tsv"))
+    assert len(list(run.p("receipts").glob("*ruling-add.json"))) == 1
+
+
+def test_a_refused_call_also_writes_a_receipt_but_never_moves_a_wave(run, capsys):
+    code, lines, _ = drive(capsys, "ruling", "add", "--kind", "nonsense", "--key", "WEB-12", "--value", "auto", "--reason", "r",
+                           "--source", "s", "--run", str(run.path), "--session", "s1")
+    assert code == 2 and "E-ITER-RULING-INVALID" in lines[0]
+    rec = state.latest(run, "ruling add")
+    assert rec["status"] == "error" and rec["wave"] is None and rec["errors"]
+    assert " ruling add error exit=2 " in state.record_text(run)
+
+
+def test_a_refusal_of_a_wave_verb_does_not_undo_that_waves_done_receipt(run, capsys, monkeypatch):
+    calls = iter([iterplan.Result("ok", 0), iterplan.Result("refused", 4, {"code": "E-ITER-NOT-APPROVED"})])
+    monkeypatch.setitem(iterplan.VERBS, "select", iterplan.Verb("select", lambda ctx: next(calls), 5))
+    drive(capsys, "select", "--run", str(run.path), "--session", "s1")
+    drive(capsys, "select", "--run", str(run.path), "--session", "s1")
+    assert state.latest(run, "select", 5)["status"] == "ok"
+    last = state.latest(run, "select")
+    assert last["status"] == "refused" and last["wave"] is None and last["extra"]["verb_wave"] == 5
+    assert state.load_state(run)["waves"]["5"]["status"] == "ok"
+
+
+def test_a_read_verb_and_a_lock_refusal_follow_the_receipt_rule(run, capsys):
+    drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "s1")
+    assert state.latest(run, "ruling list")["status"] == "ok"
+    n = len(list(run.p("receipts").glob("*")))
+    record = state.record_text(run)
+    code, _, _ = drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "intruder")
+    assert code == 4
+    assert len(list(run.p("receipts").glob("*"))) == n and state.record_text(run) == record
+
+
+def test_a_file_a_worker_started_is_refused_without_rebuild_and_backed_up_with_it(run, capsys, monkeypatch):
+    from lib import tables
+    (run.path / "cards").mkdir()
+    (run.path / "cards" / "batch-01.md").write_text("worker text")
+    tables.write(run.path / "workers.tsv", [{"worker_id": "w1", "wave": "2", "stub": "cards/batch-01.md", "session_id": "s1",
+                                             "started_at": "t", "state": "started"}])
+
+    def build(ctx):
+        ctx.run.p("cards", "batch-01.md").write_text("rebuilt")
+        return iterplan.Result("ok", 0, outputs=["cards/batch-01.md"])
+
+    monkeypatch.setitem(iterplan.VERBS, "prepare", iterplan.Verb("prepare", build, 2, writes=("cards/batch-01.md",)))
+    args = ("prepare", "--run", str(run.path), "--session", "s1")
+    code, lines, _ = drive(capsys, *args)
+    assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in lines[0]
+    assert run.p("cards", "batch-01.md").read_text() == "worker text"
+    code, lines, _ = drive(capsys, *args, "--rebuild")
+    assert code == 0
+    assert run.p("cards", "batch-01.md").read_text() == "rebuilt"
+    assert run.p("backup", "before-prepare-1", "cards", "batch-01.md").read_text() == "worker text"
+    assert "backup:" in state.record_text(run)
+    # a verb without declared outputs takes no --rebuild
+    code, lines, _ = drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "s1", "--rebuild")
+    assert code == 2 and "E-ITER-USAGE" in lines[0]
+
+
+def test_quiet_reports_the_file_state_through_the_exit_code(run, capsys):
+    f = run.p("cards.md")
+    f.write_text("x")
+    code, lines, _ = drive(capsys, "quiet", "cards.md", "--run", str(run.path), "--session", "s1")
+    assert code == 1 and "changing" in lines[0]
+    old = time.time() - 120
+    os.utime(f, (old, old))
+    code, lines, _ = drive(capsys, "quiet", "cards.md", "--run", str(run.path), "--session", "s1")
+    assert code == 0 and "quiet" in lines[0]
+    # untouched since a worker started 30 minutes ago (deadline 20): the deadline passed
+    started = time.time() - 30 * 60
+    os.utime(f, (started - 600, started - 600))
+    code, lines, _ = drive(capsys, "quiet", "cards.md", "--started-at", str(started), "--run", str(run.path), "--session", "s1")
+    assert code == 1 and "deadline" in lines[0]
+    for bad in ("../outside.md", "missing.md"):
+        code, lines, _ = drive(capsys, "quiet", bad, "--run", str(run.path), "--session", "s1")
+        assert code == 2 and "E-ITER-RUN-NOT-FOUND" in lines[0]
diff --git a/tests/skills/iteration_plan/test_rulings.py b/tests/skills/iteration_plan/test_rulings.py
index ee26c97f0..4ca803f21 100644
--- a/tests/skills/iteration_plan/test_rulings.py
+++ b/tests/skills/iteration_plan/test_rulings.py
@@ -162,3 +162,56 @@ def test_a_feature_or_task_merge_ruling_resumes_at_wave_7(run, cfg, monkeypatch)
     assert state.next_wave(run)[0] is None
     add(run, cfg, "feature", key="Invoice fixes", value="payments", reason="approver-choice")
     assert state.next_wave(run)[0] == 7
+
+
+# ---------------------------------------------------------------- through the driver (ruling add, ruling list)
+def _driver(capsys, run, *argv):
+    import iterplan
+    code = iterplan.main([*argv, "--run", str(run.path), "--session", "s1"])
+    out = capsys.readouterr().out
+    return code, [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")], out
+
+
+@pytest.fixture
+def driven(run):
+    import shutil
+    shutil.copy(Path(__file__).parent / "fixtures" / "team-sample.json", run.path / "config.lock.json")
+    return run
+
+
+def test_driver_ruling_add_checks_assignee_remove_against_the_ongoing_file(driven, capsys):
+    tables.write(driven.path / "ongoing.tsv", [{"key": "WEB-12", "state": "open", "assignees": "old-login,kim-sample", "pull_requests": "",
+                                                "branches": "", "picked_up": "none", "evidence": ""}])
+    code, lines, _ = _driver(capsys, driven, "ruling", "add", "--kind", "assignee-remove", "--key", "WEB-12", "--value", "nobody-here",
+                             "--reason", "r", "--source", 'Kim: "remove old-login"')
+    assert code == 2 and "E-ITER-RULING-INVALID" in lines[0]
+    code, lines, _ = _driver(capsys, driven, "ruling", "add", "--kind", "assignee-remove", "--key", "WEB-12", "--value", "old-login",
+                             "--reason", "r", "--source", 'Kim: "remove old-login"')
+    assert code == 0 and "id=R1" in lines[0]
+
+
+def test_driver_ruling_add_checks_task_merge_against_the_map_proposals_and_records_before(driven, capsys):
+    import json
+    (driven.path / "plan").mkdir()
+    (driven.path / "plan" / "map.json").write_text(json.dumps({"task_merge_proposals": {"payments-lou": "payments-kim"}}))
+    code, lines, _ = _driver(capsys, driven, "ruling", "add", "--kind", "task-merge", "--key", "payments-lou", "--value", "payments-zed",
+                             "--reason", "small-task", "--source", 'Kim: "merge them"')
+    assert code == 2
+    code, lines, _ = _driver(capsys, driven, "ruling", "add", "--kind", "task-merge", "--key", "payments-lou", "--value", "payments-kim",
+                             "--reason", "small-task", "--source", 'Kim: "merge them"')
+    assert code == 0
+    _driver(capsys, driven, "ruling", "add", "--kind", "launch", "--key", "WEB-12", "--value", "manual", "--reason", "r", "--source", 'Kim: "yes do it"')
+    _driver(capsys, driven, "ruling", "add", "--kind", "launch", "--key", "WEB-12", "--value", "watcher", "--reason", "r", "--source", 'Kim: "yes do it"',
+            "--supersedes", "R2")
+    assert rulings.latest(driven, "launch", "WEB-12")["before"] == "manual"
+
+
+def test_driver_ruling_list_filters_by_kind_and_the_plan_hash_moves(driven, capsys):
+    h0 = state.plan_hash(driven)
+    _driver(capsys, driven, "ruling", "add", "--kind", "launch", "--key", "WEB-12", "--value", "manual", "--reason", "r", "--source", 'Kim: "yes do it"')
+    _driver(capsys, driven, "ruling", "add", "--kind", "route", "--key", "WEB-12", "--value", "x", "--reason", "r", "--source", "s")
+    assert state.plan_hash(driven) != h0
+    code, lines, out = _driver(capsys, driven, "ruling", "list", "--kind", "route")
+    assert code == 0 and "count=1" in lines[0] and "\troute\t" in out and "\tlaunch\t" not in out
+    code, lines, out = _driver(capsys, driven, "ruling", "list")
+    assert "count=2" in lines[0]
diff --git a/tests/skills/iteration_plan/test_shared_code_import.py b/tests/skills/iteration_plan/test_shared_code_import.py
new file mode 100644
index 000000000..ab7a62c43
--- /dev/null
+++ b/tests/skills/iteration_plan/test_shared_code_import.py
@@ -0,0 +1,41 @@
+"""The driver runs from the installed skill by the documented command, from any working directory (design section 8)."""
+import shutil
+import subprocess
+from pathlib import Path
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+DRIVER = SKILL / "scripts" / "iterplan.py"
+
+
+def run_driver(cwd, *argv):
+    cmd = ["uv", "run", "--no-project", "python", str(DRIVER), *argv]
+    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=120)
+
+
+def test_the_driver_runs_by_the_documented_command_from_another_directory_and_the_library_imports(tmp_path):
+    other = tmp_path / "elsewhere"
+    other.mkdir()
+    # a planted module in the working directory must not shadow the skill's own library
+    (other / "lib").mkdir()
+    (other / "lib" / "__init__.py").write_text("raise SystemExit('the working directory was imported')\n")
+    done = run_driver(other, "ruling", "list", "--run", str(tmp_path / "no-such-run"))
+    assert done.returncode == 2, done.stderr
+    lines = [ln for ln in done.stdout.splitlines() if ln.startswith("ITERPLAN ")]
+    assert len(lines) == 1 and "E-ITER-RUN-NOT-FOUND" in lines[0], done.stdout + done.stderr
+
+
+def test_a_full_verb_round_trip_through_the_command_line(tmp_path):
+    import sys
+    from datetime import datetime, timezone
+
+    sys.path.insert(0, str(SKILL / "scripts"))
+    from lib import state
+    run = state.create_run(tmp_path / "runs", "Iteration 4", datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc), "s1")
+    shutil.copy(Path(__file__).parent / "fixtures" / "team-sample.json", run.path / "config.lock.json")
+    done = run_driver(tmp_path, "ruling", "add", "--kind", "route", "--key", "WEB-12", "--value", "manual", "--reason", "r",
+                      "--source", "s", "--run", str(run.path), "--session", "s1")
+    assert done.returncode == 0, done.stdout + done.stderr
+    listed = run_driver(tmp_path, "ruling", "list", "--run", str(run.path), "--session", "s1")
+    assert listed.returncode == 0 and "route" in listed.stdout and "WEB-12" in listed.stdout
+    other = run_driver(tmp_path, "ruling", "list", "--run", str(run.path), "--session", "intruder")
+    assert other.returncode == 4 and "E-ITER-RUN-LOCKED" in other.stdout


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 8046c822e..83ff13c91 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -6,8 +6,9 @@ Always run from the installed skill, from any working directory:
     uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> [...]
 
 Every verb prints exactly one `ITERPLAN <verb> <status> key=value ...` line (a wait, exit 5, adds one `DECISION NEEDED:` line
-after it), logs one line to record.md, and writes a hashed receipt that state.json is rebuilt from. Verbs after `intake` hold
-the run lock. Exit codes: 0 done; 1 a check failed or a write did not read back; 2 usage, config or run-folder error;
+after it), logs one line to record.md, and writes a hashed receipt that state.json is rebuilt from (every call of a verb that
+holds the run lock; a call refused for the lock writes nothing into the run). Verbs after `intake` hold the run lock; a verb that
+declares output files refuses to overwrite one a worker started unless `--rebuild` backs it up first. Exit codes: 0 done; 1 a check failed or a write did not read back; 2 usage, config or run-folder error;
 3 a GitHub read failed after three tries; 4 refused by a guard; 5 needs a person. Standard library only.
 """
 from __future__ import annotations
@@ -63,17 +64,17 @@ class Verb:
     wave: int | None = None
     add_args: Callable | None = None
     needs_run: bool = True       # False only for verbs that make the run (intake)
-    readonly: bool = False       # no receipt and no record line (ruling list, quiet)
+    writes: tuple = ()           # run-relative files this verb writes: a file a worker started is refused unless --rebuild
 
 
 VERBS: dict[str, Verb] = {}
 
 
 def register(name: str, run: Callable, wave: int | None = None, add_args: Callable | None = None,
-             needs_run: bool = True, readonly: bool = False) -> None:
+             needs_run: bool = True, writes: tuple = ()) -> None:
     if name not in ALL_VERBS:
         raise ValueError(f"{name!r} is not a verb of the driver")
-    VERBS[name] = Verb(name, run, wave, add_args, needs_run, readonly)
+    VERBS[name] = Verb(name, run, wave, add_args, needs_run, tuple(writes))
 
 
 class UsageError(Exception):
@@ -143,6 +144,8 @@ def build_parser(verb: Verb | None, name: str) -> argparse.ArgumentParser:
     p = _Parser(prog=f"iterplan.py {name}", add_help=True)
     p.add_argument("--run", help="the run folder" + ("" if verb is None or verb.needs_run else " (made by this verb)"))
     p.add_argument("--session", help="this session's id (else ITERPLAN_SESSION)")
+    if verb is not None and verb.writes:
+        p.add_argument("--rebuild", action="store_true", help="overwrite a file a worker started, after backing it up")
     if verb is not None and verb.add_args:
         verb.add_args(p)
     return p
@@ -158,14 +161,23 @@ def _record(run: state.Run, verb: str, result: Result) -> None:
     state.append_record(run, f"{state.iso(state.utc_now())} {verb} {result.status} exit={result.exit_code}" + (f" {kv}" if kv else ""))
 
 
-def _finish(run: state.Run | None, verb: Verb, result: Result) -> None:
-    """Log the verb and, for a done or failed check (exit 0 or 1), write its receipt."""
-    if run is None or verb.readonly or not run.p("state.json").exists():
+RECEIPT_STATUS = {0: "ok", 1: "failed", 2: "error", 3: "error", 4: "refused", 5: "wait"}
+
+
+def _finish(run: state.Run | None, verb: Verb, result: Result, held: bool) -> None:
+    """One record line and one hashed receipt for every call of a verb that held the run lock.
+
+    Only a done verb (exit 0) or a failed check (exit 1) carries its wave: a refusal or a wait must never move a wave's
+    status, so its receipt has no wave and names the verb's wave in `extra`. A call refused for the lock writes nothing
+    into the run, which another session may hold.
+    """
+    if run is None or not held or not run.p("state.json").exists():
         return
     _record(run, verb.name, result)
-    if result.exit_code in (0, 1):
-        state.write_receipt(run, verb.name, verb.wave, "ok" if result.exit_code == 0 else "failed",
-                            _hash_paths(run, result.inputs), _hash_paths(run, result.outputs), result.errors, result.extra)
+    wave = verb.wave if result.exit_code in (0, 1) else None
+    extra = dict(result.extra) if wave is not None or verb.wave is None else {**result.extra, "verb_wave": verb.wave}
+    state.write_receipt(run, verb.name, wave, RECEIPT_STATUS[result.exit_code], _hash_paths(run, result.inputs),
+                        _hash_paths(run, result.outputs), result.errors, extra)
 
 
 def _error_result(exc: Exception) -> Result:
@@ -216,6 +228,7 @@ def main(argv: list[str] | None = None) -> int:
     if verb is None:
         return not_built(name, rest)
     run = None
+    held = False
     try:
         args = build_parser(verb, name).parse_args(rest)
         session = session_id(args.session)
@@ -224,6 +237,9 @@ def main(argv: list[str] | None = None) -> int:
                 raise UsageError("--run <run dir> is required")
             run = state.open_run(args.run)
             state.hold(run, session)
+            held = True
+            for rel in verb.writes:
+                state.check_overwrite(run, name, rel, args.rebuild)
         result = verb.run(Ctx(args, run, session, state.utc_now()))
     except UsageError as exc:
         result = Result("error", 2, {"code": "E-ITER-USAGE", "message": exc.message})
@@ -234,7 +250,7 @@ def main(argv: list[str] | None = None) -> int:
         kv.setdefault("run", run.id)
     emit(name, result.status, kv, result.wait)
     try:
-        _finish(run, verb, result)
+        _finish(run, verb, result, held)
     except KNOWN_ERRORS + (OSError,) as exc:
         sys.stderr.write(f"iterplan: could not log the verb: {exc}\n")
         return result.exit_code or 1
@@ -305,8 +321,8 @@ def _quiet(ctx: Ctx) -> Result:
 
 
 register("ruling add", _ruling_add, None, _ruling_add_args)
-register("ruling list", _ruling_list, None, _ruling_list_args, readonly=True)
-register("quiet", _quiet, None, _quiet_args, readonly=True)
+register("ruling list", _ruling_list, None, _ruling_list_args)
+register("quiet", _quiet, None, _quiet_args)
 
 
 if __name__ == "__main__":
diff --git a/tests/skills/iteration_plan/test_driver.py b/tests/skills/iteration_plan/test_driver.py
index e298dc5d8..3b4a86f21 100644
--- a/tests/skills/iteration_plan/test_driver.py
+++ b/tests/skills/iteration_plan/test_driver.py
@@ -102,17 +102,62 @@ def test_a_done_verb_logs_to_the_record_and_writes_a_hashed_receipt(run, capsys)
     rec = state.latest(run, "ruling add")
     assert rec["status"] == "ok" and rec["output_hashes"]["rulings.tsv"] == state.sha256_file(run.p("rulings.tsv"))
     assert len(list(run.p("receipts").glob("*ruling-add.json"))) == 1
-    # a refusal is logged but writes no receipt
+
+
+def test_a_refused_call_also_writes_a_receipt_but_never_moves_a_wave(run, capsys):
     code, lines, _ = drive(capsys, "ruling", "add", "--kind", "nonsense", "--key", "WEB-12", "--value", "auto", "--reason", "r",
                            "--source", "s", "--run", str(run.path), "--session", "s1")
     assert code == 2 and "E-ITER-RULING-INVALID" in lines[0]
-    assert len(list(run.p("receipts").glob("*ruling-add.json"))) == 1
+    rec = state.latest(run, "ruling add")
+    assert rec["status"] == "error" and rec["wave"] is None and rec["errors"]
+    assert " ruling add error exit=2 " in state.record_text(run)
 
 
-def test_a_read_only_verb_writes_no_receipt_and_no_record_line(run, capsys):
-    before = state.record_text(run)
+def test_a_refusal_of_a_wave_verb_does_not_undo_that_waves_done_receipt(run, capsys, monkeypatch):
+    calls = iter([iterplan.Result("ok", 0), iterplan.Result("refused", 4, {"code": "E-ITER-NOT-APPROVED"})])
+    monkeypatch.setitem(iterplan.VERBS, "select", iterplan.Verb("select", lambda ctx: next(calls), 5))
+    drive(capsys, "select", "--run", str(run.path), "--session", "s1")
+    drive(capsys, "select", "--run", str(run.path), "--session", "s1")
+    assert state.latest(run, "select", 5)["status"] == "ok"
+    last = state.latest(run, "select")
+    assert last["status"] == "refused" and last["wave"] is None and last["extra"]["verb_wave"] == 5
+    assert state.load_state(run)["waves"]["5"]["status"] == "ok"
+
+
+def test_a_read_verb_and_a_lock_refusal_follow_the_receipt_rule(run, capsys):
     drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "s1")
-    assert state.record_text(run) == before and not list(run.p("receipts").glob("*"))
+    assert state.latest(run, "ruling list")["status"] == "ok"
+    n = len(list(run.p("receipts").glob("*")))
+    record = state.record_text(run)
+    code, _, _ = drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "intruder")
+    assert code == 4
+    assert len(list(run.p("receipts").glob("*"))) == n and state.record_text(run) == record
+
+
+def test_a_file_a_worker_started_is_refused_without_rebuild_and_backed_up_with_it(run, capsys, monkeypatch):
+    from lib import tables
+    (run.path / "cards").mkdir()
+    (run.path / "cards" / "batch-01.md").write_text("worker text")
+    tables.write(run.path / "workers.tsv", [{"worker_id": "w1", "wave": "2", "stub": "cards/batch-01.md", "session_id": "s1",
+                                             "started_at": "t", "state": "started"}])
+
+    def build(ctx):
+        ctx.run.p("cards", "batch-01.md").write_text("rebuilt")
+        return iterplan.Result("ok", 0, outputs=["cards/batch-01.md"])
+
+    monkeypatch.setitem(iterplan.VERBS, "prepare", iterplan.Verb("prepare", build, 2, writes=("cards/batch-01.md",)))
+    args = ("prepare", "--run", str(run.path), "--session", "s1")
+    code, lines, _ = drive(capsys, *args)
+    assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in lines[0]
+    assert run.p("cards", "batch-01.md").read_text() == "worker text"
+    code, lines, _ = drive(capsys, *args, "--rebuild")
+    assert code == 0
+    assert run.p("cards", "batch-01.md").read_text() == "rebuilt"
+    assert run.p("backup", "before-prepare-1", "cards", "batch-01.md").read_text() == "worker text"
+    assert "backup:" in state.record_text(run)
+    # a verb without declared outputs takes no --rebuild
+    code, lines, _ = drive(capsys, "ruling", "list", "--run", str(run.path), "--session", "s1", "--rebuild")
+    assert code == 2 and "E-ITER-USAGE" in lines[0]
 
 
 def test_quiet_reports_the_file_state_through_the_exit_code(run, capsys):
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:178 anchor="`--rebuild` backups" chk=n,n,n,y family=driver-promise-without-code-path first=start origin=new: the driver has no --rebuild flag and never calls state.check_overwrite or state.backup_before
F1.2 sev=blocking trigger=B1 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:163 anchor="a hashed receipt per verb" chk=n,n,n,y family=driver-promise-without-code-path first=start origin=new: ruling list, quiet and every refused call write no receipt
Saved-probe re-check hit locations (may be empty): 167:def _finish(run: state.Run | None, verb: Verb, result: Result, held: bool) -> None:
177:    wave = verb.wave if result.exit_code in (0, 1) else None
242:                state.check_overwrite(run, name, rel, args.rebuild)
253:        _finish(run, verb, result, held)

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
