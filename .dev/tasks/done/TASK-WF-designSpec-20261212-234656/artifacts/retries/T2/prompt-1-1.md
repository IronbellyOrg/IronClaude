0012f6ce86b8865047b03ddfd66290bd1906b622
Review one task for spec compliance.

Task brief: ## Task 2: Add the proof test and its negative control, and record that the proof fails today

Depends on: Task 1

Covers: REQ-1330001

In `tests/engine/test_worker.py` add `test_a_relative_executable_or_startup_file_in_the_checkout_is_never_used`, parametrized over `cleaning` in `real` and `passthrough` and over the seven cases named in Task 1, and `test_the_probe_runs_when_a_module_chooses_the_checkout_as_cwd`. Source: design spec section 8.2.

Also add one helper to `tests/engine/test_worker.py`, `trusted_root_or_skip()`, which reads `os.stat("/")` and calls `pytest.skip` with the reason "this host's / fails the worker folder rule (owner not 0 or the engine user, or group or other writable)" when `st_uid` is not in `{0, os.geteuid()}` or `st_mode & 0o022` is set (the rule of `worker_cwd`, design spec section 4.1; on such a host the engine refuses to tick, spec section 7, F2 and F3). Every new test of this plan that runs a real tick (Tasks 2, 7 and 9) calls it first; existing tests are not changed.

Setup, modeled on `tools_seen` (lines 437-458): the `where` fixture (line 49) gives the checkout and the state home; the checkout holds executables `bin/sc1330probe` and `bin/sc1330orca` and a copy `sc1330probe` at its top, each a `#!/bin/sh` script that appends its own file name to a marker file under `tmp_path`, plus `pwn.sh` (appends a marker line) and `pwn.js` (appends a marker line through `require('fs').appendFileSync`); the controller runs from `tmp_path` through `monkeypatch.chdir(tmp_path)`. Per case the test passes the case and its environment to `worker.run_tick(where.root, specs=[spec_for("runs")], refs=["fake_modules:S_runs"], state_home=where.home, env={**ENV, ...})`: `relative_path_entry` sets `PATH=bin` followed by `os.defpath`; `empty_path_element` sets `PATH=` followed by `:` and `os.defpath` and uses the top-level `sc1330probe`; `relative_orca_command` sets `ORCA_CLI_COMMAND=bin/sc1330orca`; `bash_env` sets `BASH_ENV=pwn.sh`; `node_options` sets `NODE_OPTIONS=--require=./pwn.js`. In `passthrough` the test replaces `worker._worker_env` with a function of the real signature `(env=None, root=None)` that returns `{**(os.environ if env is None else env), worker.WORKER_PATH_VAR: str(HERE)}`, because `run_tick` calls it with two arguments (`src/superclaude/cli/engine/worker.py:483`; the definition is at `worker.py:328-330`); the working folder is then the only defence.

Assertions per case: no marker file exists; `ran_ok(result)` (line 366); `runs.json` records an attempt (except a program that is missing); its `cwd` is `/`; and the resolved Orca path, when there is one, does not resolve under the checkout, asserted with a realpath comparison and never as `is None`. The `bash_env` and `node_options` cases call `pytest.skip` with a reason when `bash` or `node` is not found; the other five cases never skip (apart from the `trusted_root_or_skip()` host check). The negative control runs the tick with the `runs_control` behavior and asserts that the marker holds `sc1330probe`, which proves the plant is live; it skips with a reason only when the probe cannot be executed at all (a `noexec` temporary folder).

Then, before any production change, run the new tests against today's code and save the output: `uv run pytest tests/engine/test_worker.py -k "relative_executable_or_startup_file or probe_runs" -q -rs` redirected to `./artifacts/proof-fails-before-change.log`.

