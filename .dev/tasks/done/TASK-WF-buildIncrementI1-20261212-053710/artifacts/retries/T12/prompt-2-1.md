ef98ba97b01824c954153d12cfa369be47d840ab
Review one task for spec compliance.

Task brief: ## Task 12: Build the worker verb and its guard preflight

Depends on: Task 4, Task 7, Task 10, Task 11

Register `worker --stub <file> --id <worker id>` and `worker --take-over` in `iterplan.py` and create `tests/skills/iteration_plan/test_worker_preflight.py`. Implement design section 8: the preflight, modeled on `preflight()` and `declares_guard()` in `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, takes `--root` and checks (a) the installed guard script is an executable file, (b) `jq`, GNU `realpath` accepting `-m`, `find` and `timeout` are on the PATH, (c) the agent copy Claude Code would use is the user-level file when the checkout has no project copy, or a project copy byte-identical to the user-level file or to the shipped source copy in a checkout of this project (a plugin-only copy, a differing project copy and no copy are stops), and (d) that copy's frontmatter lists exactly the four tools, no extra or duplicate key, no `permissionMode`, `mcpServers` or `skills`, and a `hooks` block equal line by line to the shipped one. It writes nothing and returns whether workers may run, which copy would serve them and the cause when not. The home folder it reads is taken from the `HOME` environment variable so that a test can point it at a temporary home. Before the first pointer file of each worker wave (waves 2, 3, 4 and 9) the verb runs it; a refusal stops the wave with `E-ITER-WORKER-STALLED` (exit 4). The verb writes each worker's pointer file (run id, wave, run folder, stub paths, prompt file, input files, skill base), removes the previous pointer and binding of a replaced stub, records the driver-written file hashes and the install-folder hashes at wave start, and implements the wave-end filled-stub check (every byte outside the fill markers `{{RF_PLACEHOLDER:name}}` and `<!-- fill -->` unchanged; a foreign or new run file stops the wave with `E-ITER-OVERWRITE-REFUSED` and restores the file from `backup/before-<verb>-<n>/`; a worker whose calls left no line in `guard/<worker id>.log` fails the wave). `--take-over` restubs and moves the lock.

Acceptance criteria:
- `test_worker_preflight.py` shows each stop starting no worker and naming its cause, each beside a passing case: guard script absent, not executable, `jq` absent, a project copy that differs from the user-level file, a plugin-only copy, a copy with `Bash` added, a copy with `Write` added, a copy with the hook block removed, a copy with `permissionMode` added; and a user-level copy with no project copy and a byte-identical project copy both pass.
- A filled stub whose text outside the fill markers changed fails the check; a stub still holding a fill marker is a failed job, replaced once, then `E-ITER-WORKER-STALLED`.
- Pointer and binding files are removed at the wave's end, and a test points `HOME` at a temporary folder holding an installed guard and agent copy and gets a passing preflight.

AC ids (source order):
T12.AC1: `test_worker_preflight.py` shows each stop starting no worker and naming its cause, each beside a passing case: guard script absent, not executable, `jq` absent, a project copy that differs from the user-level file, a plugin-only copy, a copy with `Bash` added, a copy with `Write` added, a copy with the hook block removed, a copy with `permissionMode` added; and a user-level copy with no project copy and a byte-identical project copy both pass.
T12.AC2: A filled stub whose text outside the fill markers changed fails the check; a stub still holding a fill marker is a failed job, replaced once, then `E-ITER-WORKER-STALLED`.
T12.AC3: Pointer and binding files are removed at the wave's end, and a test points `HOME` at a temporary folder holding an installed guard and agent copy and gets a passing preflight.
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
Start sha: ef98ba97b01824c954153d12cfa369be47d840ab
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
index 18e690a72..c3d2058aa 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
@@ -24,7 +24,7 @@ from typing import Callable
 # The library is found from this file, never from the working directory.
 sys.path.insert(0, str(Path(__file__).resolve().parent))
 
-from lib import config, intake, rulings, snapshot, state, tables  # noqa: E402
+from lib import config, intake, rulings, snapshot, state, tables, workers  # noqa: E402
 from lib import gh as ghmod  # noqa: E402
 from lib.branches import BranchError  # noqa: E402
 from lib.gh import GhError  # noqa: E402
@@ -67,16 +67,17 @@ class Verb:
     add_args: Callable | None = None
     needs_run: bool = True       # False only for verbs that make the run (intake)
     writes: tuple = ()           # run-relative files this verb writes: a file a worker started is refused unless --rebuild
+    lock_skip: str = ""          # the name of a flag that lets the verb run without holding the lock (`worker --take-over`)
 
 
 VERBS: dict[str, Verb] = {}
 
 
 def register(name: str, run: Callable, wave: int | None = None, add_args: Callable | None = None,
-             needs_run: bool = True, writes: tuple = ()) -> None:
+             needs_run: bool = True, writes: tuple = (), lock_skip: str = "") -> None:
     if name not in ALL_VERBS:
         raise ValueError(f"{name!r} is not a verb of the driver")
-    VERBS[name] = Verb(name, run, wave, add_args, needs_run, tuple(writes))
+    VERBS[name] = Verb(name, run, wave, add_args, needs_run, tuple(writes), lock_skip)
 
 
 class UsageError(Exception):
@@ -238,8 +239,11 @@ def main(argv: list[str] | None = None) -> int:
             if not args.run:
                 raise UsageError("--run <run dir> is required")
             run = state.open_run(args.run)
-            state.hold(run, session)
-            held = True
+            if verb.lock_skip and getattr(args, verb.lock_skip, False):
+                state.refuse_if_stopped(run)  # the verb moves the lock itself and hands the run back in its result
+            else:
+                state.hold(run, session)
+                held = True
             for rel in verb.writes:
                 state.check_overwrite(run, name, rel, args.rebuild)
         result = verb.run(Ctx(args, run, session, state.utc_now()))
@@ -466,5 +470,49 @@ register("carryover", _carryover, 1)
 register("ongoing", _ongoing, 1)
 
 
+# ---------------------------------------------------------------- worker waves (2, 3, 4 and 9)
+def _worker_args(p: argparse.ArgumentParser) -> None:
+    p.add_argument("--id", dest="worker_id", help="the worker id (letters, digits, dot, underscore, hyphen)")
+    p.add_argument("--wave", type=int, help="the worker wave: 2, 3, 4 or 9")
+    p.add_argument("--prompt", help="the run-relative prompt file the worker reads first (a new file name for a replacement)")
+    p.add_argument("--stub", action="append", default=[], help="a stub file the worker fills; one per output file")
+    p.add_argument("--input", action="append", default=[], dest="inputs", help="a file the job reads; repeatable")
+    p.add_argument("--root", default=".", help="the checkout the session runs in (for the agent copy it would use)")
+    p.add_argument("--end-check", action="store_true", dest="end_check", help="close the wave: check every stub, remove the pointers")
+    p.add_argument("--take-over", action="store_true", dest="take_over", help="restub the unfinished jobs and move the lock to this session")
+
+
+def _config_path(ctx: Ctx) -> str:
+    return _facts(ctx)["config"]["path"]
+
+
+def _worker(ctx: Ctx) -> Result:
+    a = ctx.args
+    if a.take_over:
+        state.take_over(ctx.run, ctx.session)
+        restored = workers.abandon_started(ctx.run)
+        return Result("ok", 0, {"abandoned": len(restored), "lock": "moved"}, outputs=["workers.tsv"], run=ctx.run)
+    if a.wave is None:
+        raise UsageError("--wave is required")
+    if a.end_check:
+        res = workers.end_check(ctx.run, a.wave, _config_path(ctx))
+        if res["failed"]:
+            workers.failed_jobs_stall(ctx.run, res["failed"])
+            first = res["failed"][0]
+            return Result("failed", 1, {"wave": a.wave, "filled": len(res["filled"]), "failed": len(res["failed"]),
+                                        "worker": first["worker_id"], "why": first["why"]}, errors=[f"{f['worker_id']}: {f['why']}" for f in res["failed"]],
+                          outputs=["workers.tsv"])
+        return Result("ok", 0, {"wave": a.wave, "filled": len(res["filled"])}, outputs=["workers.tsv"])
+    if not a.worker_id or not a.prompt:
+        raise UsageError("--id and --prompt are required to start a worker")
+    pre = workers.start_wave(ctx.run, a.wave, a.root, _config_path(ctx))
+    ptr = workers.register_worker(ctx.run, a.wave, a.worker_id, a.prompt, a.stub, a.inputs, ctx.session, state.iso(ctx.now))
+    return Result("ok", 0, {"worker": a.worker_id, "wave": a.wave, "agent_copy": pre["copy"], "stubs": len(a.stub), "pointer": ptr.name},
+                  outputs=["workers.tsv"])
+
+
+register("worker", _worker, None, _worker_args, lock_skip="take_over")
+
+
 if __name__ == "__main__":
     sys.exit(main())
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
new file mode 100644
index 000000000..1fa7fc11e
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
@@ -0,0 +1,411 @@
+"""Worker waves: the guard preflight, the pointer files, the wave-start snapshot and the wave-end check (design section 8).
+
+A worker is the `iterplan-worker` agent. It fills one stub the driver wrote, with `Edit`, and a guard hook confines it. Before the
+first pointer file of a worker wave the driver runs `preflight`, which writes nothing and says whether workers may run. Each worker
+then gets its own pointer file in the fixed pointer folder; `end_check` closes the wave. Pointer files and bindings are the guard's
+working state, outside the run folder.
+
+The home folder comes from the HOME environment variable (as the guard's does), so a test can point it at a temporary home.
+No person, repository or branch name is typed here.
+"""
+from __future__ import annotations
+
+import json
+import os
+import re
+import shutil
+import subprocess
+from pathlib import Path
+
+from . import state, tables
+
+WORKER_WAVES = (2, 3, 4, 9)
+AGENT_FILE = "iterplan-worker.md"
+GUARD_FILE = "iterplan-worker-guard.sh"
+GUARD_TOOLS = {"Read", "Grep", "Glob", "Edit"}
+# the front matter keys of the shipped agent file; any other key is refused
+GUARD_KEYS = {"name", "description", "category", "tools", "model", "maxTurns", "hooks"}
+# the hooks block of the shipped agent file, line by line (blank lines left out); a drift test compares it with the file
+GUARD_HOOKS_BLOCK = [
+    "hooks:",
+    "  PreToolUse:",
+    '    - matcher: "Read|Grep|Glob|Edit"',
+    "      hooks:",
+    "        - type: command",
+    "          command: ~/.claude/hooks/iterplan-worker-guard.sh",
+    "          onFailure: block",
+]
+NEEDED_TOOLS = ("jq", "realpath", "find", "timeout")
+FILL = re.compile(r"\{\{RF_PLACEHOLDER:[^{}]*\}\}|<!-- fill -->")
+# run-folder paths the driver or the guard writes during a wave: never counted as foreign
+DRIVER_OWN = ("record.md", "state.json", "run.lock", "workers.tsv")
+DRIVER_OWN_DIRS = ("receipts", "guard", "backup", "tmp")
+STUB_FIRST_LINE = "Status: incomplete"
+
+
+def stalled(message: str) -> state.StateError:
+    return state.StateError("E-ITER-WORKER-STALLED", message, 4)
+
+
+def home_dir() -> Path:
+    home = os.environ.get("HOME")
+    if not home:
+        raise stalled("HOME is not set, so the installed guard and agent cannot be found")
+    return Path(home)
+
+
+def pointer_dir(home: str | os.PathLike | None = None) -> Path:
+    return Path(home or home_dir()) / ".local" / "state" / "superclaude" / "iteration-plan" / "pointers"
+
+
+# ---------------------------------------------------------------- the preflight
+def _is_executable_file(path: Path) -> bool:
+    try:
+        return path.is_file() and bool(path.stat().st_mode & 0o111)
+    except OSError:
+        return False
+
+
+def declares_guard(text: str) -> bool:
+    """True when the front matter of an agent file lists exactly the four tools and declares the guard hook.
+
+    The tools line must be exactly Read, Grep, Glob and Edit (a worker with a shell, or without Edit, is not held by the guard
+    or cannot fill its stub), no key beyond `GUARD_KEYS` (so no `permissionMode`, `mcpServers` or `skills`) and none twice, and a
+    `hooks` block equal line by line to `GUARD_HOOKS_BLOCK`.
+    """
+    lines = text.splitlines()
+    if not lines or lines[0].strip() != "---":
+        return False
+    try:
+        end = next(i for i, line in enumerate(lines[1:], 1) if line.strip() == "---")
+    except StopIteration:
+        return False
+    head = lines[1:end]
+    key_lines = [(i, line.split(":", 1)[0].strip()) for i, line in enumerate(head)
+                 if line and not line[0].isspace() and ":" in line and not line.startswith("#")]
+    names = [name for _i, name in key_lines]
+    if not set(names) <= GUARD_KEYS or len(names) != len(set(names)):
+        return False
+    tools = [{t.strip() for t in line.split(":", 1)[1].split(",") if t.strip()} for line in head if line.startswith("tools:")]
+    if len(tools) != 1 or tools[0] != GUARD_TOOLS:
+        return False
+    starts = [i for i, name in key_lines if name == "hooks"]
+    if len(starts) != 1:
+        return False
+    after = [i for i, _name in key_lines if i > starts[0]]
+    block = head[starts[0]: after[0] if after else len(head)]
+    return [line.rstrip() for line in block if line.strip()] == GUARD_HOOKS_BLOCK
+
+
+def _plugin_copy(home: Path) -> bool:
+    base = home / ".claude" / "plugins"
+    if not base.is_dir():
+        return False
+    seen = 0
+    for dirpath, _dirs, files in os.walk(base):
+        seen += 1
+        if seen > 20000:
+            return False
+        if AGENT_FILE in files and Path(dirpath).name == "agents":
+            return True
+    return False
+
+
+def preflight(root: str | os.PathLike, home: str | os.PathLike | None = None, path: str | None = None) -> dict:
+    """Whether workers may run, which copy of the agent would serve them, and the cause when they may not. Writes nothing.
+
+    (a) the installed guard is an executable file; (b) jq, GNU realpath (one that accepts -m), find and timeout are on the PATH;
+    (c) the copy Claude Code would use is the user-level agent file when the checkout has no project copy, or a project copy
+    byte-identical to the user-level file or, in a checkout of this project, to the shipped source copy (a plugin-only copy, a
+    project copy that differs from both and no copy are stops); (d) that copy declares the guard (`declares_guard`).
+    Returns {"run": bool, "copy": "user" | "project" | "", "cause": None | str, "agent": str, "guard": str}.
+    """
+    home_p = Path(home) if home else home_dir()
+    base = Path(root)
+    user = home_p / ".claude" / "agents" / AGENT_FILE
+    guard = home_p / ".claude" / "hooks" / GUARD_FILE
+    project = base / ".claude" / "agents" / AGENT_FILE
+    # in-checkout fallback only: the shipped source of the agent, present in a checkout of this project and absent elsewhere
+    shipped = base / "src" / ("super" + "claude") / "agents" / AGENT_FILE
+
+    def skip(cause: str) -> dict:
+        return {"run": False, "copy": "", "cause": cause, "agent": "", "guard": str(guard)}
+
+    if not _is_executable_file(guard):
+        return skip(f"the guard script {guard} is not an executable file")
+    for tool in NEEDED_TOOLS:
+        if shutil.which(tool, path=path) is None:
+            return skip(f"{tool} is not on the PATH, so the guard would refuse every call")
+    try:
+        ok = subprocess.run([shutil.which("realpath", path=path), "-m", "--", "/"], capture_output=True, timeout=10, check=False).returncode == 0
+    except (OSError, subprocess.TimeoutExpired):
+        ok = False
+    if not ok:
+        return skip("realpath does not accept -m (GNU realpath is needed)")
+    try:
+        if project.is_file():
+            data = project.read_bytes()
+            if not any(other.is_file() and other.read_bytes() == data for other in (user, shipped)):
+                return skip("a project copy of the worker agent differs from the user-level file and from the shipped source and would be used")
+            chosen, copy = project, "project"
+        elif user.is_file():
+            chosen, copy = user, "user"
+        elif _plugin_copy(home_p):
+            return skip("only a plugin copy of the worker agent exists; a plugin copy ignores the guard hook")
+        else:
+            return skip("the worker agent is not installed as a user-level agent")
+        if not declares_guard(chosen.read_text(encoding="utf-8", errors="replace")):
+            return skip("the worker agent copy does not list exactly the tools Read, Grep, Glob and Edit and declare the guard hook, and nothing more")
+    except OSError as exc:
+        return skip(f"cannot read the worker agent copies: {exc.strerror or exc}")
+    return {"run": True, "copy": copy, "cause": None, "agent": str(chosen), "guard": str(guard)}
+
+
+# ---------------------------------------------------------------- the wave start
+def _compared_files(run: state.Run) -> dict[str, str]:
+    """{relative path: sha256} of every run-folder file the driver or an earlier stage wrote, minus the files recorded as the
+    driver's own writes during a wave (record.md, state.json, receipts, workers.tsv, the guard logs, backups, the lock)."""
+    out: dict[str, str] = {}
+    for f in sorted(run.path.rglob("*")):
+        if not f.is_file() or f.name.startswith(".tmp-"):
+            continue
+        rel = f.relative_to(run.path).as_posix()
+        if rel in DRIVER_OWN or rel.split("/", 1)[0] in DRIVER_OWN_DIRS:
+            continue
+        out[rel] = state.sha256_file(f)
+    return out
+
+
+def _snapshots(st: dict) -> dict:
+    return st.setdefault("wave_snapshots", {})
+
+
+def start_wave(run: state.Run, wave: int, root: str | os.PathLike, config_path: str | os.PathLike, home: str | os.PathLike | None = None) -> dict:
+    """Run the preflight and, once per wave, record the install-folder hashes and the snapshot of the driver-written files with a
+    backup copy of each. A refusal stops the wave with E-ITER-WORKER-STALLED (exit 4) and starts no worker."""
+    if wave not in WORKER_WAVES:
+        raise state.StateError("E-ITER-RUN-NOT-FOUND", f"wave {wave} is not a worker wave ({', '.join(map(str, WORKER_WAVES))})", 2)
+    pre = preflight(root, home)
+    if not pre["run"]:
+        raise stalled(pre["cause"])
+    st = state.load_state(run)
+    if str(wave) in _snapshots(st):
+        return pre
+    state.check_install(run, state.install_hashes(state.SKILL_BASE, pre["agent"], pre["guard"], config_path))
+    state.record_install(run, state.install_hashes(state.SKILL_BASE, pre["agent"], pre["guard"], config_path))
+    files = _compared_files(run)
+    backup = state.backup_before(run, "worker", sorted(files))
+    st = state.load_state(run)
+    _snapshots(st)[str(wave)] = {"files": files, "backup": backup.name, "agent": pre["agent"], "guard": pre["guard"], "config": str(config_path)}
+    state.save_state(run, st)
+    return pre
+
+
+def _workers(run: state.Run) -> list[dict]:
+    p = run.p("workers.tsv")
+    return tables.read(p) if p.is_file() else []
+
+
+def _save_workers(run: state.Run, rows: list[dict]) -> None:
+    tables.write(run.p("workers.tsv"), rows)
+
+
+def _rel(run: state.Run, path: str) -> str:
+    """A path inside the run folder, as run-relative text; anything that leaves the folder is refused."""
+    target = run.p(*Path(path).parts) if not os.path.isabs(path) else Path(path)
+    real = Path(os.path.realpath(target))
+    if real != run.path and run.path not in real.parents:
+        raise state.StateError("E-ITER-RUN-NOT-FOUND", f"{path} is outside the run folder", 2)
+    return real.relative_to(run.path).as_posix()
+
+
+def _remove_pointer(pointers: Path, pointer: Path) -> None:
+    for f in (pointer, pointer.with_suffix(".binding")):
+        if f.exists():
+            f.unlink()
+
+
+def register_worker(run: state.Run, wave: int, worker_id: str, prompt: str, stubs: list[str], inputs: list[str], session: str,
+                    started_at: str, home: str | os.PathLike | None = None) -> Path:
+    """Write the worker's pointer file and record it in workers.tsv. A replacement (a stub that already has a worker) removes the
+    previous pointer and binding of that stub, needs a new prompt file name, and is allowed once per stub."""
+    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", worker_id or ""):
+        raise state.StateError("E-ITER-RUN-NOT-FOUND", "the worker id may hold only letters, digits, dot, underscore and hyphen", 2)
+    if not stubs:
+        raise state.StateError("E-ITER-RUN-NOT-FOUND", "a worker needs at least one --stub", 2)
+    st = state.load_state(run)
+    snap = _snapshots(st).get(str(wave))
+    if snap is None:
+        raise stalled(f"wave {wave} has no start record: run the preflight first")
+    prompt_rel = _rel(run, prompt)
+    stub_rels = [_rel(run, s) for s in stubs]
+    input_rels = [_rel(run, i) for i in inputs]
+    for rel in stub_rels:
+        if state.sha256_file(run.p(rel)) == "absent":
+            raise state.StateError("E-ITER-RUN-NOT-FOUND", f"the stub {rel} does not exist: the driver writes every stub first", 2)
+        if rel not in snap["files"]:
+            raise state.StateError("E-ITER-RUN-NOT-FOUND", f"the stub {rel} was written after the wave started", 2)
+        first = run.p(rel).read_text(encoding="utf-8").split("\n", 1)[0]
+        if first != STUB_FIRST_LINE:
+            raise state.StateError("E-ITER-RUN-NOT-FOUND", f"the first line of {rel} is not '{STUB_FIRST_LINE}'", 2)
+    pointers = pointer_dir(home)
+    pointers.mkdir(parents=True, exist_ok=True)
+    rows = _workers(run)
+    ptr_path = pointers / f"{run.id}-{worker_id}.json"
+    previous = [r for r in rows if r["stub"] in stub_rels and r["state"] in ("started", "filled", "replaced", "abandoned")]
+    # every refusal comes before anything is changed
+    if ptr_path.exists() or any(r["worker_id"] == worker_id for r in rows):
+        raise state.StateError("E-ITER-RUN-NOT-FOUND", f"worker id {worker_id} already has a pointer file in this run", 2)
+    if any(r["state"] == "replaced" for r in previous):
+        raise stalled(f"a worker for {next(r['stub'] for r in previous if r['state'] == 'replaced')} was already replaced once: the wave stops")
+    used = snap.setdefault("prompts", {})
+    if any(prompt_rel in used.get(rel, []) for rel in stub_rels):
+        raise state.StateError("E-ITER-RUN-NOT-FOUND", "a replacement worker needs its prompt written under a new file name", 2)
+    # a replacement: the previous pointer and binding of the same stub are removed, the stub goes back to what the driver wrote
+    if previous:
+        old_ids = {r["worker_id"] for r in previous}
+        for old in old_ids:
+            _remove_pointer(pointers, pointers / f"{run.id}-{old}.json")
+        for r in rows:
+            if r["stub"] in stub_rels and r["worker_id"] in old_ids and r["state"] in ("started", "filled"):
+                r["state"] = "replaced"
+        backup = run.p("backup", snap["backup"])
+        for rel in stub_rels:
+            if (backup / rel).is_file():
+                shutil.copy2(backup / rel, run.p(rel))
+    for rel in stub_rels:
+        used.setdefault(rel, []).append(prompt_rel)
+    body = {"run_id": run.id, "worker_id": worker_id, "wave": wave, "run_dir": str(run.path), "prompt": prompt_rel,
+            "inputs": input_rels, "stubs": stub_rels, "skill_base": str(state.SKILL_BASE), "started_at": started_at}
+    ptr_path.write_text(json.dumps(body, indent=2, sort_keys=True) + "\n", encoding="utf-8")
+    # the prompt (and any input) the driver wrote after the wave snapshot is a driver write, not a foreign one
+    for rel in [prompt_rel, *input_rels]:
+        if rel not in snap["files"] and state.sha256_file(run.p(rel)) != "absent":
+            snap["files"][rel] = state.sha256_file(run.p(rel))
+    state.save_state(run, st)
+    for rel in stub_rels:
+        rows.append({"worker_id": worker_id, "wave": str(wave), "stub": rel, "session_id": session, "started_at": started_at, "state": "started"})
+    _save_workers(run, rows)
+    return ptr_path
+
+
+# ---------------------------------------------------------------- the filled-stub check
+def matches_stub(original: str, filled: str, flipped_ok: bool = False) -> bool:
+    """True when `filled` equals `original` outside the fill markers, each marker standing for any text. Every byte counts, the first
+    line too: only the checker verb flips `Status: incomplete`, never a worker, so a worker's stub still carries it. `flipped_ok`
+    (a job already recorded as filled) accepts `Status: complete` in place of it. A linear match: prefix, suffix, then each fixed
+    piece in order."""
+    if flipped_ok and original.startswith(STUB_FIRST_LINE + "\n") and filled.startswith("Status: complete\n"):
+        filled = STUB_FIRST_LINE + filled[len("Status: complete"):]
+    pieces = FILL.split(original)
+    text = filled
+    if len(pieces) == 1:
+        return text == pieces[0]
+    if not text.startswith(pieces[0]) or not text.endswith(pieces[-1]) or len(text) < len(pieces[0]) + len(pieces[-1]):
+        return False
+    pos, limit = len(pieces[0]), len(text) - len(pieces[-1])
+    for piece in pieces[1:-1]:
+        at = text.find(piece, pos, limit)
+        if at < 0:
+            return False
+        pos = at + len(piece)
+    return True
+
+
+def end_check(run: state.Run, wave: int, config_path: str | os.PathLike | None = None, remove_pointers: bool = True,
+              home: str | os.PathLike | None = None) -> dict:
+    """The wave-end check of every worker of `wave`.
+
+    Returns {"ok": bool, "filled": [stubs], "failed": [{"worker_id", "stub", "why"}], "restored": [paths], "foreign_new": [paths]}.
+    Raises E-ITER-OVERWRITE-REFUSED (exit 4) when a driver-written file outside the stubs changed (it is restored from the backup),
+    a new file appeared, or an install-folder hash differs; the wave then stops. A worker whose calls left no line in its guard log
+    fails. Pointer files and bindings of the wave are removed once the check ran."""
+    st = state.load_state(run)
+    snap = _snapshots(st).get(str(wave))
+    if snap is None:
+        raise stalled(f"wave {wave} has no start record")
+    rows = [r for r in _workers(run) if r["wave"] == str(wave) and r["state"] in ("started", "filled")]
+    own_stubs = {r["stub"] for r in rows}
+    backup = run.p("backup", snap["backup"])
+    result: dict = {"ok": True, "filled": [], "failed": [], "restored": [], "foreign_new": []}
+    # install-folder hashes: a difference stops the run
+    if config_path is None:
+        config_path = snap["config"]
+    try:
+        state.check_install(run, state.install_hashes(state.SKILL_BASE, snap["agent"], snap["guard"], config_path))
+    except state.StateError:
+        if remove_pointers:  # the run is stopped: nothing can clean up later, and a pointer is the guard's live authority
+            state.remove_wave_pointers(pointer_dir(home), run.id, wave)
+        raise
+    # foreign changes: restore, then stop
+    changed = [rel for rel, sha in snap["files"].items() if rel not in own_stubs and state.sha256_file(run.p(rel)) != sha]
+    now_files = _compared_files(run)
+    new = sorted(rel for rel in now_files if rel not in snap["files"])
+    for rel in changed:
+        if (backup / rel).is_file():
+            shutil.copy2(backup / rel, run.p(rel))
+            result["restored"].append(rel)
+    if changed or new:
+        result["foreign_new"] = new
+        state.append_record(run, f"STOP E-ITER-OVERWRITE-REFUSED: wave {wave}: changed outside its stubs: {', '.join(changed) or '-'}; new: {', '.join(new) or '-'}; "
+                                 f"restored: {', '.join(result['restored']) or '-'}")
+        if remove_pointers:
+            state.remove_wave_pointers(pointer_dir(home), run.id, wave)
+        raise state.StateError("E-ITER-OVERWRITE-REFUSED", f"wave {wave}: a file changed outside the workers' stubs: " + ", ".join(changed + new), 4)
+    # every worker: guard log lines, then the stubs
+    by_worker: dict[str, list[dict]] = {}
+    for r in rows:
+        by_worker.setdefault(r["worker_id"], []).append(r)
+    for wid, wrows in by_worker.items():
+        log = run.p("guard", f"{wid}.log")
+        if not log.is_file() or not log.read_text(encoding="utf-8", errors="replace").strip():
+            for r in wrows:
+                result["failed"].append({"worker_id": wid, "stub": r["stub"], "why": "no line in the guard log: the guard hook did not run for this worker"})
+            continue
+        for r in wrows:
+            original = (backup / r["stub"]).read_text(encoding="utf-8")
+            filled = run.p(r["stub"]).read_text(encoding="utf-8")
+            if FILL.search(filled):
+                result["failed"].append({"worker_id": wid, "stub": r["stub"], "why": "a fill marker is left: the job did not fill its stub"})
+            elif not matches_stub(original, filled, flipped_ok=r["state"] == "filled"):
+                result["failed"].append({"worker_id": wid, "stub": r["stub"], "why": "text outside the fill markers changed"})
+            else:
+                result["filled"].append(r["stub"])
+    done = set(result["filled"])
+    allrows = _workers(run)
+    for r in allrows:
+        if r["wave"] == str(wave) and r["stub"] in done and r["state"] == "started":
+            r["state"] = "filled"
+    _save_workers(run, allrows)
+    result["ok"] = not result["failed"]
+    if remove_pointers:
+        state.remove_wave_pointers(pointer_dir(home), run.id, wave)
+    return result
+
+
+def failed_jobs_stall(run: state.Run, failed: list[dict]) -> None:
+    """A failed job is replaced once; a stub whose replacement also failed stops the wave with E-ITER-WORKER-STALLED."""
+    rows = _workers(run)
+    for f in failed:
+        if any(r["stub"] == f["stub"] and r["state"] == "replaced" for r in rows):
+            raise stalled(f"the replacement worker for {f['stub']} also failed: {f['why']}")
+
+
+def abandon_started(run: state.Run, home: str | os.PathLike | None = None) -> list[str]:
+    """`worker --take-over`: every worker still `started` is abandoned, its pointer and binding removed and its stub put back to what
+    the driver wrote, so the new session restarts those jobs."""
+    st = state.load_state(run)
+    rows = _workers(run)
+    pointers = pointer_dir(home)
+    restored = []
+    for r in rows:
+        if r["state"] != "started":
+            continue
+        snap = _snapshots(st).get(r["wave"])
+        _remove_pointer(pointers, pointers / f"{run.id}-{r['worker_id']}.json")
+        if snap and (run.p("backup", snap["backup"]) / r["stub"]).is_file():
+            shutil.copy2(run.p("backup", snap["backup"]) / r["stub"], run.p(r["stub"]))
+            restored.append(r["stub"])
+        r["state"] = "abandoned"
+    _save_workers(run, rows)
+    return restored
diff --git a/tests/skills/iteration_plan/test_worker_preflight.py b/tests/skills/iteration_plan/test_worker_preflight.py
new file mode 100644
index 000000000..017d3740e
--- /dev/null
+++ b/tests/skills/iteration_plan/test_worker_preflight.py
@@ -0,0 +1,371 @@
+"""The worker verb and its guard preflight (design section 8): the preflight stops, the pointer files, the wave-start snapshot,
+the wave-end filled-stub check, replacement once, install-folder hashes and take-over. HOME points at a temporary home."""
+import json
+import os
+import re
+import shutil
+from datetime import datetime, timezone
+from pathlib import Path
+
+import iterplan  # noqa: E402
+import pytest
+from lib import state, tables, workers  # noqa: E402
+
+REPO = Path(__file__).resolve().parents[3]
+SKILL = REPO / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+AGENT_SRC = REPO / "src" / "superclaude" / "agents" / "iterplan-worker.md"
+GUARD_SRC = REPO / "src" / "superclaude" / "hooks" / "scripts" / "iterplan-worker-guard.sh"
+NOW = datetime(2026, 12, 12, 6, 0, tzinfo=timezone.utc)
+STUB = "Status: incomplete\n# Cards, batch 1\n\n## WEB-12\nfit: {{RF_PLACEHOLDER:fit}}\nwhy: <!-- fill -->\n\nend of batch\n"
+FILLED = "Status: incomplete\n# Cards, batch 1\n\n## WEB-12\nfit: small\nwhy: one line\nin two\n\nend of batch\n"
+
+
+class Setup:
+    def __init__(self, base: Path):
+        self.base = base
+        self.home = base / "home"
+        self.root = base / "checkout"
+        self.root.mkdir()
+        (self.home / ".claude" / "hooks").mkdir(parents=True)
+        (self.home / ".claude" / "agents").mkdir(parents=True)
+        shutil.copy(GUARD_SRC, self.home / ".claude" / "hooks" / "iterplan-worker-guard.sh")
+        (self.home / ".claude" / "hooks" / "iterplan-worker-guard.sh").chmod(0o755)
+        shutil.copy(AGENT_SRC, self.user_agent)
+        self.team = base / "team.json"
+        self.team.write_text('{"organization": "sample-org"}\n')
+        self.run = state.create_run(base / "runs", "Iteration 4", NOW, "s1")
+        self.run.p("config.lock.json").write_text(self.team.read_text())
+        self.run.p("facts.json").write_text(json.dumps({"config": {"path": str(self.team), "pointer": None}}))
+        for rel, text in (("cards/batch-01.md", STUB), ("cards/batch-02.md", STUB), ("inputs/WEB-12.md", "# issue\n"),
+                          ("prompts/p1.md", "prompt one\n"), ("prompts/p2.md", "prompt two\n"), ("prompts/p1b.md", "prompt one again\n")):
+            self.write(rel, text)
+
+    @property
+    def user_agent(self):
+        return self.home / ".claude" / "agents" / "iterplan-worker.md"
+
+    def write(self, rel, text):
+        p = self.run.p(rel)
+        p.parent.mkdir(parents=True, exist_ok=True)
+        p.write_text(text)
+
+    def drive(self, capsys, *argv, session="s1"):
+        code = iterplan.main([*argv, "--run", str(self.run.path), "--session", session])
+        out = capsys.readouterr().out
+        lines = [ln for ln in out.splitlines() if ln.startswith("ITERPLAN ")]
+        assert len(lines) == 1, out
+        return code, lines[0]
+
+    def start(self, capsys, wid="w1", wave="2", prompt="prompts/p1.md", stubs=("cards/batch-01.md",), inputs=("inputs/WEB-12.md",)):
+        argv = ["worker", "--id", wid, "--wave", wave, "--prompt", prompt, "--root", str(self.root)]
+        for s in stubs:
+            argv += ["--stub", s]
+        for i in inputs:
+            argv += ["--input", i]
+        return self.drive(capsys, *argv)
+
+    def pointer_dir(self):
+        return self.home / ".local" / "state" / "superclaude" / "iteration-plan" / "pointers"
+
+    def guard_log(self, wid="w1"):
+        self.write(f"guard/{wid}.log", "2026-12-12T06:00:00Z Read allow x ok agent=A1\n")
+
+
+@pytest.fixture
+def box(tmp_path, monkeypatch):
+    b = Setup(tmp_path)
+    monkeypatch.setenv("HOME", str(b.home))
+    monkeypatch.setattr(state, "utc_now", lambda: NOW)
+    return b
+
+
+def pre(box):
+    return workers.preflight(box.root, box.home)
+
+
+def stops(box, cause_part):
+    res = pre(box)
+    assert res["run"] is False and cause_part in res["cause"], res
+    return res
+
+
+# ---------------------------------------------------------------- the preflight: each stop beside a passing case
+def test_a_user_level_copy_with_no_project_copy_passes(box):
+    res = pre(box)
+    assert res["run"] is True and res["copy"] == "user" and res["cause"] is None and res["agent"] == str(box.user_agent)
+
+
+def test_a_byte_identical_project_copy_passes_and_a_differing_one_stops(box):
+    project = box.root / ".claude" / "agents" / "iterplan-worker.md"
+    project.parent.mkdir(parents=True)
+    shutil.copy(box.user_agent, project)
+    assert pre(box)["copy"] == "project"
+    project.write_text(project.read_text() + "\nan extra line\n")
+    stops(box, "differs from the user-level file")
+
+
+def test_a_project_copy_equal_to_the_shipped_source_passes_in_a_checkout_of_this_project(box):
+    shipped = box.root / "src" / ("super" + "claude") / "agents"
+    shipped.mkdir(parents=True)
+    shutil.copy(AGENT_SRC, shipped / "iterplan-worker.md")
+    box.user_agent.write_text(box.user_agent.read_text() + "\nuser edit\n")          # the user-level file differs
+    project = box.root / ".claude" / "agents" / "iterplan-worker.md"
+    project.parent.mkdir(parents=True)
+    shutil.copy(AGENT_SRC, project)
+    assert pre(box)["copy"] == "project"
+
+
+def test_the_guard_script_absent_or_not_executable_stops(box):
+    guard = box.home / ".claude" / "hooks" / "iterplan-worker-guard.sh"
+    assert pre(box)["run"]
+    guard.chmod(0o644)
+    stops(box, "not an executable file")
+    guard.unlink()
+    stops(box, "not an executable file")
+
+
+def test_a_missing_tool_stops_and_names_it(box, tmp_path, monkeypatch):
+    bindir = tmp_path / "bin"
+    bindir.mkdir()
+    for tool in ("realpath", "find", "timeout"):
+        (bindir / tool).symlink_to(shutil.which(tool))
+    monkeypatch.setenv("PATH", str(bindir))
+    stops(box, "jq is not on the PATH")
+    (bindir / "jq").symlink_to(shutil.which("jq", path=os.environ.get("ORIG_PATH")) or "/usr/bin/jq")
+    assert pre(box)["run"] is True
+    (bindir / "timeout").unlink()
+    stops(box, "timeout is not on the PATH")
+
+
+def test_a_plugin_only_copy_or_no_copy_stops(box):
+    box.user_agent.unlink()
+    stops(box, "not installed")
+    plugin = box.home / ".claude" / "plugins" / "some-plugin" / "agents"
+    plugin.mkdir(parents=True)
+    shutil.copy(AGENT_SRC, plugin / "iterplan-worker.md")
+    stops(box, "only a plugin copy")
+
+
+@pytest.mark.parametrize("edit,label", [
+    (lambda t: t.replace("tools: Read, Grep, Glob, Edit", "tools: Read, Grep, Glob, Edit, Bash"), "Bash added"),
+    (lambda t: t.replace("tools: Read, Grep, Glob, Edit", "tools: Read, Grep, Glob, Edit, Write"), "Write added"),
+    (lambda t: t.replace("tools: Read, Grep, Glob, Edit", "tools: Read, Grep, Glob"), "Edit removed"),
+    (lambda t: re.sub(r"hooks:\n.*?\n---", "---", t, count=1, flags=re.S), "hook block removed"),
+    (lambda t: t.replace("model: sonnet\n", "model: sonnet\npermissionMode: bypassPermissions\n"), "permissionMode added"),
+    (lambda t: t.replace("model: sonnet\n", "model: sonnet\nmcpServers: x\n"), "mcpServers added"),
+    (lambda t: t.replace("          onFailure: block\n", ""), "onFailure removed"),
+    (lambda t: t.replace("model: sonnet\n", "model: sonnet\nmodel: opus\n"), "a key twice"),
+])
+def test_a_copy_that_does_not_declare_the_guard_stops(box, edit, label):
+    assert pre(box)["run"] is True
+    box.user_agent.write_text(edit(box.user_agent.read_text()))
+    res = pre(box)
+    assert res["run"] is False and "exactly the tools" in res["cause"], (label, res)
+
+
+def test_the_shipped_agent_declares_the_guard_and_the_hook_block_matches_the_file():
+    text = AGENT_SRC.read_text()
+    assert workers.declares_guard(text)
+    head = text.split("---\n")[1].splitlines()
+    start = head.index("hooks:")
+    assert [ln.rstrip() for ln in head[start:] if ln.strip()] == workers.GUARD_HOOKS_BLOCK
+
+
+# ---------------------------------------------------------------- the worker verb
+def test_a_refused_preflight_starts_no_worker_and_names_its_cause(box, capsys):
+    (box.home / ".claude" / "hooks" / "iterplan-worker-guard.sh").unlink()
+    code, line = box.start(capsys)
+    assert code == 4 and "E-ITER-WORKER-STALLED" in line and "guard script" in line
+    assert not box.pointer_dir().exists() or not list(box.pointer_dir().iterdir())
+    assert not box.run.p("workers.tsv").exists()
+
+
+def test_a_worker_gets_a_pointer_file_a_row_and_a_wave_snapshot(box, capsys):
+    code, line = box.start(capsys)
+    assert code == 0 and "agent_copy=user" in line
+    ptr = json.loads((box.pointer_dir() / f"{box.run.id}-w1.json").read_text())
+    assert ptr == {"run_id": box.run.id, "worker_id": "w1", "wave": 2, "run_dir": str(box.run.path), "prompt": "prompts/p1.md",
+                   "inputs": ["inputs/WEB-12.md"], "stubs": ["cards/batch-01.md"], "skill_base": str(state.SKILL_BASE), "started_at": "2026-12-12T06:00:00Z"}
+    (row,) = tables.read(box.run.p("workers.tsv"))
+    assert row["stub"] == "cards/batch-01.md" and row["state"] == "started" and row["session_id"] == "s1"
+    snap = state.load_state(box.run)["wave_snapshots"]["2"]
+    assert "cards/batch-01.md" in snap["files"] and "workers.tsv" not in snap["files"] and "record.md" not in snap["files"]
+    assert state.load_state(box.run)["install"]["baseline"]["agent"]
+    assert state.worker_started(box.run, "cards/batch-01.md")
+
+
+def test_only_worker_waves_stubs_that_exist_and_unique_worker_ids_are_accepted(box, capsys):
+    assert box.start(capsys, wave="5")[0] == 2
+    assert box.start(capsys, stubs=("cards/missing.md",))[0] == 2
+    assert box.start(capsys, wid="bad id")[0] == 2
+    assert box.start(capsys, wid="../x")[0] == 2
+    assert box.start(capsys, stubs=("../outside.md",))[0] == 2
+    assert box.start(capsys)[0] == 0
+    assert box.start(capsys, wid="w2", prompt="prompts/p2.md", stubs=("cards/batch-02.md",), inputs=())[0] == 0   # another worker, another stub
+
+
+def test_a_second_worker_with_the_same_id_is_refused(box, capsys):
+    assert box.start(capsys)[0] == 0
+    code, line = box.start(capsys, prompt="prompts/p2.md", stubs=("cards/batch-02.md",))
+    assert code == 2 and "already has a pointer" in line
+
+
+def test_a_filled_stub_passes_and_pointers_and_bindings_are_removed_at_the_wave_end(box, capsys):
+    assert box.start(capsys)[0] == 0
+    assert box.start(capsys, wid="w2", prompt="prompts/p2.md", stubs=("cards/batch-02.md",), inputs=())[0] == 0
+    (box.pointer_dir() / f"{box.run.id}-w1.binding").write_text("A1\n")            # the guard's binding
+    box.write("cards/batch-01.md", FILLED)
+    box.write("cards/batch-02.md", FILLED)
+    box.guard_log("w1")
+    box.guard_log("w2")
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert code == 0 and "filled=2" in line
+    assert not list(box.pointer_dir().glob(f"{box.run.id}-*"))
+    assert {r["state"] for r in tables.read(box.run.p("workers.tsv"))} == {"filled"}
+
+
+def test_text_outside_the_fill_markers_changed_fails_the_check(box, capsys):
+    box.start(capsys)
+    box.write("cards/batch-01.md", FILLED.replace("# Cards, batch 1", "# Cards, batch ONE"))
+    box.guard_log()
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert code == 1 and "text outside the fill markers changed" in line
+
+
+def test_a_stub_still_holding_a_marker_is_replaced_once_then_the_wave_stalls(box, capsys):
+    box.start(capsys)
+    (box.pointer_dir() / f"{box.run.id}-w1.binding").write_text("A1\n")
+    box.write("cards/batch-01.md", STUB.replace("{{RF_PLACEHOLDER:fit}}", "small"))
+    box.guard_log("w1")
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert code == 1 and "a fill marker is left" in line
+    # the replacement needs a new prompt name; the old pointer and binding go, the stub goes back to what the driver wrote
+    assert box.start(capsys, wid="w1b", prompt="prompts/p1.md")[0] == 2
+    assert box.start(capsys, wid="w1b", prompt="prompts/p1b.md")[0] == 0
+    assert not (box.pointer_dir() / f"{box.run.id}-w1.json").exists() and not (box.pointer_dir() / f"{box.run.id}-w1.binding").exists()
+    assert box.run.p("cards/batch-01.md").read_text() == STUB
+    states = {(r["worker_id"], r["state"]) for r in tables.read(box.run.p("workers.tsv"))}
+    assert states == {("w1", "replaced"), ("w1b", "started")}
+    box.guard_log("w1b")
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")                   # the replacement also failed
+    assert code == 4 and "E-ITER-WORKER-STALLED" in line and "also failed" in line
+    # a second replacement of the same stub is refused
+    box.write("prompts/p1c.md", "prompt three\n")
+    code, line = box.start(capsys, wid="w1c", prompt="prompts/p1c.md")
+    assert code == 4 and "E-ITER-WORKER-STALLED" in line
+
+
+def test_a_worker_whose_calls_left_no_guard_log_line_fails(box, capsys):
+    box.start(capsys)
+    box.write("cards/batch-01.md", FILLED)
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert code == 1 and "guard hook did not run" in line
+    box.write("guard/w1.log", "")
+    assert box.drive(capsys, "worker", "--end-check", "--wave", "2")[0] == 1
+    box.guard_log("w1")
+    assert box.drive(capsys, "worker", "--end-check", "--wave", "2")[0] == 0
+
+
+def test_a_foreign_change_or_a_new_file_stops_the_wave_and_the_file_is_restored(box, capsys):
+    box.start(capsys)
+    box.write("cards/batch-01.md", FILLED)
+    box.guard_log()
+    original = box.run.p("config.lock.json").read_text()
+    box.run.p("config.lock.json").write_text('{"organization": "other-org"}\n')
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in line and "config.lock.json" in line
+    assert box.run.p("config.lock.json").read_text() == original
+    assert "STOP E-ITER-OVERWRITE-REFUSED" in state.record_text(box.run)
+    assert not list(box.pointer_dir().glob(f"{box.run.id}-*"))
+    # a new file is foreign too (nothing is deleted)
+    box.write("notes.md", "a new file\n")
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert code == 4 and "notes.md" in line and box.run.p("notes.md").exists()
+
+
+def test_a_changed_install_folder_stops_the_run(box, capsys, tmp_path, monkeypatch):
+    fake = tmp_path / "installed-skill"
+    for sub in ("scripts", "data", "templates"):
+        (fake / sub).mkdir(parents=True)
+        (fake / sub / "x.txt").write_text("x\n")
+    monkeypatch.setattr(state, "SKILL_BASE", fake)
+    assert box.start(capsys)[0] == 0
+    (box.pointer_dir() / f"{box.run.id}-w1.binding").write_text("A1\n")
+    box.write("cards/batch-01.md", FILLED)
+    box.guard_log()
+    (fake / "scripts" / "x.txt").write_text("tampered\n")
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in line and "scripts" in line
+    assert state.load_state(box.run)["stopped"]["code"] == "E-ITER-OVERWRITE-REFUSED"
+    assert not list(box.pointer_dir().glob(f"{box.run.id}-*"))                        # no pointer or binding outlives the stop
+    code, line = box.drive(capsys, "ruling", "list")
+    assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in line                          # every later verb refuses
+
+
+def test_take_over_restubs_unfinished_jobs_abandons_them_and_moves_the_lock(box, capsys):
+    box.start(capsys)
+    box.write("cards/batch-01.md", FILLED)                                        # a half done job of the lost session
+    code, line = box.drive(capsys, "ruling", "list", session="s2")
+    assert code == 4
+    code, line = box.drive(capsys, "worker", "--take-over", session="s2")
+    assert code == 0 and "abandoned=1" in line
+    assert state.lock_holder(box.run)["session"] == "s2"
+    assert box.run.p("cards/batch-01.md").read_text() == STUB
+    assert [r["state"] for r in tables.read(box.run.p("workers.tsv"))] == ["abandoned"]
+    assert not list(box.pointer_dir().glob(f"{box.run.id}-*"))
+    assert box.drive(capsys, "ruling", "list", session="s2")[0] == 0
+    assert box.drive(capsys, "ruling", "list", session="s1")[0] == 4                 # the first session no longer holds it
+
+
+def test_take_over_of_a_run_with_no_lock_is_refused(box, capsys):
+    state.release_lock(box.run)
+    code, line = box.drive(capsys, "worker", "--take-over", session="s2")
+    assert code == 4 and "E-ITER-RUN-LOCKED" in line
+
+
+# ---------------------------------------------------------------- the stub matcher
+@pytest.mark.parametrize("filled,expected", [
+    (FILLED, True),
+    (STUB.replace("{{RF_PLACEHOLDER:fit}}", "x").replace("<!-- fill -->", "y"), True),
+    (STUB.replace("{{RF_PLACEHOLDER:fit}}", "").replace("<!-- fill -->", ""), True),
+    (FILLED.replace("Status: incomplete", "Status: complete"), False),                       # only the checker flips the first line
+    (FILLED.replace("Status: incomplete", "Status: done"), False),
+    (FILLED.replace("Status: incomplete\n", ""), False),
+    (FILLED.replace("end of batch", "end of batches"), False),
+    (FILLED.replace("# Cards", "## Cards"), False),
+    (FILLED.replace("fit: ", "fit:"), False),
+    (FILLED.replace("\nwhy: ", "\nbecause: "), False),
+    ("", False),
+])
+def test_matches_stub(filled, expected):
+    assert workers.matches_stub(STUB, filled) is expected
+
+
+def test_a_job_already_filled_may_carry_the_checkers_flipped_first_line():
+    flipped = FILLED.replace("Status: incomplete", "Status: complete")
+    assert workers.matches_stub(STUB, flipped, flipped_ok=True)
+    assert not workers.matches_stub(STUB, FILLED.replace("Status: incomplete", "Status: finished"), flipped_ok=True)
+    assert not workers.matches_stub(STUB.replace("Status: incomplete", "Status: other"), flipped, flipped_ok=True)
+
+
+def test_a_worker_that_flips_its_own_first_line_fails_the_check(box, capsys):
+    box.start(capsys)
+    box.write("cards/batch-01.md", FILLED.replace("Status: incomplete", "Status: complete"))
+    box.guard_log()
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert code == 1 and "text outside the fill markers changed" in line
+    assert {r["state"] for r in tables.read(box.run.p("workers.tsv"))} == {"started"}
+
+
+def test_matches_stub_is_linear_on_many_markers():
+    stub = "Status: incomplete\n" + "".join(f"## {i}\nfit: {{{{RF_PLACEHOLDER:f{i}}}}}\n" for i in range(400)) + "end\n"
+    filled = stub
+    for i in range(400):
+        filled = filled.replace("{{RF_PLACEHOLDER:f%d}}" % i, "value " * 5, 1)
+    assert workers.matches_stub(stub, filled)
+    assert not workers.matches_stub(stub, filled.replace("## 399", "## 398"))
+
+
+def test_the_worker_verb_is_registered_and_its_pointer_names_the_skill_it_runs_from():
+    assert "worker" in iterplan.VERBS and iterplan.VERBS["worker"].lock_skip == "take_over"
+    assert state.SKILL_BASE == SKILL


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
index a7105d64c..1fa7fc11e 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
@@ -290,15 +290,15 @@ def register_worker(run: state.Run, wave: int, worker_id: str, prompt: str, stub
 
 
 # ---------------------------------------------------------------- the filled-stub check
-def matches_stub(original: str, filled: str) -> bool:
-    """True when `filled` equals `original` outside the fill markers, each marker standing for any text. The first line may be
-    `Status: incomplete` or `Status: complete` in either. A linear match: prefix, suffix, then each fixed piece in order."""
-    def norm(text: str) -> str:
-        head, sep, rest = text.partition("\n")
-        return ("Status: *" if head in ("Status: incomplete", "Status: complete") else head) + sep + rest
-
-    pieces = FILL.split(norm(original))
-    text = norm(filled)
+def matches_stub(original: str, filled: str, flipped_ok: bool = False) -> bool:
+    """True when `filled` equals `original` outside the fill markers, each marker standing for any text. Every byte counts, the first
+    line too: only the checker verb flips `Status: incomplete`, never a worker, so a worker's stub still carries it. `flipped_ok`
+    (a job already recorded as filled) accepts `Status: complete` in place of it. A linear match: prefix, suffix, then each fixed
+    piece in order."""
+    if flipped_ok and original.startswith(STUB_FIRST_LINE + "\n") and filled.startswith("Status: complete\n"):
+        filled = STUB_FIRST_LINE + filled[len("Status: complete"):]
+    pieces = FILL.split(original)
+    text = filled
     if len(pieces) == 1:
         return text == pieces[0]
     if not text.startswith(pieces[0]) or not text.endswith(pieces[-1]) or len(text) < len(pieces[0]) + len(pieces[-1]):
@@ -331,7 +331,12 @@ def end_check(run: state.Run, wave: int, config_path: str | os.PathLike | None =
     # install-folder hashes: a difference stops the run
     if config_path is None:
         config_path = snap["config"]
-    state.check_install(run, state.install_hashes(state.SKILL_BASE, snap["agent"], snap["guard"], config_path))
+    try:
+        state.check_install(run, state.install_hashes(state.SKILL_BASE, snap["agent"], snap["guard"], config_path))
+    except state.StateError:
+        if remove_pointers:  # the run is stopped: nothing can clean up later, and a pointer is the guard's live authority
+            state.remove_wave_pointers(pointer_dir(home), run.id, wave)
+        raise
     # foreign changes: restore, then stop
     changed = [rel for rel, sha in snap["files"].items() if rel not in own_stubs and state.sha256_file(run.p(rel)) != sha]
     now_files = _compared_files(run)
@@ -362,7 +367,7 @@ def end_check(run: state.Run, wave: int, config_path: str | os.PathLike | None =
             filled = run.p(r["stub"]).read_text(encoding="utf-8")
             if FILL.search(filled):
                 result["failed"].append({"worker_id": wid, "stub": r["stub"], "why": "a fill marker is left: the job did not fill its stub"})
-            elif not matches_stub(original, filled):
+            elif not matches_stub(original, filled, flipped_ok=r["state"] == "filled"):
                 result["failed"].append({"worker_id": wid, "stub": r["stub"], "why": "text outside the fill markers changed"})
             else:
                 result["filled"].append(r["stub"])
diff --git a/tests/skills/iteration_plan/test_worker_preflight.py b/tests/skills/iteration_plan/test_worker_preflight.py
index a945ca0af..017d3740e 100644
--- a/tests/skills/iteration_plan/test_worker_preflight.py
+++ b/tests/skills/iteration_plan/test_worker_preflight.py
@@ -290,12 +290,14 @@ def test_a_changed_install_folder_stops_the_run(box, capsys, tmp_path, monkeypat
         (fake / sub / "x.txt").write_text("x\n")
     monkeypatch.setattr(state, "SKILL_BASE", fake)
     assert box.start(capsys)[0] == 0
+    (box.pointer_dir() / f"{box.run.id}-w1.binding").write_text("A1\n")
     box.write("cards/batch-01.md", FILLED)
     box.guard_log()
     (fake / "scripts" / "x.txt").write_text("tampered\n")
     code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
     assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in line and "scripts" in line
     assert state.load_state(box.run)["stopped"]["code"] == "E-ITER-OVERWRITE-REFUSED"
+    assert not list(box.pointer_dir().glob(f"{box.run.id}-*"))                        # no pointer or binding outlives the stop
     code, line = box.drive(capsys, "ruling", "list")
     assert code == 4 and "E-ITER-OVERWRITE-REFUSED" in line                          # every later verb refuses
 
@@ -326,7 +328,9 @@ def test_take_over_of_a_run_with_no_lock_is_refused(box, capsys):
     (FILLED, True),
     (STUB.replace("{{RF_PLACEHOLDER:fit}}", "x").replace("<!-- fill -->", "y"), True),
     (STUB.replace("{{RF_PLACEHOLDER:fit}}", "").replace("<!-- fill -->", ""), True),
-    (FILLED.replace("Status: incomplete", "Status: complete"), True),
+    (FILLED.replace("Status: incomplete", "Status: complete"), False),                       # only the checker flips the first line
+    (FILLED.replace("Status: incomplete", "Status: done"), False),
+    (FILLED.replace("Status: incomplete\n", ""), False),
     (FILLED.replace("end of batch", "end of batches"), False),
     (FILLED.replace("# Cards", "## Cards"), False),
     (FILLED.replace("fit: ", "fit:"), False),
@@ -337,6 +341,22 @@ def test_matches_stub(filled, expected):
     assert workers.matches_stub(STUB, filled) is expected
 
 
+def test_a_job_already_filled_may_carry_the_checkers_flipped_first_line():
+    flipped = FILLED.replace("Status: incomplete", "Status: complete")
+    assert workers.matches_stub(STUB, flipped, flipped_ok=True)
+    assert not workers.matches_stub(STUB, FILLED.replace("Status: incomplete", "Status: finished"), flipped_ok=True)
+    assert not workers.matches_stub(STUB.replace("Status: incomplete", "Status: other"), flipped, flipped_ok=True)
+
+
+def test_a_worker_that_flips_its_own_first_line_fails_the_check(box, capsys):
+    box.start(capsys)
+    box.write("cards/batch-01.md", FILLED.replace("Status: incomplete", "Status: complete"))
+    box.guard_log()
+    code, line = box.drive(capsys, "worker", "--end-check", "--wave", "2")
+    assert code == 1 and "text outside the fill markers changed" in line
+    assert {r["state"] for r in tables.read(box.run.p("workers.tsv"))} == {"started"}
+
+
 def test_matches_stub_is_linear_on_many_markers():
     stub = "Status: incomplete\n" + "".join(f"## {i}\nfit: {{{{RF_PLACEHOLDER:f{i}}}}}\n" for i in range(400)) + "end\n"
     filled = stub
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T12.AC2 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:293 anchor="every byte outside the fill markers `{{RF_PLACEHOLDER:name}}` and `<!-- fill -->` unchanged" chk=y,n,n,n family=stub-first-line-wildcard first=start origin=new: matches_stub treats Status: incomplete and Status: complete as one wildcard, so a worker that flips its own first line passes
F1.2 sev=blocking trigger=B1 ac=T12.AC3 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:334 anchor="Pointer and binding files are removed at the wave's end" chk=y,n,n,n family=pointer-cleanup-on-stop first=start origin=new: end_check raises on a changed install folder before it removes the wave's pointers and bindings
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:293:def matches_stub(original: str, filled: str, flipped_ok: bool = False) -> bool:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:295:    line too: only the checker verb flips `Status: incomplete`, never a worker, so a worker's stub still carries it. `flipped_ok`
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:296:    (a job already recorded as filled) accepts `Status: complete` in place of it. A linear match: prefix, suffix, then each fixed
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:298:    if flipped_ok and original.startswith(STUB_FIRST_LINE + "\n") and filled.startswith("Status: complete\n"):
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:299:        filled = STUB_FIRST_LINE + filled[len("Status: complete"):]
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:370:            elif not matches_stub(original, filled, flipped_ok=r["state"] == "filled"):
tests/skills/iteration_plan/test_worker_preflight.py:331:    (FILLED.replace("Status: incomplete", "Status: complete"), False),                       # only the checker flips the first line
tests/skills/iteration_plan/test_worker_preflight.py:345:    flipped = FILLED.replace("Status: incomplete", "Status: complete")
tests/skills/iteration_plan/test_worker_preflight.py:346:    assert workers.matches_stub(STUB, flipped, flipped_ok=True)
tests/skills/iteration_plan/test_worker_preflight.py:347:    assert not workers.matches_stub(STUB, FILLED.replace("Status: incomplete", "Status: finished"), flipped_ok=True)
tests/skills/iteration_plan/test_worker_preflight.py:348:    assert not workers.matches_stub(STUB.replace("Status: incomplete", "Status: other"), flipped, flipped_ok=True)
tests/skills/iteration_plan/test_worker_preflight.py:353:    box.write("cards/batch-01.md", FILLED.replace("Status: incomplete", "Status: complete"))
194:    state.check_install(run, state.install_hashes(state.SKILL_BASE, pre["agent"], pre["guard"], config_path))
335:        state.check_install(run, state.install_hashes(state.SKILL_BASE, snap["agent"], snap["guard"], config_path))
338:            state.remove_wave_pointers(pointer_dir(home), run.id, wave)
353:            state.remove_wave_pointers(pointer_dir(home), run.id, wave)
382:        state.remove_wave_pointers(pointer_dir(home), run.id, wave)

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
