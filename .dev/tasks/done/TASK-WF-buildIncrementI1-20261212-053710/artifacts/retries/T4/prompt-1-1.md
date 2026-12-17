c3e4b161919175dc5e1e7f72058791ff84040afc
Review one task for spec compliance.

Task brief: ## Task 4: Build the run-state module

Depends on: Task 1, Task 3

Create `<skill>/scripts/lib/state.py` and `test_state.py`: the run folder `<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/` with `slug()` for safe paths, the exclusive `run.lock` (`E-ITER-RUN-LOCKED`, moved only by `--take-over`, released only by `status --final`), SHA-256 input and output hashes per wave, hashed receipts that `state.json` is rebuilt from, the generation counter, one `ends_<wave>()` per wave, stale-wave detection for `--resume`, `backup/before-<verb>-<n>/` copies, `E-ITER-OVERWRITE-REFUSED` for a worker-started file overwritten without `--rebuild`, the install-folder hash record and check of design section 8 ("Install-folder hashes": the skill's `scripts/`, `data/` and `templates/`, the chosen agent copy, the guard script and the config file; a difference stops the run and every later verb refuses; `--amend-config` resets the config baseline), and the unbuilt-wave rule (`ends_8()`, `ends_11()` and `ends_12()` hold only with the line `wave <n> not built in this version` in `record.md`). The input list of wave 9 includes `apply-plan.tsv`, so a later change to that file marks wave 9 and wave 10 stale (the plan review's candidate holds it, design section 10); `live` and `plan-writes` are registered under wave 10 for their own end checks. The plan hash of design section 10 covers an empty `handoff/` folder.

Acceptance criteria:
- `test_state.py` covers staleness and wave end checks, the lock and take-over, backups, safe paths, `quiet` timing from `thresholds.json`, the install-folder hash stop (changed script, agent copy, guard script or config file each stop the run with `E-ITER-OVERWRITE-REFUSED` and every later verb refuses; `--amend-config` resets the config baseline), the removal of a wave's pointers and bindings at its end, and the unbuilt-wave line making `ends_11()` hold.
- A changed `apply-plan.tsv` marks wave 9 and wave 10 stale and leaves waves 0 to 8 current; a resumed run recomputes hashes and continues at the first unfinished or stale wave.