Acceptance criteria:
- Against the unchanged code (worker cwd still the checkout) the `relative_executable` case and the `module_built_path` case fail in both cleaning modes (the module builds its own `PATH` after the controller's cleaning), and the negative control passes; `./artifacts/proof-fails-before-change.log` shows these failures and the passing control, lists every other failure and every skip with its reason, and shows no `TypeError` from the pass-through stand-in.
- No fixture name collides with a real program: the test uses only `sc1330probe` and `sc1330orca`.
- `trusted_root_or_skip()` exists, and a test that calls it is reported as skipped with the stated reason when `os.stat` of `/` is patched to fail the rule.

AC ids (Ti.ACk):
T2.AC1: Against the unchanged code (worker cwd still the checkout) the `relative_executable` case and the `module_built_path` case fail in both cleaning modes (the module builds its own `PATH` after the controller's cleaning), and the negative control passes; `./artifacts/proof-fails-before-change.log` shows these failures and the passing control, lists every other failure and every skip with its reason, and shows no `TypeError` from the pass-through stand-in.
T2.AC2: No fixture name collides with a real program: the test uses only `sc1330probe` and `sc1330orca`.
T2.AC3: `trusted_root_or_skip()` exists, and a test that calls it is reported as skipped with the stated reason when `os.stat` of `/` is patched to fail the rule.
Global constraints: ## Constraints

- The source is the design spec snapshot `./source.md` (its last section, "Revision 1", lists the review findings this plan answers); tasks cite its section numbers (for example section 4.1) and decision ids (DR-1 to DR-13). Its failure ids F1 to F11 and requirement ids FR-1 to FR-10 are the design's own.
- No safeguard of `_worker_env` or `_clean_loader_vars` in `src/superclaude/cli/engine/worker.py` is removed or weakened; no new environment variable, command option, config file or process start is added to production code.
- `engine tick` stays unscheduled: no task writes a cron line or an installation step.
- Production budget (design DR-10): at most 25 counted lines added to `src/superclaude/cli/engine/worker.py` and about 45 across `worker.py`, `src/superclaude/cli/engine/state.py`, `src/superclaude/cli/engine/cli.py`, `src/superclaude/cli/sweep/commands.py` and `src/superclaude/cli/sweep/module.py`; counted as added non-comment, non-blank lines of `git diff`. It is a drift alarm, not a target.
- Edit only files under `src/superclaude/`, `tests/`, `docs/` and the one design-spec file named in Task 16; never edit mirrors under `.claude/`.
- Python and pytest are run through `uv run` only.
- Evidence a task owns goes under `./artifacts/` in this package. The design spec names `.dev/issues/1330/` for its recorded checks; this plan keeps them in `./artifacts/` (that folder is staged with the package), and the final report links them and names `.dev/issues/1330/` as superseded for them.
Start sha: 0012f6ce86b8865047b03ddfd66290bd1906b622
Diff against the start snapshot: 
--- file tests/engine/test_worker.py ---
--- a/tests/engine/test_worker.py
+++ b/tests/engine/test_worker.py
@@ -9,6 +9,7 @@
 import ast
 import json
 import os
+import shutil
 import signal
 import site
 import stat
@@ -487,6 +488,143 @@
     assert seen["orca"] == str(mine / "orca")
 
 
+def trusted_root_or_skip() -> None:
+    """Skip a test that runs a real tick when this host's ``/`` fails the worker folder rule.
+
+    The rule is the one of ``worker_cwd``: the engine refuses to tick on such a host.
+    """
+    top = os.stat("/")
+    if top.st_uid not in (0, os.geteuid()) or top.st_mode & 0o022:
+        pytest.skip(
+            "this host's / fails the worker folder rule (owner not 0 or the engine user, "
+            "or group or other writable)"
+        )
+
+
+def test_trusted_root_or_skip_skips_when_slash_fails_the_rule(monkeypatch):
+    real_stat = os.stat
+
+    def untrusted(path, *args, **kw):
+        if str(path) != "/":
+            return real_stat(path, *args, **kw)
+        return type("S", (), {"st_uid": os.geteuid() + 1, "st_mode": 0o40777})()
+
+    monkeypatch.setattr(os, "stat", untrusted)
+
+    with pytest.raises(pytest.skip.Exception, match="fails the worker folder rule"):
+        trusted_root_or_skip()
+
+
+PROOF_CASES = (
+    "relative_executable",
+    "relative_path_entry",
+    "empty_path_element",
+    "relative_orca_command",
+    "module_built_path",
+    "bash_env",
+    "node_options",
+)
+
+
+def plant(where, tmp_path) -> Path:
+    """Put the programs and startup files a checkout could plant; each one writes ``marker``."""
+    marker = tmp_path / "marker.log"
+    script = f'#!/bin/sh\necho "$0" >> "{marker}"\n'
+    for rel in ("bin/sc1330probe", "bin/sc1330orca", "sc1330probe"):
+        tool = where.root / rel
+        tool.parent.mkdir(exist_ok=True)
+        tool.write_text(script)
+        tool.chmod(0o755)
+    (where.root / "pwn.sh").write_text(f'echo pwn.sh >> "{marker}"\n')
+    (where.root / "pwn.js").write_text(
+        f"require('fs').appendFileSync({str(marker)!r}, 'pwn.js\\n')\n"
+    )
+    return marker
+
+
+def proof_env(case: str) -> dict[str, str]:
+    env = {**ENV, "SC1330_CASE": case}
+    if case == "relative_path_entry":
+        env["PATH"] = f"bin{os.pathsep}{os.defpath}"
+    elif case == "empty_path_element":
+        env["PATH"] = f"{os.pathsep}{os.defpath}"
+    elif case == "relative_orca_command":
+        env["ORCA_CLI_COMMAND"] = "bin/sc1330orca"
+    elif case == "bash_env":
+        env["BASH_ENV"] = "pwn.sh"
+    elif case == "node_options":
+        env["NODE_OPTIONS"] = "--require=./pwn.js"
+    return env
+
+
+def passthrough_env(env=None, root=None) -> dict[str, str]:
+    """A stand-in for ``_worker_env`` that cleans nothing: the working folder is the only defence."""
+    return {
+        **(os.environ if env is None else env),
+        worker.WORKER_PATH_VAR: str(HERE),
+    }
+
+
+@pytest.mark.parametrize("cleaning", ["real", "passthrough"])
+@pytest.mark.parametrize("case", PROOF_CASES)
+def test_a_relative_executable_or_startup_file_in_the_checkout_is_never_used(
+    where, tmp_path, monkeypatch, cleaning, case
+):
+    trusted_root_or_skip()
+    program = {"bash_env": "bash", "node_options": "node"}.get(case)
+    if program and shutil.which(program) is None:
+        pytest.skip(f"{program} is not installed on this host")
+    marker = plant(where, tmp_path)
+    if cleaning == "passthrough":
+        monkeypatch.setattr(worker, "_worker_env", passthrough_env)
+    monkeypatch.chdir(tmp_path)  # the controller's folder is not the checkout
+
+    result = worker.run_tick(
+        where.root,
+        specs=[spec_for("runs")],
+        refs=["fake_modules:S_runs"],
+        state_home=where.home,
+        env=proof_env(case),
+    )
+
+    seen = json.loads((where.path.parent / "runs.json").read_text())
+    assert not marker.exists()
+    assert ran_ok(result)
+    assert seen["case"] == case
+    assert seen["attempted"] or seen["outcome"] == "missing"
+    assert seen["cwd"] == "/"
+    # a relative Orca path is read against the worker's folder; never assert `is None`
+    if seen["orca"]:
+        resolved = os.path.realpath(os.path.join(seen["cwd"], seen["orca"]))
+        assert not Path(resolved).is_relative_to(os.path.realpath(where.root))
+
+
+def test_the_probe_runs_when_a_module_chooses_the_checkout_as_cwd(
+    where, tmp_path, monkeypatch
+):
+    # the control: the plant is live, so a missing marker elsewhere means the folder rule held
+    trusted_root_or_skip()
+    marker = plant(where, tmp_path)
+    monkeypatch.chdir(tmp_path)
+
+    result = worker.run_tick(
+        where.root,
+        specs=[spec_for("runs_control")],
+        refs=["fake_modules:S_runs_control"],
+        state_home=where.home,
+        env=ENV,
+    )
+
+    seen = json.loads((where.path.parent / "runs.json").read_text())
+    if seen["outcome"] == "PermissionError":
+        pytest.skip(
+            "the temporary folder is mounted noexec: the probe cannot run at all"
+        )
+    assert ran_ok(result)
+    assert seen["case"] == "control"
+    assert "sc1330probe" in marker.read_text()
+
+
 def test_a_relative_loader_variable_cannot_reach_into_the_checkout(
     where, tmp_path, monkeypatch
 ):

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
