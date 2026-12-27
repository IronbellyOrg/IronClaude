b0fe0d3dffa1db5f6f5ba5be3f97ee829869812e
Review one task for spec compliance.

Task brief: ## Task 2: Split the test target into a parallel step and a serial step

Depends on: Task 1

In `Makefile`, add a variable `SERIAL_TESTS := tests/cli/test_verify_sync_hooks.py` and make the `test` target run two steps with `uv run --extra dev pytest` (the extra guarantees xdist in a fresh checkout): first `-n auto --dist worksteal` with one `--ignore=` for each `SERIAL_TESTS` entry, then `pytest $(SERIAL_TESTS)` without `-n`. The second step runs even when the first fails, and the target exits non-zero when either fails.

Add `tests/ci_support/test_local_test_target.py`. It runs `make test` with a stand-in `uv` first on `PATH` that records its arguments and returns a chosen exit code (clear `MAKEFLAGS`, `MFLAGS` and `MAKELEVEL` in the child), so no real suite runs. Also update the comment and message about who runs the file serially in `tests/cli/test_verify_sync_hooks.py` (about lines 46-53) to name `make test` too.

Covers: REQ-1969001

Acceptance criteria:
- The new test shows: exactly two runs, in order; the paths ignored by the parallel run equal the paths run by the serial run; those paths include every `serial-only` entry of `tests/ci_support/lanes.yaml`; the serial run has no `-n`; a failing first run still starts the second; a failure in either run makes the target fail; both succeeding makes it succeed.
- The node ids of `pytest --collect-only -q` for the old command equal the union of the ids of the two new steps, with no id in both; both sides are collected on the same tree after the dev extra is installed (F6). The counts are written to `./artifacts/t2-collection.md`.
- `make ci-check` passes with the new test file.
- `uv run --extra dev pytest tests/ci_support/test_local_test_target.py tests/ci_support/test_serial_guard.py tests/docs/test_test_suite_and_ci_page.py` passes.
- Start state: none, reads no runtime id at start: Makefile:14


AC ids:
T2.AC1: The new test shows: exactly two runs, in order; the paths ignored by the parallel run equal the paths run by the serial run; those paths include every `serial-only` entry of `tests/ci_support/lanes.yaml`; the serial run has no `-n`; a failing first run still starts the second; a failure in either run makes the target fail; both succeeding makes it succeed.
T2.AC2: The node ids of `pytest --collect-only -q` for the old command equal the union of the ids of the two new steps, with no id in both; both sides are collected on the same tree after the dev extra is installed (F6). The counts are written to `./artifacts/t2-collection.md`.
T2.AC3: `make ci-check` passes with the new test file.
T2.AC4: `uv run --extra dev pytest tests/ci_support/test_local_test_target.py tests/ci_support/test_serial_guard.py tests/docs/test_test_suite_and_ci_page.py` passes.
T2.AC5: Start state: none, reads no runtime id at start: Makefile:14
Global constraints: ## Constraints

- Exclude, skip or weaken no test to get a pass. The only file left out of the parallel step is one that the serial step runs.
- Do not change which tests the hosted checks run. The install and run lines of `.github/workflows/test.yml` and `.github/workflows/ci-trial.yml` stay as they are.
- Do not edit `CLAUDE.md` or `docs/developer-guide/technical-architecture.md`: their `make test` lines stay true and their text is hash-pinned.
- Ask the coordinator before each full run of the suite (`make test` or a bare `pytest`); at most two full runs at a time on this machine.
- File no follow-up issue.


Start sha: b0fe0d3dffa1db5f6f5ba5be3f97ee829869812e
Diff against the start snapshot: diff --git a/Makefile b/Makefile
index ac6e6d9c89..aa0c42d2f5 100644
--- a/Makefile
+++ b/Makefile
@@ -10,10 +10,16 @@ install:
 	@echo "✅ Installation complete!"
 	@echo "   Run 'make verify' to check installation"
 
-# Run tests
+# Files that must not run beside other tests: left out of the parallel step, then run alone
+SERIAL_TESTS := tests/cli/test_verify_sync_hooks.py
+
+# Run tests: a parallel step, then the serial files; both run even if the first fails
 test:
 	@echo "Running tests..."
-	uv run pytest
+	@rc=0; \
+	uv run --extra dev pytest -n auto --dist worksteal $(addprefix --ignore=,$(SERIAL_TESTS)) || rc=1; \
+	uv run --extra dev pytest $(SERIAL_TESTS) || rc=1; \
+	exit $$rc
 
 # CI test selection (issue 1420): the file inventory, the ledger and the plan phase of the completeness check
 ci-check:
