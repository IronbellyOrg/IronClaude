9b2d2281e1f0f873a31ec75d9b32a8592b128c0f
Review one task for spec compliance.

Task brief: ## Task 1: Add pytest-xdist to the dev extra

Add `pytest-xdist>=3.5,<4` to the `dev` extra in `pyproject.toml`, regenerate `uv.lock` with `uv lock`, and add `execnet`, `pytest-xdist` and `py-cpuinfo2` (F1) to `scripts/dependency_baseline.txt` (the allow-list read by `scripts/verify_deps.py`), in the file's existing order. Three texts then become false and are corrected: the install-step comment in `.github/workflows/test.yml` (about line 79) and its twin in `.github/workflows/ci-trial.yml` (about line 46) that say xdist is not in the dev extra, and the module docstring of `tests/ci_support/test_record_xdist.py` (lines 6-7).

Acceptance criteria:
- Copy `uv.lock` aside before editing `pyproject.toml` (git ignores it, `.gitignore:231`, so there is no committed base; never force-add it). `uv lock --check` passes, and compared with that copy the lock adds only pytest-xdist and its own requirement execnet (no other package changes version) (F3).
- After `uv run --extra dev`, `make verify-deps` passes with `py-cpuinfo2` on the allow-list (F1).
- `uv run --extra dev pytest tests/identity/test_ci_trial_workflow.py tests/identity/test_workflow_aggregators.py tests/identity/test_split_graph_wired.py tests/ci_support/test_record_xdist.py` passes.
- Only comments change in the two workflow files.


AC ids:
T1.AC1: Copy `uv.lock` aside before editing `pyproject.toml` (git ignores it, `.gitignore:231`, so there is no committed base; never force-add it). `uv lock --check` passes, and compared with that copy the lock adds only pytest-xdist and its own requirement execnet (no other package changes version) (F3).
T1.AC2: After `uv run --extra dev`, `make verify-deps` passes with `py-cpuinfo2` on the allow-list (F1).
T1.AC3: `uv run --extra dev pytest tests/identity/test_ci_trial_workflow.py tests/identity/test_workflow_aggregators.py tests/identity/test_split_graph_wired.py tests/ci_support/test_record_xdist.py` passes.
T1.AC4: Only comments change in the two workflow files.
Global constraints: ## Constraints

- Exclude, skip or weaken no test to get a pass. The only file left out of the parallel step is one that the serial step runs.
- Do not change which tests the hosted checks run. The install and run lines of `.github/workflows/test.yml` and `.github/workflows/ci-trial.yml` stay as they are.
- Do not edit `CLAUDE.md` or `docs/developer-guide/technical-architecture.md`: their `make test` lines stay true and their text is hash-pinned.
- Ask the coordinator before each full run of the suite (`make test` or a bare `pytest`); at most two full runs at a time on this machine.
- File no follow-up issue.


Start sha: 9b2d2281e1f0f873a31ec75d9b32a8592b128c0f
Diff against the start snapshot: diff --git a/.github/workflows/ci-trial.yml b/.github/workflows/ci-trial.yml
index 52f03108da..000603400e 100644
--- a/.github/workflows/ci-trial.yml
+++ b/.github/workflows/ci-trial.yml
@@ -43,8 +43,7 @@ jobs:
           activate-environment: true
 
       - name: Install dependencies
-        # pytest-xdist is installed here, not in the `dev` extra, so uv.lock and
-        # scripts/dependency_baseline.txt (the `make verify-deps` allow-list) stay unchanged.
+        # The `dev` extra holds pytest-xdist; it is named here too so this step stays equal to the install step of test.yml.
         run: |
           uv pip install -e ".[dev]" "pytest-xdist>=3.5,<4"
           uv pip list
diff --git a/.github/workflows/test.yml b/.github/workflows/test.yml
index 1de3c54632..ee6c6d2f76 100644
--- a/.github/workflows/test.yml
+++ b/.github/workflows/test.yml
@@ -76,8 +76,7 @@ jobs:
           activate-environment: true
 
       - name: Install dependencies
-        # pytest-xdist is installed here, not in the `dev` extra, so uv.lock and
-        # scripts/dependency_baseline.txt (the `make verify-deps` allow-list) stay unchanged.
+        # The `dev` extra holds pytest-xdist; it is named here too so the shards do not depend on that.
         run: |
           uv pip install -e ".[dev]" "pytest-xdist>=3.5,<4"
           uv pip list
diff --git a/pyproject.toml b/pyproject.toml
index d3f4f8e4cc..436ea0727a 100644
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -46,6 +46,7 @@ dependencies = [
 dev = [
     "pytest-cov>=4.0.0",
     "pytest-benchmark>=4.0.0",
+    "pytest-xdist>=3.5,<4",  # `make test` runs the suite in parallel
     "scipy>=1.10.0",  # For A/B testing
     "mypy>=1.0",
 ]
diff --git a/scripts/dependency_baseline.txt b/scripts/dependency_baseline.txt
index f0bfb6a389..f34ce1be05 100644
--- a/scripts/dependency_baseline.txt
+++ b/scripts/dependency_baseline.txt
@@ -33,6 +33,7 @@ black
 build
 click
 coverage
+execnet
 iniconfig
 jsonschema
 jsonschema-specifications
@@ -47,11 +48,13 @@ pathspec
 platformdirs
 pluggy
 py-cpuinfo
+py-cpuinfo2
 pygments
 pyproject-hooks
 pytest
 pytest-benchmark
 pytest-cov
+pytest-xdist
 pytokens
 pyyaml
 referencing
diff --git a/tests/ci_support/test_record_xdist.py b/tests/ci_support/test_record_xdist.py
index dad949982d..a166f1b060 100644
--- a/tests/ci_support/test_record_xdist.py
+++ b/tests/ci_support/test_record_xdist.py
@@ -3,8 +3,8 @@
 A real ``pytest -n 2 --ci-record <folder>`` runs on a small generated tree in a subprocess. The tree's own
 ``conftest.py`` loads the real hooks of ``tests/conftest.py`` (Task 5) with ``pytest_plugins``, and the child
 gets the repository root in ``PYTHONPATH``, so the option is known and no stand-in is tested. The test is
-skipped when xdist is missing: xdist is not in the ``dev`` extra, so run it locally with
-``uv run --with pytest-xdist pytest tests/ci_support/test_record_xdist.py``; the big CI job installs xdist.
+skipped when xdist is missing: xdist is in the ``dev`` extra, so run it locally with
+``uv run --extra dev pytest tests/ci_support/test_record_xdist.py``.
 """
 
 from __future__ import annotations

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
