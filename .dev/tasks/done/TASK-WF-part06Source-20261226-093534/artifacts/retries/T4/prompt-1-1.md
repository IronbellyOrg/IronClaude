f80250f955e17da4eca1db505c4c55d0b7f1f6df
Review one task for spec compliance.

Task brief: 
## Task 4: Replace the script's own reading of the variables by one call to `read_env()`

In `scripts/swarm_env_readiness.sh`. Source: Section 1, "Readiness script (C-1152)" and the acceptance check "with only skipped models set, blank credentials, or slots holding only white space, it exits 1 and does not print \"environment ready\". Its verdict equals that of `read_env()` for the same environment. It never prints the key"; Section 2, "Readiness script".

The fault: the script counts model slots by its own rule (lines 126 to 142). The command skips some models (`without_skipped_models`, `src/superclaude/cli/swarm/transports/openai_compat.py` lines 201 to 203), the script does not, so the script says "ready" for an environment in which the command refuses to start.

- Lines 103 to 148 (section 7 of the script) are replaced by one Python call that imports `read_env` and `TransportEnvError` from `superclaude.cli.swarm.transports.openai_compat` and calls `read_env()` with no argument (it reads the process environment). It is started the way `check_dep` (lines 76 to 90) starts Python: `uv run python` first when `uv` is on the path, then the plain interpreter `$python_bin` when the first way gave neither a count nor the missing-variable result (review finding F6).
- The three outcomes, each reported through the script's `ok` and `bad` helpers so the counts and the exit code at lines 150 to 163 stay as they are: `read_env()` returns, and the script reports the number of usable models (`len` of its `models`); `read_env()` raises `TransportEnvError`, the Python call ends with its own exit code 3, and the script reports the text of that error (it holds variable names only) as a failure; neither way of starting Python gives one of those two results (for example the package cannot be imported), and the script reports a failure that says the environment contract could not be checked (review finding F6).
- The Python call prints only the count or the error text. It never prints the address or the key. The script never echoes `T2ProxyKey`.
- The summary says what "ready" covers: the line after "environment ready for swarm run." states that it covers the default variable names (`T2ProxyUrl`, `T2ProxyKey`, `T2Model01` to `T2Model09`) and the environment's model slots only, and that a lens or a job that names other variables or its own models is not checked.
- The two constants that only the removed code used (`T2_MODEL_MAX_SLOTS` and `T2_MODEL_ENV_PREFIX`, lines 38 to 40) are removed, and the header comment (item 7 on lines 14 to 15 and the sentence on lines 17 to 20) says the check is the command's own `read_env()`.
- The script keeps `set -euo pipefail`; the exit status of the Python call is read in an `if` or with `|| rc=$?`, so a failing call does not end the script before the summary.

Write the tests first, in `tests/swarm/test_t2_env_contract.py`. Each test runs the script with `bash` in a clean environment (`env` holds only the listed variables and a `PATH` whose first entry is a temporary folder). That folder holds a stand-in `uv` and a stand-in `python3`, both small shell scripts that start the test's own Python (`sys.executable`): the stand-in `uv` answers `--version` and passes the arguments after `run python` on. The key is a made-up marker value in every case except blank credentials, whose key holds only spaces (review finding F1).