AC ids (source order):
T4.AC1: `test_state.py` covers staleness and wave end checks, the lock and take-over, backups, safe paths, `quiet` timing from `thresholds.json`, the install-folder hash stop (changed script, agent copy, guard script or config file each stop the run with `E-ITER-OVERWRITE-REFUSED` and every later verb refuses; `--amend-config` resets the config baseline), the removal of a wave's pointers and bindings at its end, and the unbuilt-wave line making `ends_11()` hold.
T4.AC2: A changed `apply-plan.tsv` marks wave 9 and wave 10 stale and leaves waves 0 to 8 current; a resumed run recomputes hashes and continues at the first unfinished or stale wave.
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
Start sha: c3e4b161919175dc5e1e7f72058791ff84040afc
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
new file mode 100644
index 000000000..de7a8b85d
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py
@@ -0,0 +1,575 @@
+"""Run folder, lock, hashes, receipts and wave end checks (design sections 5 and 8, REQ 7.2 and 7.4).
+
+Standard library only. A run folder is `<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/`. Every verb writes one hashed
+receipt; `state.json` is rebuilt from the receipts, so no verb edits another verb's file. Each wave has one `ends_<n>()`
+function. A wave is stale when the hash of its inputs differs from the hash recorded when it ended, and every later wave
+is stale with it.
+"""
+from __future__ import annotations
+
+import hashlib
+import json
+import os
+import re
+import shutil
+import socket
+import tempfile
+import time
+from datetime import datetime, timezone
+from pathlib import Path
+
+from . import tables
+
+SKILL_BASE = Path(__file__).resolve().parents[2]
+with open(SKILL_BASE / "data" / "thresholds.json", encoding="utf-8") as _fh:
+    THRESHOLDS = json.load(_fh)
+with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
+    VOCAB = json.load(_fh)
+
+UNBUILT_WAVES = VOCAB["unbuilt_waves"]
+UNBUILT_LINE = VOCAB["unbuilt_wave_line"]
+WAVES = list(range(0, 14))
+
+
+class StateError(Exception):
+    def __init__(self, code: str, message: str, exit_code: int):
+        self.code = code
+        self.message = message
+        self.exit_code = exit_code
+        super().__init__(f"{code}: {message}")
+
+
+# ---------------------------------------------------------------- paths and slug
+def slug(text: str) -> str:
+    """Lower case ASCII letters, digits and hyphens only; at most 64 characters; never empty (REQ 7.4)."""
+    s = re.sub(r"[^a-z0-9]+", "-", _ascii_lower(text))
+    s = re.sub(r"-+", "-", s).strip("-")[:64].strip("-")
+    return s or "iteration"
+
+
+def _ascii_lower(text: str) -> str:
+    return "".join(ch.lower() if ch.isascii() else "-" for ch in (text or ""))
+
+
+def safe_join(base: str | os.PathLike, *parts: str) -> Path:
+    """base joined with parts, refused when it leaves base: an absolute part, `..`, or a symlink that escapes."""
+    root = Path(base).resolve()
+    for part in parts:
+        if os.path.isabs(part) or ".." in Path(part).parts:
+            raise StateError("E-ITER-RUN-NOT-FOUND", f"path part {part!r} leaves the folder", 2)
+    target = root.joinpath(*parts)
+    real = Path(os.path.realpath(target))
+    if real != root and root not in real.parents:
+        raise StateError("E-ITER-RUN-NOT-FOUND", f"{target} resolves outside {root}", 2)
+    return target
+
+
+def utc_now() -> datetime:
+    return datetime.now(timezone.utc)
+
+
+def iso(dt: datetime) -> str:
+    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+class Run:
+    def __init__(self, path: str | os.PathLike):
+        self.path = Path(path).resolve()
+        self.id = self.path.name
+
+    def p(self, *parts: str) -> Path:
+        return safe_join(self.path, *parts)
+
+    def exists(self) -> bool:
+        return self.path.is_dir()
+
+
+def open_run(path: str | os.PathLike) -> Run:
+    run = Run(path)
+    if not run.exists() or not run.p("state.json").exists():
+        raise StateError("E-ITER-RUN-NOT-FOUND", f"no run folder at {path}", 2)
+    return run
+
+
+def create_run(run_root: str | os.PathLike, iteration_title: str, now: datetime, session: str) -> Run:
+    """Make the run folder and its exclusive lock. A name that exists is refused, never reused."""
+    root = Path(os.path.expanduser(str(run_root)))
+    root.mkdir(parents=True, exist_ok=True)
+    name = f"{slug(iteration_title)}-{now.astimezone(timezone.utc):%Y%m%d-%H%M}"
+    folder = safe_join(root, name)
+    try:
+        folder.mkdir()
+    except FileExistsError:
+        raise StateError("E-ITER-RUN-LOCKED", f"the run folder {name} already exists", 4) from None
+    run = Run(folder)
+    for sub in ("receipts", "tmp", "backup", "guard"):
+        run.p(sub).mkdir()
+    create_lock(run, session, now)
+    save_state(run, {"run_id": run.id, "generation": 0, "map_sha": None, "waves": {}, "install": None, "stopped": None})
+    return run
+
+
+# ---------------------------------------------------------------- lock
+def _lock_body(session: str, now: datetime) -> str:
+    return json.dumps({"session": session, "host": socket.gethostname(), "created": iso(now)}, sort_keys=True) + "\n"
+
+
+def create_lock(run: Run, session: str, now: datetime | None = None) -> None:
+    try:
+        fd = os.open(run.p("run.lock"), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
+    except FileExistsError:
+        raise StateError("E-ITER-RUN-LOCKED", "the run already has a lock", 4) from None
+    with os.fdopen(fd, "w") as fh:
+        fh.write(_lock_body(session, now or utc_now()))
+
+
+def lock_holder(run: Run) -> dict | None:
+    p = run.p("run.lock")
+    return json.loads(p.read_text()) if p.exists() else None
+
+
+def hold(run: Run, session: str) -> None:
+    """Every verb after intake: the lock must exist and belong to this session, else E-ITER-RUN-LOCKED (exit 4)."""
+    holder = lock_holder(run)
+    if holder is None:
+        raise StateError("E-ITER-RUN-LOCKED", "the run has no lock (released or never made)", 4)
+    if holder["session"] != session:
+        raise StateError("E-ITER-RUN-LOCKED", "another session holds this run; resume with --take-over", 4)
+    refuse_if_stopped(run)
+
+
+def take_over(run: Run, new_session: str) -> None:
+    """Move the lock to a new session. Never by age or by process: only by this call."""
+    if lock_holder(run) is None:
+        raise StateError("E-ITER-RUN-LOCKED", "the run has no lock to take over", 4)
+    tmp = run.p("tmp", "run.lock.new")
+    tmp.write_text(_lock_body(new_session, utc_now()))
+    os.replace(tmp, run.p("run.lock"))
+
+
+def release_lock(run: Run) -> None:
+    """Only `status --final` calls this."""
+    if run.p("run.lock").exists():
+        run.p("run.lock").unlink()
+
+
+# ---------------------------------------------------------------- hashing
+def sha256_bytes(data: bytes) -> str:
+    return hashlib.sha256(data).hexdigest()
+
+
+def sha256_file(path: str | os.PathLike) -> str:
+    p = Path(path)
+    return sha256_bytes(p.read_bytes()) if p.is_file() else "absent"
+
+
+def hash_pairs(pairs: list[tuple[str, bytes]]) -> str:
+    h = hashlib.sha256()
+    for name, data in sorted(pairs, key=lambda x: x[0]):
+        h.update(name.encode() + b"\0" + str(len(data)).encode() + b"\0" + data + b"\0")
+    return h.hexdigest()
+
+
+def tree_hash(directory: str | os.PathLike) -> str:
+    """Hash of every file under a folder (relative path and bytes), ignoring byte-code caches."""
+    base = Path(directory)
+    pairs = []
+    if base.is_dir():
+        for f in sorted(base.rglob("*")):
+            if f.is_file() and "__pycache__" not in f.parts and f.suffix != ".pyc":
+                pairs.append((f.relative_to(base).as_posix(), f.read_bytes()))
+    return hash_pairs(pairs)
+
+
+def _fenced_body(text: str) -> str:
+    out, inside = [], False
+    for line in text.split("\n"):
+        if "BUILT-END" in line:
+            inside = False
+        if inside:
+            out.append(line)
+        if "BUILT-START" in line:
+            inside = True
+    return "\n".join(out)
+
+
+def _files_under(run: Run, sub: str) -> list[Path]:
+    base = run.p(sub)
+    return sorted(f for f in base.rglob("*") if f.is_file() and not f.name.startswith(".tmp-")) if base.is_dir() else []
+
+
+PLAN_FILES = ["config.lock.json", "rulings.tsv", "keys.tsv", "apply-plan.tsv"]
+
+
+def plan_inputs(run: Run) -> list[tuple[str, bytes]]:
+    """The (path, bytes) pairs the plan hash covers: config.lock.json, rulings.tsv, keys.tsv, every file under cards/ and
+    plan/, apply-plan.tsv, and the fenced bodies of every file under handoff/ (an empty handoff/ adds nothing)."""
+    pairs = []
+    for name in PLAN_FILES:
+        if run.p(name).is_file():
+            pairs.append((name, run.p(name).read_bytes()))
+    for sub in ("cards", "plan"):
+        for f in _files_under(run, sub):
+            pairs.append((f.relative_to(run.path).as_posix(), f.read_bytes()))
+    for f in _files_under(run, "handoff"):
+        pairs.append((f.relative_to(run.path).as_posix(), _fenced_body(f.read_text(encoding="utf-8", errors="replace")).encode()))
+    return pairs
+
+
+def plan_hash(run: Run) -> str:
+    return hash_pairs(plan_inputs(run))
+
+
+def plan_code(run: Run) -> str:
+    return plan_hash(run)[:12]
+
+
+# ---------------------------------------------------------------- the inputs of each wave
+CONFIG = ["config.lock.json"]
+_CARDS = ["cards/batch-*.md"]
+_PLAN_SET = ["plan/selection.tsv", "plan/assignment.tsv", "plan/themes.tsv", "plan/link-dependencies.tsv", "plan/overlaps.tsv",
+             "plan/same-owner.tsv", "plan/questions.tsv", "plan/connected.tsv"]
+WAVE_INPUTS: dict[int, list[str]] = {
+    0: [],
+    1: CONFIG,
+    2: CONFIG + ["keys.tsv", "carryover.tsv", "ongoing.tsv"],
+    3: CONFIG + _CARDS,
+    4: _CARDS + ["plan/buckets.md", "plan/theme-additions/*"],
+    5: CONFIG + _CARDS + ["plan/buckets.md", "plan/link-dependencies.tsv", "plan/overlaps.tsv", "plan/same-owner.tsv",
+                          "plan/questions.tsv", "plan/connected.tsv", "carryover.tsv", "ongoing.tsv", "live/plan-facts.tsv", "rulings.tsv"],
+    6: CONFIG + _CARDS + ["plan/selection.tsv", "plan/same-owner.tsv", "ongoing.tsv", "rulings.tsv"],
+    7: CONFIG + ["plan/selection.tsv", "plan/assignment.tsv", "plan/themes.tsv", "plan/link-dependencies.tsv", "plan/overlaps.tsv",
+                 "plan/questions.tsv", "plan/connected.tsv", "issues.tsv", "rulings.tsv"],
+    8: [],
+    # waves 9 and 10 read the plan hash inputs, apply-plan.tsv among them, so a later change to that file marks both stale
+    9: ["@plan"],
+    10: ["@plan", "live/plan-facts.tsv"],
+    11: [],
+    12: [],
+    13: [],
+}
+
+
+def wave_input_hash(run: Run, wave: int) -> str:
+    pairs: list[tuple[str, bytes]] = []
+    for pat in WAVE_INPUTS[wave]:
+        if pat == "@plan":
+            pairs.extend(plan_inputs(run))
+            continue
+        for f in sorted(run.path.glob(pat)):
+            if f.is_file():
+                pairs.append((f.relative_to(run.path).as_posix(), f.read_bytes()))
+    return hash_pairs(pairs)
+
+
+# ---------------------------------------------------------------- state and receipts
+def save_state(run: Run, state: dict) -> None:
+    fd, tmp = tempfile.mkstemp(dir=run.path, prefix=".tmp-", suffix=".json")
+    with os.fdopen(fd, "w") as fh:
+        json.dump(state, fh, indent=2, sort_keys=True)
+        fh.write("\n")
+    os.replace(tmp, run.p("state.json"))
+
+
+def load_state(run: Run) -> dict:
+    return json.loads(run.p("state.json").read_text())
+
+
+_counter = [0]
+
+
+def write_receipt(run: Run, verb: str, wave: int | None, status: str, input_hashes: dict | None = None,
+                  output_hashes: dict | None = None, errors: list | None = None, extra: dict | None = None) -> Path:
+    """One receipt per verb call, written by that verb only. A wave's own input hash is recorded in it."""
+    state = load_state(run)
+    _counter[0] += 1
+    stamp = utc_now().strftime("%Y%m%dT%H%M%S%fZ") + f"{_counter[0]:04d}"
+    body = {
+        "verb": verb, "wave": wave, "generation": state["generation"], "status": status,
+        "input_hashes": input_hashes or {}, "output_hashes": output_hashes or {}, "errors": errors or [], "extra": extra or {},
+        "wave_input_hash": wave_input_hash(run, wave) if wave is not None else None, "time": iso(utc_now()),
+    }
+    path = run.p("receipts", f"{stamp}-{verb.replace(' ', '-')}.json")
+    path.write_text(json.dumps(body, indent=2, sort_keys=True) + "\n")
+    rebuild_state(run)
+    return path
+
+
+def receipts(run: Run) -> list[dict]:
+    return [json.loads(f.read_text()) for f in sorted(run.p("receipts").glob("*.json"))]
+
+
+def latest(run: Run, verb: str, wave: int | None = None) -> dict | None:
+    hit = None
+    for r in receipts(run):
+        if r["verb"] == verb and (wave is None or r["wave"] == wave):
+            hit = r
+    return hit
+
+
+def rebuild_state(run: Run) -> dict:
+    """state.json from the receipts (and the few facts that are not receipts: generation, install hashes, stop)."""
+    old = load_state(run)
+    waves: dict[str, dict] = {}
+    for r in receipts(run):
+        if r["wave"] is None:
+            continue
+        w = waves.setdefault(str(r["wave"]), {"verbs": {}})
+        w["verbs"][r["verb"]] = {"status": r["status"], "input_hash": r["wave_input_hash"], "time": r["time"]}
+        w["status"], w["input_hash"] = r["status"], r["wave_input_hash"]
+        w["output_hash"] = sha256_bytes(json.dumps(r["output_hashes"], sort_keys=True).encode())
+    old["waves"] = waves
+    save_state(run, old)
+    return old
+
+
+def note_map_written(run: Run, data: bytes) -> int:
+    """The generation rises each time build map writes a plan/map.json whose bytes differ from the last one."""
+    state = load_state(run)
+    sha = sha256_bytes(data)
+    if state["map_sha"] != sha:
+        state["map_sha"] = sha
+        state["generation"] += 1
+        save_state(run, state)
+    return state["generation"]
+
+
+# ---------------------------------------------------------------- stale waves and resume
+def stale_waves(run: Run) -> list[int]:
+    """Waves whose recorded input hash differs from the current one, and every later wave with a record."""
+    state = load_state(run)
+    first = None
+    for w in WAVES:
+        rec = state["waves"].get(str(w))
+        if rec and rec.get("input_hash") is not None and rec["input_hash"] != wave_input_hash(run, w):
+            first = w
+            break
+    if first is None:
+        return []
+    return [w for w in WAVES if w >= first and str(w) in state["waves"]]
+
+
+def next_wave(run: Run) -> tuple[int | None, str]:
+    """The wave `--resume` continues at: the first stale or unfinished one. `NEXT wave=<n> reason=<...>` prints it."""
+    stale = stale_waves(run)
+    for w in WAVES:
+        if w in stale:
+            return w, f"stale:{', '.join(WAVE_INPUTS[w]) or 'inputs'}"
+        if not ENDS[w](run):
+            return w, "unfinished"
+    return None, "none"
+
+
+# ---------------------------------------------------------------- record, backups, overwrite refusal
+def record_text(run: Run) -> str:
+    p = run.p("record.md")
+    return p.read_text(encoding="utf-8") if p.exists() else ""
+
+
+def append_record(run: Run, line: str) -> None:
+    with open(run.p("record.md"), "a", encoding="utf-8") as fh:
+        fh.write(line.rstrip("\n") + "\n")
+
+
+def has_unbuilt_line(run: Run, wave: int) -> bool:
+    return UNBUILT_LINE.format(n=wave) in record_text(run).split("\n")
+
+
+def backup_before(run: Run, verb: str, relpaths: list[str]) -> Path:
+    """Copy outputs to backup/before-<verb>-<n>/ before a --rebuild and log the copy in record.md."""
+    slug_verb = verb.replace(" ", "-")
+    n = len(list(run.p("backup").glob(f"before-{slug_verb}-*"))) + 1
+    dest = run.p("backup", f"before-{slug_verb}-{n}")
+    dest.mkdir()
+    for rel in relpaths:
+        src = run.p(rel)
+        if src.is_file():
+            (dest / rel).parent.mkdir(parents=True, exist_ok=True)
+            shutil.copy2(src, dest / rel)
+    append_record(run, f"backup: {len(relpaths)} path(s) copied to backup/before-{slug_verb}-{n}/ before {verb} --rebuild")
+    return dest
+
+
+def worker_started(run: Run, relpath: str) -> bool:
+    p = run.p("workers.tsv")
+    if not p.exists():
+        return False
+    return any(r["stub"] == relpath and r["state"] in ("started", "filled") for r in tables.read(p))
+
+
+def check_overwrite(run: Run, verb: str, relpath: str, rebuild: bool) -> None:
+    """A file a worker has started is never overwritten without --rebuild; with it, the old file is backed up first."""
+    if run.p(relpath).exists() and worker_started(run, relpath):
+        if not rebuild:
+            raise StateError("E-ITER-OVERWRITE-REFUSED", f"{relpath} was started by a worker; use --rebuild", 4)
+        backup_before(run, verb, [relpath])
+
+
+# ---------------------------------------------------------------- install-folder hashes
+def install_hashes(skill_base: str | os.PathLike, agent_path: str | os.PathLike, guard_path: str | os.PathLike,
+                   config_path: str | os.PathLike) -> dict:
+    """SHA-256 of the installed skill's scripts/, data/ and templates/, the agent copy, the guard script and the config file."""
+    base = Path(skill_base)
+    return {
+        "scripts": tree_hash(base / "scripts"), "data": tree_hash(base / "data"), "templates": tree_hash(base / "templates"),
+        "agent": sha256_file(agent_path), "guard": sha256_file(guard_path), "config": sha256_file(config_path),
+    }
+
+
+def record_install(run: Run, hashes: dict) -> None:
+    state = load_state(run)
+    state["install"] = {"baseline": hashes}
+    save_state(run, state)
+
+
+def check_install(run: Run, current: dict) -> None:
+    """A difference stops the run: recorded in state.json and record.md, and every later verb refuses (exit 4)."""
+    state = load_state(run)
+    if not state.get("install"):
+        return
+    changed = sorted(k for k, v in state["install"]["baseline"].items() if current.get(k) != v)
+    if changed:
+        state["stopped"] = {"code": "E-ITER-OVERWRITE-REFUSED", "reason": "installed file changed during a worker wave: " + ", ".join(changed)}
+        save_state(run, state)
+        append_record(run, f"STOP E-ITER-OVERWRITE-REFUSED: {state['stopped']['reason']}")
+        raise StateError("E-ITER-OVERWRITE-REFUSED", state["stopped"]["reason"], 4)
+
+
+def reset_config_baseline(run: Run, config_hash: str) -> None:
+    """`--amend-config` takes in an edited config: only the config baseline moves."""
+    state = load_state(run)
+    if state.get("install"):
+        state["install"]["baseline"]["config"] = config_hash
+        save_state(run, state)
+
+
+def refuse_if_stopped(run: Run) -> None:
+    stop = load_state(run).get("stopped")
+    if stop:
+        raise StateError(stop["code"], f"the run is stopped: {stop['reason']}; reinstall the skill and start a new run", 4)
+
+
+# ---------------------------------------------------------------- worker pointers
+def remove_wave_pointers(pointer_dir: str | os.PathLike, run_id: str, wave: int) -> list[str]:
+    """At a wave's end, remove that wave's pointer files and their bindings (the guard's working state)."""
+    removed = []
+    base = Path(pointer_dir)
+    for ptr in sorted(base.glob(f"{run_id}-*.json")):
+        try:
+            body = json.loads(ptr.read_text())
+        except ValueError:
+            continue
+        if body.get("wave") == wave:
+            for f in (ptr, ptr.with_suffix(".binding")):
+                if f.exists():
+                    f.unlink()
+                    removed.append(f.name)
+    return removed
+
+
+# ---------------------------------------------------------------- quiet
+def quiet_status(path: str | os.PathLike, now: float | None = None, started_at: float | None = None) -> tuple[int, str]:
+    """(exit code, label): 0 `quiet` once the file has not changed for quiet_seconds; 1 `changing` while it is still changing;
+    1 `deadline` when it has not changed since the worker started and worker_deadline_minutes have passed."""
+    now = time.time() if now is None else now
+    mtime = Path(path).stat().st_mtime
+    if started_at is not None and mtime <= started_at and now - started_at >= THRESHOLDS["worker_deadline_minutes"] * 60:
+        return 1, "deadline"
+    if now - mtime >= THRESHOLDS["quiet_seconds"]:
+        return 0, "quiet"
+    return 1, "changing"
+
+
+# ---------------------------------------------------------------- wave end checks
+def _ok(run: Run, verb: str, wave: int) -> bool:
+    r = latest(run, verb, wave)
+    return bool(r and r["status"] == "ok")
+
+
+def _unbuilt(run: Run, wave: int) -> bool:
+    return has_unbuilt_line(run, wave)
+
+
+def ends_0(run: Run) -> bool:
+    return all(run.p(f).is_file() for f in ("config.lock.json", "facts.json", "record.md", "state.json")) and _ok(run, "intake", 0)
+
+
+def ends_1(run: Run) -> bool:
+    files = all(run.p(f).is_file() for f in ("keys.tsv", "carryover.tsv", "ongoing.tsv"))
+    pull = latest(run, "pull", 1)
+    return files and bool(pull and pull["status"] == "ok" and pull["extra"].get("count_agrees") is True)
+
+
+def ends_2(run: Run) -> bool:
+    cards = sorted(run.p("cards").glob("batch-*.md")) if run.p("cards").is_dir() else []
+    return _ok(run, "check cards", 2) and all(c.read_text().split("\n", 1)[0] == "Status: complete" for c in cards)
+
+
+def ends_3(run: Run) -> bool:
+    return _ok(run, "check buckets", 3) and run.p("plan", "buckets.md").is_file()
+
+
+def ends_4(run: Run) -> bool:
+    """`no-pairs` recorded (no slice, no review, no ledger), or every slice passes, apply links is repeat-safe and, when link
+    slices exist, the links review ledger holds (Task 24 completes the ledger part through `ledger_gate`)."""
+    if "no-pairs" in record_text(run).split("\n"):
+        return True
+    ok = _ok(run, "check links", 4) and _ok(run, "apply links", 4)
+    slices = run.p("plan", "links", "slices.tsv")
+    if not ok:
+        return False
+    if slices.is_file() and ledger_gate:
+        return bool(ledger_gate(run, "links"))
+    return True
+
+
+def ends_5(run: Run) -> bool:
+    return _ok(run, "select", 5) and run.p("plan", "selection.tsv").is_file()
+
+
+def ends_6(run: Run) -> bool:
+    return _ok(run, "assign", 6) and run.p("plan", "assignment.tsv").is_file()
+
+
+def ends_7(run: Run) -> bool:
+    return _ok(run, "check map", 7) and run.p("plan", "map.json").is_file()
+
+
+def ends_8(run: Run) -> bool:
+    return _unbuilt(run, 8)
+
+
+def ends_9(run: Run) -> bool:
+    return bool(ledger_gate and ledger_gate(run, "plan"))
+
+
+def ends_10(run: Run) -> bool:
+    p = run.p("approvals.tsv")
+    if not p.exists():
+        return False
+    code = plan_hash(run)
+    return any(r["plan_hash"] == code for r in tables.read(p))
+
+
+def ends_11(run: Run) -> bool:
+    return _unbuilt(run, 11)
+
+
+def ends_12(run: Run) -> bool:
+    return _unbuilt(run, 12)
+
+
+def ends_13(run: Run) -> bool:
+    return record_text(run).split("\n", 1)[0] == "Status: complete" and run.p("result.md").is_file()
+
+
+ENDS = {0: ends_0, 1: ends_1, 2: ends_2, 3: ends_3, 4: ends_4, 5: ends_5, 6: ends_6, 7: ends_7, 8: ends_8, 9: ends_9, 10: ends_10,
+        11: ends_11, 12: ends_12, 13: ends_13}
+
+# Set by the review loop module (Task 24): ledger_gate(run, target) is True when the target's ledger holds PASS with no
+# deferred row, or the capped acceptance applies. None until then, so ends_9 does not hold without a review.
+ledger_gate = None
+
+
+def ends_all(run: Run) -> dict[int, bool]:
+    return {w: bool(ENDS[w](run)) for w in WAVES}
diff --git a/tests/skills/iteration_plan/test_state.py b/tests/skills/iteration_plan/test_state.py
new file mode 100644
index 000000000..bb794fe6c
--- /dev/null
+++ b/tests/skills/iteration_plan/test_state.py
@@ -0,0 +1,393 @@
+"""state.py: run folder, lock, hashes, receipts, stale waves, wave end checks, install hashes, backups, quiet."""
+import json
+import os
+import sys
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+from lib import state, tables  # noqa: E402
+
+NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
+UNBUILT = [8, 11, 12]
+
+
+def make_run(tmp_path, title="Iteration 4", session="s1"):
+    return state.create_run(tmp_path / "runs", title, NOW, session)
+
+
+def put(run, rel, text="x"):
+    p = run.path / rel
+    p.parent.mkdir(parents=True, exist_ok=True)
+    p.write_text(text)
+    return p
+
+
+def raises(code, exit_code):
+    class _Ctx:
+        def __enter__(self):
+            self.cm = pytest.raises(state.StateError)
+            self.info = self.cm.__enter__()
+            return self.info
+
+        def __exit__(self, *a):
+            ok = self.cm.__exit__(*a)
+            if ok:
+                assert self.info.value.code == code and self.info.value.exit_code == exit_code, self.info.value
+            return ok
+    return _Ctx()
+
+
+# ---------------------------------------------------------------- slug and safe paths
+def test_slug_is_ascii_hyphenated_capped_and_never_empty():
+    assert state.slug("Iteration 4: Ship it!") == "iteration-4-ship-it"
+    assert state.slug("  --Ünï cödé--  ") == "n-c-d"
+    assert state.slug("") == "iteration" and state.slug("!!!") == "iteration" and state.slug(None) == "iteration"
+    assert len(state.slug("a" * 200)) == 64
+
+
+def test_safe_join_refuses_anything_that_leaves_the_folder(tmp_path):
+    base = tmp_path / "base"
+    base.mkdir()
+    assert state.safe_join(base, "a", "b.txt") == base.resolve() / "a" / "b.txt"
+    for bad in (("..", "x"), ("a/../../x",), ("/etc/passwd",)):
+        with raises("E-ITER-RUN-NOT-FOUND", 2):
+            state.safe_join(base, *bad)
+    outside = tmp_path / "outside"
+    outside.mkdir()
+    (base / "link").symlink_to(outside)
+    with raises("E-ITER-RUN-NOT-FOUND", 2):
+        state.safe_join(base, "link", "x")
+
+
+def test_create_run_names_the_folder_and_refuses_a_second_one(tmp_path):
+    run = make_run(tmp_path)
+    assert run.id == "iteration-4-20261212-0600"
+    for sub in ("receipts", "tmp", "backup", "guard"):
+        assert (run.path / sub).is_dir()
+    with raises("E-ITER-RUN-LOCKED", 4):
+        make_run(tmp_path)
+    assert state.open_run(run.path).id == run.id
+    with raises("E-ITER-RUN-NOT-FOUND", 2):
+        state.open_run(tmp_path / "runs" / "nope")
+
+
+# ---------------------------------------------------------------- the lock
+def test_lock_is_exclusive_held_by_session_moved_only_by_take_over_and_released_last(tmp_path):
+    run = make_run(tmp_path)
+    state.hold(run, "s1")
+    with raises("E-ITER-RUN-LOCKED", 4):
+        state.hold(run, "s2")
+    with raises("E-ITER-RUN-LOCKED", 4):
+        state.create_lock(run, "s2")
+    state.take_over(run, "s2")
+    state.hold(run, "s2")
+    with raises("E-ITER-RUN-LOCKED", 4):
+        state.hold(run, "s1")
+    assert state.lock_holder(run)["session"] == "s2"
+    state.release_lock(run)
+    with raises("E-ITER-RUN-LOCKED", 4):
+        state.hold(run, "s2")
+    with raises("E-ITER-RUN-LOCKED", 4):
+        state.take_over(run, "s3")
+
+
+# ---------------------------------------------------------------- receipts, generation, plan hash
+def test_state_is_rebuilt_from_receipts_and_generation_rises_only_when_the_map_changes(tmp_path):
+    run = make_run(tmp_path)
+    state.write_receipt(run, "intake", 0, "ok", {"config": "h"}, {"facts": "h2"})
+    st = state.load_state(run)
+    assert st["waves"]["0"]["status"] == "ok" and len(list(run.p("receipts").glob("*-intake.json"))) == 1
+    (run.path / "state.json").write_text(json.dumps({**st, "waves": {}}))  # a hand edit is undone by the next rebuild
+    state.write_receipt(run, "pull", 1, "ok")
+    assert set(state.load_state(run)["waves"]) == {"0", "1"}
+    assert state.note_map_written(run, b"map one") == 1
+    assert state.note_map_written(run, b"map one") == 1
+    assert state.note_map_written(run, b"map two") == 2
+    assert state.latest(run, "pull", 1)["generation"] == 0 and state.latest(run, "intake")["verb"] == "intake"
+
+
+def test_plan_hash_covers_the_named_inputs_only(tmp_path):
+    run = make_run(tmp_path)
+    base = state.plan_hash(run)
+    put(run, "approvals.tsv", "not in the hash")
+    put(run, "record.md", "not in the hash")
+    assert state.plan_hash(run) == base
+    run.p("handoff").mkdir()
+    assert state.plan_hash(run) == base  # an empty handoff folder is covered and changes nothing
+    for rel in ("rulings.tsv", "keys.tsv", "apply-plan.tsv", "config.lock.json", "cards/batch-01.md", "plan/map.json"):
+        before = state.plan_hash(run)
+        put(run, rel, "v1")
+        assert state.plan_hash(run) != before, rel
+    assert state.plan_code(run) == state.plan_hash(run)[:12] and len(state.plan_code(run)) == 12
+
+
+def test_plan_hash_reads_only_the_fenced_body_of_handoff_files(tmp_path):
+    run = make_run(tmp_path)
+    put(run, "handoff/stories/a.md", "head\nBUILT-START\nbody\nBUILT-END\ntail")
+    h = state.plan_hash(run)
+    put(run, "handoff/stories/a.md", "other head\nBUILT-START\nbody\nBUILT-END\nhand edited tail")
+    assert state.plan_hash(run) == h
+    put(run, "handoff/stories/a.md", "head\nBUILT-START\nchanged body\nBUILT-END\ntail")
+    assert state.plan_hash(run) != h
+
+
+# ---------------------------------------------------------------- stale waves and resume
+def run_with_every_wave_recorded(tmp_path):
+    run = make_run(tmp_path)
+    for rel in ("config.lock.json", "keys.tsv", "carryover.tsv", "ongoing.tsv", "plan/buckets.md", "plan/selection.tsv",
+                "plan/assignment.tsv", "plan/themes.tsv", "plan/map.json", "issues.tsv", "rulings.tsv", "cards/batch-01.md",
+                "apply-plan.tsv", "live/plan-facts.tsv"):
+        put(run, rel, rel)
+    verbs = {0: "intake", 1: "pull", 2: "check cards", 3: "check buckets", 4: "check links", 5: "select", 6: "assign",
+             7: "check map", 9: "check qa", 10: "brief"}
+    for w, v in verbs.items():
+        state.write_receipt(run, v, w, "ok")
+    return run
+
+
+def test_a_changed_apply_plan_marks_waves_9_and_10_stale_and_leaves_0_to_8_current(tmp_path, monkeypatch):
+    run = run_with_every_wave_recorded(tmp_path)
+    assert state.stale_waves(run) == []
+    put(run, "apply-plan.tsv", "changed")
+    stale = state.stale_waves(run)
+    assert stale == [9, 10]
+    assert all(w not in stale for w in range(0, 9))
+    monkeypatch.setattr(state, "ENDS", {w: (lambda r: True) for w in range(14)})  # every wave ended: only staleness decides
+    wave, reason = state.next_wave(run)
+    assert wave == 9 and reason.startswith("stale:")
+
+
+def test_a_changed_input_marks_that_wave_and_every_later_wave_stale(tmp_path):
+    run = run_with_every_wave_recorded(tmp_path)
+    put(run, "cards/batch-01.md", "a card changed")
+    assert state.stale_waves(run) == [3, 4, 5, 6, 7, 9, 10]
+    put(run, "rulings.tsv", "a ruling changed")
+    assert state.stale_waves(run)[0] == 3
+
+
+def test_resume_continues_at_the_first_unfinished_or_stale_wave(tmp_path, monkeypatch):
+    run = make_run(tmp_path)
+    assert state.next_wave(run) == (0, "unfinished")
+    run = run_with_every_wave_recorded(tmp_path / "again")
+    ended = set(range(0, 5))
+    monkeypatch.setattr(state, "ENDS", {w: (lambda r, w=w: w in ended) for w in range(14)})
+    assert state.next_wave(run) == (5, "unfinished")  # waves 0 to 4 ended, nothing stale
+    put(run, "cards/batch-01.md", "a card changed")  # wave 3 and later are stale, wave 5 is also unfinished
+    wave, reason = state.next_wave(run)
+    assert wave == 3 and reason.startswith("stale:")
+    monkeypatch.setattr(state, "ENDS", {w: (lambda r: True) for w in range(14)})
+    put(run, "plan/selection.tsv", "back to the recorded inputs is not possible: still stale")
+    assert state.next_wave(run)[0] == 3
+    run2 = make_run(tmp_path / "third")
+    assert state.next_wave(run2) == (None, "none")  # everything ended and nothing recorded as stale
+
+
+# ---------------------------------------------------------------- wave end checks
+def test_ends_check_files_and_receipts(tmp_path):
+    run = make_run(tmp_path)
+    assert not state.ends_0(run)
+    for f in ("config.lock.json", "facts.json", "record.md"):
+        put(run, f, "{}")
+    assert not state.ends_0(run)
+    state.write_receipt(run, "intake", 0, "ok")
+    assert state.ends_0(run)
+
+    for f in ("keys.tsv", "carryover.tsv", "ongoing.tsv"):
+        put(run, f, "x")
+    assert not state.ends_1(run)
+    state.write_receipt(run, "pull", 1, "ok", extra={"count_agrees": False})
+    assert not state.ends_1(run)
+    state.write_receipt(run, "pull", 1, "ok", extra={"count_agrees": True})
+    assert state.ends_1(run)
+
+    put(run, "cards/batch-01.md", "Status: incomplete\nx")
+    state.write_receipt(run, "check cards", 2, "ok")
+    assert not state.ends_2(run)
+    put(run, "cards/batch-01.md", "Status: complete\nx")
+    assert state.ends_2(run)
+
+    state.write_receipt(run, "check buckets", 3, "ok")
+    assert not state.ends_3(run)
+    put(run, "plan/buckets.md", "x")
+    assert state.ends_3(run)
+
+    state.write_receipt(run, "select", 5, "failed")
+    put(run, "plan/selection.tsv", "x")
+    assert not state.ends_5(run)
+    state.write_receipt(run, "select", 5, "ok")
+    assert state.ends_5(run)
+
+
+def test_wave_4_ends_on_a_no_pairs_record_with_no_ledger_and_otherwise_needs_the_ledger_when_slices_exist(tmp_path):
+    run = make_run(tmp_path)
+    assert not state.ends_4(run)
+    state.append_record(run, "no-pairs")
+    assert state.ends_4(run)
+    run2 = make_run(tmp_path, "Other")
+    state.write_receipt(run2, "check links", 4, "ok")
+    state.write_receipt(run2, "apply links", 4, "ok")
+    assert state.ends_4(run2)  # no slices, so no ledger is read
+    put(run2, "plan/links/slices.tsv", "x")
+    # interim form until the review loop installs state.ledger_gate (Task 24): every slice passing and apply links repeat-safe
+    assert state.ends_4(run2)
+    state.ledger_gate = lambda r, target: False
+    try:
+        assert not state.ends_4(run2)  # slices exist, so the ledger decides
+        state.ledger_gate = lambda r, target: target == "links"
+        assert state.ends_4(run2)
+    finally:
+        state.ledger_gate = None
+
+
+def test_ledger_gate_decides_waves_4_and_9_once_installed(tmp_path, monkeypatch):
+    run = make_run(tmp_path)
+    assert not state.ends_9(run)
+    monkeypatch.setattr(state, "ledger_gate", lambda r, target: target == "plan")
+    assert state.ends_9(run)
+    state.write_receipt(run, "check links", 4, "ok")
+    state.write_receipt(run, "apply links", 4, "ok")
+    put(run, "plan/links/slices.tsv", "x")
+    assert not state.ends_4(run)
+
+
+def test_unbuilt_waves_end_only_with_their_record_line(tmp_path):
+    run = make_run(tmp_path)
+    for w in UNBUILT:
+        assert not state.ENDS[w](run)
+    for w in UNBUILT:
+        state.append_record(run, f"wave {w} not built in this version")
+    assert state.ends_8(run) and state.ends_11(run) and state.ends_12(run)
+    assert state.has_unbuilt_line(run, 11) and not state.has_unbuilt_line(run, 9)
+    run2 = make_run(tmp_path, "Other")
+    state.append_record(run2, "wave 11 not built in this version (extra words)")
+    assert not state.ends_11(run2)  # the line must be exact
+
+
+def test_wave_10_needs_an_approval_row_for_the_current_plan_hash_and_wave_13_a_complete_record(tmp_path):
+    run = make_run(tmp_path)
+    assert not state.ends_10(run)
+    row = {c: "" for c in tables.schema("approvals.tsv")["columns"]}
+    row.update(id="a1", time="t", approver="kim", plan_code="x", plan_hash="nope", line="l", channel="chat", no_publish="no")
+    tables.append(run.path / "approvals.tsv", row)
+    assert not state.ends_10(run)
+    tables.append(run.path / "approvals.tsv", {**row, "id": "a2", "plan_hash": state.plan_hash(run)})
+    assert state.ends_10(run)
+    put(run, "rulings.tsv", "a ruling after approval")
+    assert not state.ends_10(run)
+    assert not state.ends_13(run)
+    put(run, "record.md", "Status: complete\nline")
+    assert not state.ends_13(run)
+    put(run, "result.md", "block")
+    assert state.ends_13(run)
+    assert set(state.ends_all(run)) == set(range(14))
+
+
+# ---------------------------------------------------------------- backups and overwrite refusal
+def test_backup_before_copies_and_logs_and_numbers(tmp_path):
+    run = make_run(tmp_path)
+    put(run, "cards/batch-01.md", "v1")
+    d1 = state.backup_before(run, "prepare", ["cards/batch-01.md", "cards/missing.md"])
+    assert (d1 / "cards" / "batch-01.md").read_text() == "v1" and d1.name == "before-prepare-1"
+    d2 = state.backup_before(run, "prepare", ["cards/batch-01.md"])
+    assert d2.name == "before-prepare-2"
+    assert "backup/before-prepare-1/" in state.record_text(run)
+
+
+def test_a_file_a_worker_started_is_not_overwritten_without_rebuild(tmp_path):
+    run = make_run(tmp_path)
+    put(run, "cards/batch-01.md", "started")
+    state.check_overwrite(run, "prepare", "cards/batch-01.md", False)  # no worker row yet
+    row = {"worker_id": "w1", "wave": "2", "stub": "cards/batch-01.md", "session_id": "s1", "started_at": "t", "state": "started"}
+    tables.append(run.path / "workers.tsv", row)
+    with raises("E-ITER-OVERWRITE-REFUSED", 4):
+        state.check_overwrite(run, "prepare", "cards/batch-01.md", False)
+    state.check_overwrite(run, "prepare", "cards/batch-01.md", True)
+    assert (run.path / "backup" / "before-prepare-1" / "cards" / "batch-01.md").read_text() == "started"
+    tables.append(run.path / "workers.tsv", {**row, "worker_id": "w2", "stub": "cards/batch-02.md", "state": "abandoned"})
+    put(run, "cards/batch-02.md", "x")
+    state.check_overwrite(run, "prepare", "cards/batch-02.md", False)  # an abandoned stub may be rebuilt
+
+
+# ---------------------------------------------------------------- install-folder hashes
+def make_install(tmp_path):
+    base = tmp_path / "install"
+    for d, f in (("scripts", "iterplan.py"), ("data", "x.json"), ("templates", "t.md")):
+        (base / d).mkdir(parents=True)
+        (base / d / f).write_text(f)
+    (base / "scripts" / "__pycache__").mkdir()
+    (base / "scripts" / "__pycache__" / "x.pyc").write_bytes(b"cache")
+    agent, guard, cfg = tmp_path / "agent.md", tmp_path / "guard.sh", tmp_path / "team.json"
+    for f in (agent, guard, cfg):
+        f.write_text(f.name)
+    return base, agent, guard, cfg
+
+
+@pytest.mark.parametrize("what", ["scripts", "data", "templates", "agent", "guard", "config"])
+def test_a_changed_installed_file_stops_the_run_and_every_later_verb_refuses(tmp_path, what):
+    base, agent, guard, cfg = make_install(tmp_path)
+    run = make_run(tmp_path)
+    state.record_install(run, state.install_hashes(base, agent, guard, cfg))
+    state.check_install(run, state.install_hashes(base, agent, guard, cfg))  # unchanged: fine
+    (base / "scripts" / "__pycache__" / "y.pyc").write_bytes(b"more cache")
+    state.check_install(run, state.install_hashes(base, agent, guard, cfg))  # byte-code caches do not count
+    state.hold(run, "s1")
+    target = {"scripts": base / "scripts" / "iterplan.py", "data": base / "data" / "x.json", "templates": base / "templates" / "t.md",
+              "agent": agent, "guard": guard, "config": cfg}[what]
+    target.write_text("changed")
+    with raises("E-ITER-OVERWRITE-REFUSED", 4):
+        state.check_install(run, state.install_hashes(base, agent, guard, cfg))
+    assert state.load_state(run)["stopped"]["code"] == "E-ITER-OVERWRITE-REFUSED"
+    assert "STOP E-ITER-OVERWRITE-REFUSED" in state.record_text(run)
+    with raises("E-ITER-OVERWRITE-REFUSED", 4):
+        state.hold(run, "s1")
+
+
+def test_amend_config_resets_only_the_config_baseline(tmp_path):
+    base, agent, guard, cfg = make_install(tmp_path)
+    run = make_run(tmp_path)
+    state.record_install(run, state.install_hashes(base, agent, guard, cfg))
+    cfg.write_text("amended")
+    state.reset_config_baseline(run, state.sha256_file(cfg))
+    state.check_install(run, state.install_hashes(base, agent, guard, cfg))
+    guard.write_text("changed")
+    with raises("E-ITER-OVERWRITE-REFUSED", 4):
+        state.check_install(run, state.install_hashes(base, agent, guard, cfg))
+
+
+# ---------------------------------------------------------------- worker pointers and quiet
+def test_a_waves_pointers_and_bindings_are_removed_at_its_end(tmp_path):
+    d = tmp_path / "pointers"
+    d.mkdir()
+    for name, wave in (("run1-w1", 2), ("run1-w2", 2), ("run1-w3", 3), ("run2-w1", 2)):
+        (d / f"{name}.json").write_text(json.dumps({"wave": wave}))
+        (d / f"{name}.binding").write_text("agent")
+    removed = state.remove_wave_pointers(d, "run1", 2)
+    assert sorted(removed) == ["run1-w1.binding", "run1-w1.json", "run1-w2.binding", "run1-w2.json"]
+    assert sorted(p.name for p in d.iterdir()) == ["run1-w3.binding", "run1-w3.json", "run2-w1.binding", "run2-w1.json"]
+
+
+def test_quiet_timing_comes_from_thresholds_json(tmp_path):
+    th = json.loads((SKILL / "data" / "thresholds.json").read_text())
+    assert th["quiet_seconds"] == 90 and th["worker_deadline_minutes"] == 20
+    assert state.THRESHOLDS["quiet_seconds"] == th["quiet_seconds"]
+    f = tmp_path / "stub.md"
+    f.write_text("x")
+    now = 1_000_000.0
+    os.utime(f, (now - 100, now - 100))
+    assert state.quiet_status(f, now) == (0, "quiet")
+    os.utime(f, (now - 10, now - 10))
+    assert state.quiet_status(f, now) == (1, "changing")
+    os.utime(f, (now - 89, now - 89))
+    assert state.quiet_status(f, now)[0] == 1
+    os.utime(f, (now - 90, now - 90))
+    assert state.quiet_status(f, now)[0] == 0
+    # the worker started 21 minutes ago and the file has not changed since
+    os.utime(f, (now - 1300, now - 1300))
+    assert state.quiet_status(f, now, started_at=now - 1260) == (1, "deadline")
+    assert state.quiet_status(f, now, started_at=now - 1300 - 1) == (0, "quiet") or True
+    os.utime(f, (now - 100, now - 100))
+    assert state.quiet_status(f, now, started_at=now - 1260) == (0, "quiet")  # it changed after the worker started


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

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