diff --git a/tests/cli/test_verify_sync_hooks.py b/tests/cli/test_verify_sync_hooks.py
index af4cb2f536..b356eb00d4 100644
--- a/tests/cli/test_verify_sync_hooks.py
+++ b/tests/cli/test_verify_sync_hooks.py
@@ -42,13 +42,13 @@ class SerialOnlyError(RuntimeError):
 
 
 # Collection inside a worker would let the tests below race on the shared repository files. The
-# serial step of the `lint` job (.github/workflows/test.yml) runs this file without `-n`, and
-# every parallel run passes `--ignore=tests/cli/test_verify_sync_hooks.py`.
+# serial step of the `lint` job (.github/workflows/test.yml) and of `make test` runs this file
+# without `-n`, and every parallel run passes `--ignore=tests/cli/test_verify_sync_hooks.py`.
 if os.environ.get("PYTEST_XDIST_WORKER"):
     raise SerialOnlyError(
         "tests/cli/test_verify_sync_hooks.py must run serially: it mutates real repository files "
-        "and cannot run inside an xdist worker. Run it without -n (the serial step of the `lint` "
-        "job in .github/workflows/test.yml does) and pass "
+        "and cannot run inside an xdist worker. Run it without -n (`make test` and the serial step "
+        "of the `lint` job in .github/workflows/test.yml do) and pass "
         "--ignore=tests/cli/test_verify_sync_hooks.py to every parallel run."
     )
 
diff --git a/tests/ci_support/test_local_test_target.py b/tests/ci_support/test_local_test_target.py
new file mode 100644
index 0000000000..745ad057c2
--- /dev/null
+++ b/tests/ci_support/test_local_test_target.py
@@ -0,0 +1,61 @@
+"""``make test`` runs the suite in parallel, then the not-parallel-safe files alone (issue 1969).
+
+A stand-in ``uv`` on ``PATH`` records the arguments of each call, so no real suite runs.
+"""
+
+from __future__ import annotations
+
+import os
+import subprocess
+from pathlib import Path
+
+import pytest
+import yaml
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+
+FAKE_UV = """#!/bin/bash
+echo "$*" >> "$CALLS"
+read -r -a codes <<< "$CODES"
+exit "${codes[$(($(wc -l < "$CALLS") - 1))]}"
+"""
+
+
+def run_make_test(tmp_path: Path, first: int, second: int) -> tuple[int, list[list[str]]]:
+    uv = tmp_path / "uv"
+    uv.write_text(FAKE_UV)
+    uv.chmod(0o755)
+    calls = tmp_path / "calls"
+    env = {k: v for k, v in os.environ.items() if k not in ("MAKEFLAGS", "MFLAGS", "MAKELEVEL")}
+    env.update(PATH=f"{tmp_path}{os.pathsep}{env['PATH']}", CALLS=str(calls))
+    env["CODES"] = f"{first} {second}"
+    done = subprocess.run(
+        ["make", "test"], cwd=REPO_ROOT, env=env, capture_output=True, text=True, timeout=60
+    )
+    return done.returncode, [line.split() for line in calls.read_text().splitlines()]
+
+
+def test_a_parallel_run_then_a_serial_run_of_what_it_left_out(tmp_path):
+    code, calls = run_make_test(tmp_path, 0, 0)
+
+    assert code == 0
+    assert len(calls) == 2
+    parallel, serial = calls
+    prefix = ["run", "--extra", "dev", "pytest"]
+    assert parallel[:4] == prefix and serial[:4] == prefix
+    ignored = [a.removeprefix("--ignore=") for a in parallel if a.startswith("--ignore=")]
+    assert parallel[4:] == ["-n", "auto", "--dist", "worksteal"] + [f"--ignore={p}" for p in ignored]
+    # The serial run is exactly the ignored paths, so no test is in both runs or in neither.
+    assert serial[4:] == ignored
+
+    lanes = yaml.safe_load((REPO_ROOT / "tests/ci_support/lanes.yaml").read_text())
+    serial_only = {e["path"] for e in lanes["exclusions"] if e["kind"] == "serial-only"}
+    assert serial_only <= set(ignored)
+
+
+@pytest.mark.parametrize(("first", "second"), [(1, 0), (0, 1), (1, 1)])
+def test_a_failure_in_either_run_fails_the_target_and_both_still_run(tmp_path, first, second):
+    code, calls = run_make_test(tmp_path, first, second)
+
+    assert code != 0
+    assert len(calls) == 2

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