- Skipped models only (`T2ProxyUrl`, the key and `T2Model01=glm-5.4`): exit 1, "environment ready" not printed. Fails today (the script says ready).
- Sparse slots (slot 1 white space, slot 3 a model, slot 5 a skipped model, slot 7 a model): exit 0 and the output reports 2 usable models. Fails today (it reports 3).
- Enough models (three plain model names): exit 0, "environment ready" printed, and the sentence that says what "ready" covers is printed. Fails today (the sentence is not there).
- Blank credentials (the key holds only spaces): exit 1 and the output names `T2ProxyKey`. Passes today and is its own case.
- Slots that hold only white space: exit 1. Passes today and is its own case.
- Missing address: exit 1 and the output names `T2ProxyUrl`. Passes today and is its own case.
- Each of the six environment cases above also asserts that the script exits 0 exactly when `read_env(env)` returns without raising and, except blank credentials, that the marker value of the key appears neither in the standard output nor in the error output; neither check is a separate test (review finding F1).
- Package cannot be imported: with a complete valid environment, `httpx`, `click` and `rich` importing as usual and only `superclaude` failing to import (a folder first on `PYTHONPATH` holds a `superclaude` package that raises `ImportError`) (review finding F5), the script exits 1, does not print "environment ready", the output says the environment contract could not be checked, and the marker value appears in neither output (review finding F1). Fails today (today's script never imports the package, so it says ready and exits 0).
- First way fails (review finding F6): the stand-in `uv` answers `--version` and exits 1 on `run python`, the stand-in `python3` works, and the environment is complete and valid: exit 0, "environment ready" printed, and the marker value appears in neither output. Passes today and is its own case.

Acceptance criteria:
- [T4.AC1] The new tests fail before the change (`./artifacts/t4-fail.md`, which names the four cases that pass today (review finding F6)) and pass after it (`./artifacts/t4-pass.md`).
- [T4.AC2] After the change `tests/swarm/test_t2_env_contract.py` passes, and `bash -n scripts/swarm_env_readiness.sh` exits 0.
- [T4.AC3] The script holds no loop over model slots and no reading of `T2Model0` variables of its own; `grep -n -E 'T2Model0|resolved_slots' scripts/swarm_env_readiness.sh` shows only comment or message lines.
- [T4.AC4] No test of this task uses a real key or calls a model; the script makes no network call.
- [T4.AC5] Start state: none, reads no runtime id at start: scripts/swarm_env_readiness.sh:103

Global constraints: 
## Constraints

- Scope is part 06 of the source only (findings C-0470, C-0638, C-0468, C-1152): three separate parts, each with its own tests. One passing part does not stand in for another. No new command option, no new field in any file a run writes.
- Line numbers in this plan were read at commit `14e7011bc`. Line numbers inside Section 1 of `./source.md` are older and are leads only; Section 2 of the source holds the current ones.
- Not changed: `src/superclaude/cli/swarm/merge.py` (it has a written limit on its content and length, enforced by tests); `session_name` in `src/superclaude/cli/swarm/tmux.py` (it names new sessions and appears in messages); the "tmux available" check of launch (`src/superclaude/cli/swarm/commands.py` line 1469) and of attach (line 4280); `list_swarm_sessions`. No old file in an output folder is deleted.
- No model call and no real swarm run. The job-control test that uses a real tmux server starts only `sleep`, uses a private socket folder (the `TMUX_TMPDIR` variable) with the `TMUX` variable removed, ends its own server when done, and is skipped when the tmux program is missing. The readiness tests give the script a made-up key value and never a real one. Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first: each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-part06Source-20261226-084437 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing and the skipped cases. Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares. A skipped tmux test is not proof: when the real-tmux test of Task 1 is skipped, `./artifacts/pr-notes.md` says so.
- Only the test files a task names are run while building. `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect`, `make lint`, the format check, `make sync-dev`, `make verify-sync` and one full test run are the executor's gate before the single commit.
- No existing test is loosened. The one test that pins the old behaviour (`test_kill_tmux_unavailable_exits_usage`, `tests/swarm/test_kill_cmd.py` line 104) is changed in Task 2 and named in `./artifacts/pr-notes.md` with the reason.
- Documents: under `docs/swarm` only the passages Task 5 lists are corrected, each read at its current line number and edited only when this plan's code change makes it wrong. A passage outside that list is never edited; Task 6 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` and raised counts in `tests/ci_support/test_selection_check.py` (the line that holds `len(keep) == 219`), in the same commit. This plan adds tests only to four unmarked modules (Task 6 checks it).
- A generated record of more than 1000 lines is not committed; Task 6 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. One commit and one pull request, whose text says "Refs IronbellyOrg/IronClaude#1765 (part 06)" and uses no closing word; the text also includes from `./artifacts/pr-notes.md` the three limits that Section 2 of the source, "Standing limits for this part", names (review finding F3). No GitHub issue is created.

Start sha: f80250f955e17da4eca1db505c4c55d0b7f1f6df
Diff against the start snapshot: 
diff --git a/scripts/swarm_env_readiness.sh b/scripts/swarm_env_readiness.sh
index 66fecefed..19e38fe94 100755
--- a/scripts/swarm_env_readiness.sh
+++ b/scripts/swarm_env_readiness.sh
@@ -11,13 +11,22 @@
 #   4. Click importable       (required — fail)
 #   5. Rich  importable       (required — fail)
 #   6. tmux present           (optional — WARN only, never fail)
-#   7. T2 proxy env vars      (required — fail): T2ProxyUrl, T2ProxyKey,
-#                              and >= 1 of T2Model01..T2Model09.
+#   7. T2 proxy env vars      (required — fail): checked by the swarm's own
+#                              read_env(), so this script and 'swarm run'
+#                              agree: T2ProxyUrl, T2ProxyKey and at least one
+#                              usable model in the T2Model01..T2Model09 slots
+#                              (GLM slots are not used).
 #
 # Exits NON-ZERO if any REQUIRED check fails, mirroring the INV-007 env-missing
-# failure path (docs/swarm/env-readiness.md §3): the missing T2 contract is
-# enumerated verbatim so the operator can fix it in one pass. tmux absence is a
-# warning only — the default inline pipeline runs without it.
+# failure path (docs/swarm/env-readiness.md §3): read_env()'s own error text
+# names every missing variable so the operator can fix it in one pass. A
+# contract that cannot be checked at all (the package cannot be imported) is a
+# failure too, never "ready". tmux absence is a warning only — the default
+# inline pipeline runs without it.
+#
+# "Ready" covers the default variable names and the environment's model slots
+# only. A lens or job that names other variables or its own models is not
+# checked here.
 #
 # This surface speaks ONLY to the OpenAI-compatible T2 proxy. No Anthropic /
 # native host-vendor credential is read, required, or accepted.
@@ -35,10 +44,6 @@ ok()   { printf '%s %s\n' "$PASS" "$1"; }
 bad()  { printf '%s %s\n' "$FAIL" "$1"; failures=$((failures + 1)); }
 warn() { printf '%s %s\n' "$WARN" "$1"; warnings=$((warnings + 1)); }
 
-# T2 model slot bound — matches T2_MODEL_MAX_SLOTS = 9 (config.py / doc §2).
-T2_MODEL_MAX_SLOTS=9
-T2_MODEL_ENV_PREFIX='T2Model0'
-
 printf '== MultiModelSwarm environment readiness ==\n'
 printf '   (OPS-002 preflight — see docs/swarm/env-readiness.md)\n\n'
 
@@ -101,50 +106,57 @@ else
 fi
 
 # --- 7. T2 proxy env contract -----------------------------------------------
-# Mirrors read_env()/TransportEnvError: collect every missing mandatory name in
-# one pass (T2ProxyUrl, T2ProxyKey, and >= 1 T2Model01..T2Model09 slot).
-missing=''
-add_missing() {
-  if [ -z "$missing" ]; then
-    missing="$1"
-  else
-    missing="$missing, $1"
+# One source of truth: the swarm's own read_env(). The Python call prints only
+# the count of usable models or the error text (variable names); it never
+# prints the address or the key. Exit codes of the call: 0 = contract complete,
+# 3 = TransportEnvError, anything else = the check itself could not run.
+contract_py='
+import sys
+try:
+    from superclaude.cli.swarm.transports.openai_compat import (
+        TransportEnvError,
+        read_env,
+    )
+except Exception:
+    sys.exit(4)
+try:
+    config = read_env()
+except TransportEnvError as exc:
+    print(exc)
+    sys.exit(3)
+print(len(config.models))
+'
+
+contract_out=''
+contract_rc=4
+# Sets contract_out / contract_rc; returns 0 only on a usable answer.
+run_contract() {
+  contract_rc=0
+  contract_out="$("$@" -c "$contract_py" 2>/dev/null)" || contract_rc=$?
+  if [ "$contract_rc" -eq 0 ] && printf '%s' "$contract_out" | grep -Eq '^[0-9]+$'; then
+    return 0
   fi
-}
-
-# Whitespace-only values are treated as absent (doc §2 slot semantics).
-url_val="$(printf '%s' "${T2ProxyUrl-}" | tr -d '[:space:]')"
-key_val="$(printf '%s' "${T2ProxyKey-}" | tr -d '[:space:]')"
-
-if [ -z "$url_val" ]; then
-  add_missing T2ProxyUrl
-fi
-if [ -z "$key_val" ]; then
-  add_missing T2ProxyKey
-fi
-
-# Probe T2Model01..T2Model0<MAX>; count any non-whitespace-only slot.
-resolved_slots=0
-slot=1
-while [ "$slot" -le "$T2_MODEL_MAX_SLOTS" ]; do
-  var_name="${T2_MODEL_ENV_PREFIX}${slot}"
-  # Indirect expansion (portable in bash).
-  slot_raw="${!var_name-}"
-  slot_val="$(printf '%s' "$slot_raw" | tr -d '[:space:]')"
-  if [ -n "$slot_val" ]; then
-    resolved_slots=$((resolved_slots + 1))
+  if [ "$contract_rc" -eq 3 ] && [ -n "$contract_out" ]; then
+    return 0
   fi
-  slot=$((slot + 1))
-done
+  contract_rc=4
+  return 1
+}
 
-if [ "$resolved_slots" -eq 0 ]; then
-  add_missing "${T2_MODEL_ENV_PREFIX}1..${T2_MODEL_ENV_PREFIX}${T2_MODEL_MAX_SLOTS}"
+# Same order as check_dep: `uv run python` first, then the bare interpreter.
+contract_answered=0
+if command -v uv >/dev/null 2>&1 && run_contract uv run python; then
+  contract_answered=1
+elif [ -n "$python_bin" ] && run_contract "$python_bin"; then
+  contract_answered=1
 fi
 
-if [ -z "$missing" ]; then
-  ok "T2 proxy env contract complete (T2ProxyUrl, T2ProxyKey, $resolved_slots model slot(s))."
+if [ "$contract_answered" -eq 0 ]; then
+  bad "T2 proxy environment contract could not be checked: the superclaude package could not be loaded ('uv run python' and '${python_bin:-python}' both failed). Install project deps (e.g. 'make dev')."
+elif [ "$contract_rc" -eq 0 ]; then
+  ok "T2 proxy env contract complete (T2ProxyUrl, T2ProxyKey, $contract_out usable model(s))."
 else
-  bad "T2 proxy env contract incomplete; missing: ${missing}. Set T2ProxyUrl, T2ProxyKey, and at least one ${T2_MODEL_ENV_PREFIX}1..${T2_MODEL_MAX_SLOTS} slot."
+  bad "$contract_out"
 fi
 
 # --- summary + exit ----------------------------------------------------------
@@ -157,6 +169,8 @@ if [ "$failures" -gt 0 ]; then
 fi
 
 printf '%s environment ready for swarm run.\n' "$PASS"
+printf '   "ready" covers the default variable names (T2ProxyUrl, T2ProxyKey, T2Model01 to T2Model09) and the model slots of this environment only.\n'
+printf '   A lens or job that names other variables or its own models is not checked.\n'
 if [ "$warnings" -gt 0 ]; then
   printf '   (%d optional warning(s) — non-blocking.)\n' "$warnings"
 fi
diff --git a/tests/swarm/test_t2_env_contract.py b/tests/swarm/test_t2_env_contract.py
index c891b0987..a76109708 100644
--- a/tests/swarm/test_t2_env_contract.py
+++ b/tests/swarm/test_t2_env_contract.py
@@ -27,6 +27,12 @@ tests:
 
 from __future__ import annotations
 
+import os
+import shutil
+import subprocess
+import sys
+from pathlib import Path
+
 import pytest
 
 from superclaude.cli.swarm.config import (
@@ -215,3 +221,171 @@ def test_read_env_default_reads_os_environ(monkeypatch: pytest.MonkeyPatch) -> N
     assert config.base_url == "https://proxy.example/v1"
     assert config.api_key == "k"
     assert config.models == ("m-default",)
+
+
+# ---------------------------------------------------------------------------
+# The readiness script -- ``scripts/swarm_env_readiness.sh`` says "ready"
+# only when ``read_env()`` agrees (issue 1765). Each test runs the script
+# with ``bash`` in a clean environment: only the listed variables, and a
+# ``PATH`` whose first entry holds a stand-in ``uv`` and ``python3`` that
+# start this test's own Python. The key is a made-up marker, never a real one.
+# ---------------------------------------------------------------------------
+
+READINESS_SCRIPT = (
+    Path(__file__).resolve().parents[2] / "scripts" / "swarm_env_readiness.sh"
+)
+MARKER_KEY = "made-up-marker-key-1765"
+PROXY_URL = "https://proxy.example/v1"
+READY_LINE = "environment ready"
+
+
+def _run_readiness(
+    tmp_path: Path,
+    variables: dict[str, str],
+    *,
+    uv_run_works: bool = True,
+) -> subprocess.CompletedProcess[str]:
+    bin_dir = tmp_path / "bin"
+    bin_dir.mkdir()
+    python3 = bin_dir / "python3"
+    python3.write_text(f'#!/bin/sh\nexec "{sys.executable}" "$@"\n')
+    run_python = f'shift 2; exec "{sys.executable}" "$@"' if uv_run_works else "exit 1"
+    uv = bin_dir / "uv"
+    uv.write_text(
+        "#!/bin/sh\n"
+        'if [ "$1" = "--version" ]; then echo "uv 0.0.0 (stand-in)"; exit 0; fi\n'
+        f'if [ "$1" = "run" ] && [ "$2" = "python" ]; then {run_python}; fi\n'
+        "exit 2\n"
+    )
+    python3.chmod(0o755)
+    uv.chmod(0o755)
+    env = {"PATH": os.pathsep.join([str(bin_dir), "/usr/bin", "/bin"]), **variables}
+    bash = shutil.which("bash")
+    assert bash is not None
+    return subprocess.run(
+        [bash, str(READINESS_SCRIPT)],
+        env=env,
+        capture_output=True,
+        text=True,
+        timeout=120,
+        check=False,
+    )
+
+
+def _read_env_accepts(variables: dict[str, str]) -> bool:
+    try:
+        read_env(variables)
+    except TransportEnvError:
+        return False
+    return True
+
+
+_READINESS_CASES = {
+    # name: (variables, exit code, text the output must hold, text it must not hold)
+    "skipped-models-only": (
+        {"T2ProxyUrl": PROXY_URL, "T2ProxyKey": MARKER_KEY, "T2Model01": "glm-5.4"},
+        1,
+        [],
+        [READY_LINE],
+    ),
+    "sparse-slots": (
+        {
+            "T2ProxyUrl": PROXY_URL,
+            "T2ProxyKey": MARKER_KEY,
+            "T2Model01": "   ",
+            "T2Model03": "m-three",
+            "T2Model05": "glm-5.4",
+            "T2Model07": "m-seven",
+        },
+        0,
+        ["2 usable model"],
+        [],
+    ),
+    "enough-models": (
+        {
+            "T2ProxyUrl": PROXY_URL,
+            "T2ProxyKey": MARKER_KEY,
+            "T2Model01": "m-one",
+            "T2Model02": "m-two",
+            "T2Model03": "m-three",
+        },
+        0,
+        [READY_LINE, '"ready" covers the default variable names', "is not checked"],
+        [],
+    ),
+    "blank-credentials": (
+        {"T2ProxyUrl": PROXY_URL, "T2ProxyKey": "   ", "T2Model01": "m-one"},
+        1,
+        ["T2ProxyKey"],
+        [READY_LINE],
+    ),
+    "white-space-slots": (
+        {
+            "T2ProxyUrl": PROXY_URL,
+            "T2ProxyKey": MARKER_KEY,
+            "T2Model01": "  ",
+            "T2Model02": "\t",
+        },
+        1,
+        [],
+        [READY_LINE],
+    ),
+    "missing-address": (
+        {"T2ProxyKey": MARKER_KEY, "T2Model01": "m-one"},
+        1,
+        ["T2ProxyUrl"],
+        [READY_LINE],
+    ),
+}
+
+
+@pytest.mark.parametrize("case", sorted(_READINESS_CASES))
+def test_readiness_script_matches_read_env(tmp_path: Path, case: str) -> None:
+    variables, exit_code, present, absent = _READINESS_CASES[case]
+    result = _run_readiness(tmp_path, variables)
+    output = result.stdout + result.stderr
+
+    assert result.returncode == exit_code, output
+    for text in present:
+        assert text in result.stdout, output
+    for text in absent:
+        assert text not in output, output
+    # Same verdict as the command's own check for the same environment.
+    assert (result.returncode == 0) == _read_env_accepts(variables), output
+    if case != "blank-credentials":
+        assert MARKER_KEY not in output
+
+
+_VALID_ENVIRONMENT = {
+    "T2ProxyUrl": PROXY_URL,
+    "T2ProxyKey": MARKER_KEY,
+    "T2Model01": "m-one",
+}
+
+
+def test_readiness_script_fails_when_package_cannot_be_imported(
+    tmp_path: Path,
+) -> None:
+    """A valid environment is not "ready" when ``read_env`` cannot be loaded."""
+    broken = tmp_path / "shadow" / "superclaude"
+    broken.mkdir(parents=True)
+    (broken / "__init__.py").write_text('raise ImportError("stand-in: no package")\n')
+    variables = {**_VALID_ENVIRONMENT, "PYTHONPATH": str(broken.parent)}
+
+    result = _run_readiness(tmp_path, variables)
+    output = result.stdout + result.stderr
+
+    assert result.returncode == 1, output
+    assert READY_LINE not in output
+    assert "could not be checked" in result.stdout
+    assert MARKER_KEY not in output
+
+
+def test_readiness_script_falls_back_to_plain_python(tmp_path: Path) -> None:
+    """``uv run python`` failing does not hide a valid environment."""
+    result = _run_readiness(tmp_path, _VALID_ENVIRONMENT, uv_run_works=False)
+    output = result.stdout + result.stderr
+
+    assert result.returncode == 0, output
+    assert READY_LINE in result.stdout
+    assert MARKER_KEY not in output

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t4-fail.md (99 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t4-fail.md):
argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_t2_env_contract.py -k readiness
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=91 of=99 truncated=no
... (middle left out; read the file for all of it) ...
E     [ OK ] Python 3.11 (>= 3.10) via 'python3'.
E     [ OK ] UV present (uv 0.0.0 (stand-in)).
E     [ OK ] httpx importable ('uv run python -c "import httpx"').
E     [ OK ] Click importable ('uv run python -c "import click"').
E     [ OK ] Rich importable ('uv run python -c "import rich"').
E     [ OK ] tmux present (enables 'swarm run --detached').
E     [ OK ] T2 proxy env contract complete (T2ProxyUrl, T2ProxyKey, 1 model slot(s)).
E     
E     -- summary --
E        warnings: 0   failures: 0
E     [ OK ] environment ready for swarm run.
E     
E   assert 0 == 1
E    +  where 0 = CompletedProcess(args=['/usr/bin/bash', '/home/coder/workspaces/worktrees/IronClaude/issue-1765/scripts/swarm_env_read... model slot(s)).\n\n-- summary --\n   warnings: 0   failures: 0\n[ OK ] environment ready for swarm run.\n', stderr='').returncode
@@ raw 90-99 sha256=e3173e231f054c5d2d411673a8cdf20c1f26eb4b6bc6463c4d8dfdff67cc012a
=========================== short test summary info ============================
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[blank-credentials]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[missing-address]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[white-space-slots]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_falls_back_to_plain_python
FAILED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[enough-models]
FAILED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[skipped-models-only]
FAILED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[sparse-slots]
FAILED tests/swarm/test_t2_env_contract.py::test_readiness_script_fails_when_package_cannot_be_imported
4 failed, 4 passed, 13 deselected, 1 warning in 3.91s

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t4-pass.md (30 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t4-pass.md):
argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_t2_env_contract.py
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=23 of=31 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t4-pass-20261226T095932Z-4544032f.log sha256=4544032f79bdc4f3625d8ed77137e71bd79c45f27bc07420393762a1151c7c03 bytes=2713 lines=31 redactions=0
@@ raw 9-31 sha256=05efbd2c51ad26d30febab24057b47f891985c573f72ab6b4b30a3b659c7d069
=========================== short test summary info ============================
PASSED tests/swarm/test_t2_env_contract.py::test_env_var_names_match_spec
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_returns_transport_config
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_models_dense_and_ordered_by_slot
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_collects_up_to_max_slots
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_strips_whitespace
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_whitespace_only_treated_as_missing
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_immutable_transport_config
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_missing_url
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_missing_key
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_missing_all_models
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_missing_everything
PASSED tests/swarm/test_t2_env_contract.py::test_transport_env_error_message_lists_missing_names
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_default_reads_os_environ
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[blank-credentials]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[enough-models]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[missing-address]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[skipped-models-only]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[sparse-slots]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[white-space-slots]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_fails_when_package_cannot_be_imported
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_falls_back_to_plain_python
21 passed, 1 warning in 9.45s

Codegraph context
index_state: fresh
checked_at: 2026-12-26T09:46:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope
Extra context from the implementing session (observed command results, not claims to trust: check them against the files).

1. `bash -n scripts/swarm_env_readiness.sh` exited 0 after the change.
2. `grep -n -E 'T2Model0|resolved_slots' scripts/swarm_env_readiness.sh` printed two lines: line 17 (a header comment) and line 172 (a printf message line).
3. `ruff check` and `ruff format --check` pass on tests/swarm/test_t2_env_contract.py.
4. The tests run the script with a made-up key (`made-up-marker-key-1765`) and the address `https://proxy.example/v1`; the script makes no network call.
5. The saved summaries do not show it, but every test run here was started with the variable T2ProxyKey removed from the environment (the capture helper does that outside the recorded command).
6. t4-fail.md was captured before the script was changed, with `-k readiness`: four new cases fail and four pass, which is what the plan expects.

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
