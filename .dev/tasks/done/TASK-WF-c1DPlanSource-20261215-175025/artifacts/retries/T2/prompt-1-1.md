b713a7d924f7d211ef55f18e3ce9ac196ee24ae7
Review one task for spec compliance.

Task brief: ## Task 2: Tie the ref's "not read" claims and the `.tmp-` clause to the driver with a test and failing cases (R-2 test, R-6 check, N-5)

Depends on: Task 1

Edit `tests/skills/iteration_clickup/test_inputs_contract.py` (it holds `check_read_section`, `READ_SECTION_BREAKS`, `_read_section`, `_read_blocks` and imports `load_lib`; add `load_iterclick` from `tests/skills/iteration_clickup/loader.py` and the module-level `iterclick = load_iterclick()` as `test_finish.py` does). Add:

- A table `DRIVER_USES` of the planning-run files the driver itself opens or hands on although `inputs.py` does not look them up: one entry, `handoff/features/*.md` with the words `S3 text worker`.
- `check_driver_uses(text)` (or an extension of `check_read_section`, whichever keeps the existing signature working): for every file of `DRIVER_USES`, the ref's block of that file names the words of its entry and contains neither "never read" nor "never reads"; each failure is a returned problem.
- A behaviour test `test_the_driver_hands_each_existing_feature_file_to_the_text_worker`: build a temporary planning run holding `handoff/features/<feature id>.md` for one feature (use the helpers of `tests/skills/iteration_clickup/planrun.py` or a `tmp_path` with the file only) and assert that `iterclick._feature_files(facts, desired)` returns that absolute path in `found` and the other feature ids in `omitted`. Read `_feature_files` and `tests/skills/iteration_clickup/test_texts_verbs.py` (test at about line 336) first to build the two arguments the same way. If the driver stops using the files, this test fails and sends the reader to the ref.
- A source scan `test_the_driver_joins_a_path_to_the_planning_run_only_where_the_table_says`: read every `scripts/**/*.py` of the skill except `lib/inputs.py` and find each expression that builds a path from the planning run folder variable (`Path(plan_run)` in `iterclick.py` and `Path(planning_run_dir)` in `lib/state.py`); the scan keys on the full chain of joined constant names and reports each path once, as its longest chain and never a prefix of it; a use that joins nothing (for example `Path(plan_run).is_dir()`) is not reported; a name such as `base` or `folder` is followed only inside the function where it is assigned from the folder variable or from a join on it (M2). The set of (file name, chain) pairs equals a table in the test: `iterclick.py: handoff/features/*` and `state.py: clickup/return-contract.yaml` (M2). A pair that is not in the table fails with a message that tells the reader to describe the new use in the ref and add it to the table. The scan passes on the current driver.
- Failing cases: (1) a ref copy where `S3 text worker` is removed from the features block; (2) a copy where that block says "the code never reads them"; (3) a ref copy where the `.tmp-` clause is removed from the `plan/*` block (a check `check_tmp_clause(text)` that requires `.tmp-` in the blocks `cards/*`, `plan/*` and `handoff/*`); (4) a synthetic source text with a new `Path(plan_run) / "cards"` line that the scan function (written as a function of the source text, not only of the files) reports; (5) a new file joined under `handoff/`, `Path(plan_run) / "handoff" / "other.md"`, which the scan reports (M2); (6) the same join made through an alias name (`base = Path(plan_run)`, then `base / "handoff" / "other.md"`), which the scan reports (M2). Passing cases (M2): the two-step `state.py` chain (`base = Path(planning_run_dir)`, then `base / "clickup" / "return-contract.yaml"`) gives exactly the table's entry, and an unrelated `folder / ".git"` in another function is not reported.

Acceptance criteria:
T2.AC1: On the real ref of Task 1 and the real driver the new checks return no problem and the behaviour test passes; each of the six failing cases returns a non-empty problem list and each passing case returns none (M2) (they are entries of a dict of breaks run by a parametrized test, as `READ_SECTION_BREAKS` is).
T2.AC2: `check_read_section` still returns no problem on the real ref and its five existing failing cases still fail by name.
T2.AC3: Dependents kept working: `tests/skills/iteration_clickup/test_texts_verbs.py` (the existing feature-file test) and `tests/skills/iteration_clickup/test_inputs_contract.py::test_the_contract_flags_every_key_and_names_the_keys_i1_does_not_write` still pass.
T2.AC4: `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_inputs_contract.py -q` passes, and `uvx ruff@0.15.20 check` and `uvx ruff@0.15.20 format --check` on the file are clean. Show once that the pin can fail on the real files: with the Edit tool change "S3 text worker" in the ref to "S3 worker", run the test and see it fail, then undo it with the Edit tool; `sha256sum` of the ref before the edit and after the undo are saved to `./artifacts/t2-sha-before.txt` and `./artifacts/t2-sha-after.txt` and are equal.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1d.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-2.md`, section 5. Verify each cited line against the file before editing it: the verification's line numbers for `refs/return-contract.md` (151 to 156, 170 to 183) do not exist in the 127-line file; the real places are lines 50 and 52 and the blocks `handoff/features/*.md`, `cards/*`, `plan/*` and `handoff/*` (found by heading, not by line number).
- The driver is the truth: nothing under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` is edited, and neither is the planning skill (`src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, or the history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md`, the new audit and the new result file.
- No size number is a limit anywhere: a count may appear only as a measured fact, and a closed list is compared by name. No em dash or en dash; plain English.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Both design copies stay byte-identical to each other (the tracked `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` and the untracked copy in the planning worktree); the public page `docs/designs/sc-iteration-clickup.md` differs from them on purpose (names left out) and receives the same text edits.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`).
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 9). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the project's pinned ruff (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 8 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only, with `sha256sum` before and after.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md`.
- The plan review of C-1c fell back to one reviewer (finding M-5); the result file records that (Task 9). This plan's own review runs with full reviewers.
Start sha: b713a7d924f7d211ef55f18e3ce9ac196ee24ae7
Diff against the start snapshot: diff --git a/tests/skills/iteration_clickup/test_inputs_contract.py b/tests/skills/iteration_clickup/test_inputs_contract.py
index bc6fcdc9d..9a5690dc8 100644
--- a/tests/skills/iteration_clickup/test_inputs_contract.py
+++ b/tests/skills/iteration_clickup/test_inputs_contract.py
@@ -5,6 +5,7 @@ increment is replayed offline in a child process (also in a temporary folder) an
 the same module. Nothing reads the real home folder, a real state folder, a planning run of the person or the network.
 """
 
+import ast
 import builtins
 import hashlib
 import json
@@ -19,11 +20,12 @@ import pytest
 
 from . import planrun
 from .idrules import problems
-from .loader import REPO, load_lib
+from .loader import REPO, SCRIPTS, load_iterclick, load_lib
 from .planrun import RealRunUnavailable, build_planning_run, edit_json
 
 inputs = load_lib("inputs")
 texts = load_lib("texts")
+iterclick = load_iterclick()
 
 PLAN_SKILL = REPO / "src/superclaude/skills/sc-iteration-plan-protocol"
 
@@ -535,6 +537,266 @@ def test_the_read_section_check_fails_on(name):
     assert check_read_section(broken, inputs.READ_CONTRACT) != []
 
 
+# ----------------------------------------------- the ref against the rest of the driver, not only against inputs.py
+# ``READ_CONTRACT`` says what ``inputs.py`` looks up. The driver also hands planning-run files on (the S3 text worker is
+# given each ``handoff/features/<feature id>.md`` that exists), so the ref must say so, and a new use of a planning-run
+# path in the scripts must be described in the ref before this table lets it through.
+DRIVER_USES = {"handoff/features/*.md": "S3 text worker"}
+TMP_CLAUSE_BLOCKS = ("cards/*", "plan/*", "handoff/*")
+FOLDER_NAMES = (
+    "plan_run",
+    "planning_run_dir",
+)  # the names the scripts give the planning run folder
+DRIVER_PLAN_RUN_PATHS = {
+    ("iterclick.py", "handoff/features/*"),
+    ("state.py", "clickup/return-contract.yaml"),
+}
+
+
+def _block_texts(section):
+    """File name -> the whole text of its ``###`` block (the bullets and the prose under them)."""
+    blocks = {}
+    for part in re.split(r"(?m)^### ", section)[1:]:
+        heading, _, rest = part.partition("\n")
+        blocks[heading.strip().strip("`")] = rest
+    return blocks
+
+
+def check_driver_uses(text):
+    """Problems of the ref's blocks for the files the driver itself uses: the block must name the use and must not say
+    the files are never read."""
+    section = _read_section(text)
+    if section is None:
+        return [f"no section {READ_SECTION!r}"]
+    blocks = _block_texts(section)
+    found = []
+    for name, words in DRIVER_USES.items():
+        block = blocks.get(name)
+        if block is None:
+            found.append(f"{name}: no block")
+            continue
+        if words not in block:
+            found.append(
+                f"{name}: the block does not name the driver's use ({words!r})"
+            )
+        if re.search(r"never reads?\b", block):
+            found.append(f"{name}: the block says the files are never read")
+    return found
+
+
+def check_tmp_clause(text):
+    """Problems of the ref's blocks that must say a file starting ``.tmp-`` is left out of the plan hash."""
+    section = _read_section(text)
+    if section is None:
+        return [f"no section {READ_SECTION!r}"]
+    blocks = _block_texts(section)
+    return [
+        f"{name}: the block does not say a .tmp- file is left out of the plan hash"
+        for name in TMP_CLAUSE_BLOCKS
+        if ".tmp-" not in blocks.get(name, "")
+    ]
+
+
+def plan_run_chains(source):
+    """The paths that one Python source builds from the planning run folder, each as its longest chain of joined names.
+
+    A scope is one function (the module's own statements are one more). A name is followed only inside the scope that
+    assigns it from the folder name or from a join on a followed name. A non-constant part of a join (an f-string) is
+    written ``*``. A use that joins nothing is not a path; a chain that is the start of a longer one in the same scope
+    is dropped."""
+    tree = ast.parse(source)
+
+    def chain(node, followed):
+        if isinstance(node, ast.Name):
+            return [] if node.id in FOLDER_NAMES else followed.get(node.id)
+        if (
+            isinstance(node, ast.Call)
+            and isinstance(node.func, ast.Name)
+            and node.func.id == "Path"
+            and len(node.args) == 1
+        ):
+            return chain(node.args[0], followed)
+        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
+            left = chain(node.left, followed)
+            if left is None:
+                return None
+            right = node.right
+            is_text = isinstance(right, ast.Constant) and isinstance(right.value, str)
+            return left + [right.value if is_text else "*"]
+        return None
+
+    scopes = [
+        n
+        for n in ast.walk(tree)
+        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
+    ]
+    module = ast.Module(
+        body=[
+            s
+            for s in tree.body
+            if not isinstance(s, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
+        ],
+        type_ignores=[],
+    )
+    found = set()
+    for scope in [module, *scopes]:
+        followed, seen = {}, []
+        nodes = sorted(
+            ast.walk(scope),
+            key=lambda n: (getattr(n, "lineno", 0), getattr(n, "col_offset", 0)),
+        )
+        for node in nodes:
+            if isinstance(node, ast.Assign) and len(node.targets) == 1:
+                target = node.targets[0]
+                parts = chain(node.value, followed)
+                if isinstance(target, ast.Name) and parts is not None:
+                    followed[target.id] = parts
+                    seen.append(parts)
+            elif isinstance(node, ast.BinOp):
+                parts = chain(node, followed)
+                if parts:
+                    seen.append(parts)
+        for parts in seen:
+            if parts and not any(
+                other != parts and other[: len(parts)] == parts for other in seen
+            ):
+                found.add("/".join(parts))
+    return found
+
+
+def driver_plan_run_paths():
+    """The (file name, chain) pairs of every script of the skill but ``lib/inputs.py``."""
+    pairs = set()
+    for path in sorted(SCRIPTS.rglob("*.py")):
+        if path.name == "inputs.py":
+            continue
+        for found in plan_run_chains(path.read_text(encoding="utf-8")):
+            pairs.add((path.name, found))
+    return pairs
+
+
+def check_driver_plan_run_paths(pairs):
+    """Problems of a set of (file name, chain) pairs against ``DRIVER_PLAN_RUN_PATHS``."""
+    found = [
+        f"{name}: a new use of the planning run folder, {chain!r}; describe it in refs/return-contract.md "
+        "and add it to DRIVER_PLAN_RUN_PATHS"
+        for name, chain in sorted(pairs - DRIVER_PLAN_RUN_PATHS)
+    ]
+    found += [
+        f"{name}: {chain!r} is in DRIVER_PLAN_RUN_PATHS and no longer found"
+        for name, chain in sorted(DRIVER_PLAN_RUN_PATHS - pairs)
+    ]
+    return found
+
+
+DRIVER_USE_BREAKS = {
+    "the S3 text worker is not named": lambda t: t.replace(
+        "S3 text worker", "S3 worker"
+    ),
+    "the block says the code never reads them": lambda t: t.replace(
+        "`inputs.py` does not look the feature files up.", "the code never reads them."
+    ),
+}
+TMP_CLAUSE_BREAKS = {
+    "the .tmp- clause is gone from the plan block": lambda t: re.sub(
+        r"(### `plan/\*`.*?)A file whose name starts `\.tmp-`[^\n]*\n",
+        r"\1",
+        t,
+        count=1,
+        flags=re.S,
+    ),
+}
+SCAN_FAILING = {
+    "a new top folder": 'x = Path(plan_run) / "cards"\n',
+    "a new file under handoff": 'x = Path(plan_run) / "handoff" / "other.md"\n',
+    "the same join through a name": (
+        "def f(plan_run):\n"
+        "    base = Path(plan_run)\n"
+        '    return base / "handoff" / "other.md"\n'
+    ),
+}
+SCAN_PASSING = {
+    "the two-step chain of state.py": (
+        (
+            "def write(planning_run_dir):\n"
+            "    base = Path(planning_run_dir)\n"
+            '    folder = base / "clickup"\n'
+            "    folder.mkdir(exist_ok=True)\n"
+            '    return folder / "return-contract.yaml"\n'
+        ),
+        {"clickup/return-contract.yaml"},
+    ),
+    "an unrelated name in another function": (
+        (
+            "def find(real):\n"
+            "    for folder in (real, *real.parents):\n"
+            '        if (folder / ".git").exists():\n'
+            "            return folder\n"
+        ),
+        set(),
+    ),
+    "a use that joins nothing": ("ok = Path(plan_run).is_dir()\n", set()),
+}
+
+
+def test_the_ref_names_how_the_driver_uses_the_files_inputs_py_does_not_read():
+    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
+    assert check_driver_uses(text) == []
+    assert check_tmp_clause(text) == []
+
+
+@pytest.mark.parametrize("name", sorted(DRIVER_USE_BREAKS))
+def test_the_driver_use_check_fails_on(name):
+    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
+    broken = DRIVER_USE_BREAKS[name](text)
+    assert broken != text
+    assert check_driver_uses(broken) != []
+
+
+@pytest.mark.parametrize("name", sorted(TMP_CLAUSE_BREAKS))
+def test_the_tmp_clause_check_fails_on(name):
+    text = RETURN_CONTRACT_REF.read_text(encoding="utf-8")
+    broken = TMP_CLAUSE_BREAKS[name](text)
+    assert broken != text
+    assert check_tmp_clause(broken) != []
+
+
+def test_the_driver_hands_each_existing_feature_file_to_the_text_worker(tmp_path):
+    features = tmp_path / "handoff" / "features"
+    features.mkdir(parents=True)
+    (features / "alpha.md").write_text("BUILT-START\ntext\nBUILT-END\n")
+    facts = {"flags": {"plan_run": str(tmp_path)}}
+    desired = {
+        "items": [
+            {"key": ["feature", "alpha"]},
+            {"key": ["feature", "beta"]},
+            {"key": ["task", "t-1"]},
+        ]
+    }
+    found, omitted = iterclick._feature_files(facts, desired)
+    assert found == [str(features / "alpha.md")]
+    assert omitted == [
+        "beta"
+    ]  # no file is the usual case and no error; a task item is not a feature
+
+
+def test_the_scripts_join_a_path_to_the_planning_run_only_where_the_table_says():
+    assert check_driver_plan_run_paths(driver_plan_run_paths()) == []
+
+
+@pytest.mark.parametrize("name", sorted(SCAN_FAILING))
+def test_the_scan_reports(name):
+    pairs = {("x.py", chain) for chain in plan_run_chains(SCAN_FAILING[name])}
+    assert pairs
+    assert check_driver_plan_run_paths(pairs | DRIVER_PLAN_RUN_PATHS) != []
+
+
+@pytest.mark.parametrize("name", sorted(SCAN_PASSING))
+def test_the_scan_finds_exactly(name):
+    source, expected = SCAN_PASSING[name]
+    assert plan_run_chains(source) == expected
+
+
 def test_the_module_opens_only_the_files_the_contract_names_and_changes_nothing(
     tmp_path, monkeypatch
 ):
diff --git a/.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-175025/artifacts/t2-sha-before.txt b/.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-175025/artifacts/t2-sha-before.txt
new file mode 100644
index 000000000..a5b5fd9cd
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-175025/artifacts/t2-sha-before.txt
@@ -0,0 +1 @@
+454808634ac8600b783cd9b446c0adf8bde45e19d7d3c3623e63ed9afaa3ac1a  src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
diff --git a/.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-175025/artifacts/t2-sha-after.txt b/.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-175025/artifacts/t2-sha-after.txt
new file mode 100644
index 000000000..a5b5fd9cd
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-175025/artifacts/t2-sha-after.txt
@@ -0,0 +1 @@
+454808634ac8600b783cd9b446c0adf8bde45e19d7d3c3623e63ed9afaa3ac1a  src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
diff --git a/.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-175025/artifacts/t2-temporary-edit-run.txt b/.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-175025/artifacts/t2-temporary-edit-run.txt
new file mode 100644
index 000000000..fd479d396
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-175025/artifacts/t2-temporary-edit-run.txt
@@ -0,0 +1,8 @@
+_____ test_the_driver_use_check_fails_on[the S3 text worker is not named] ______
+tests/skills/iteration_clickup/test_inputs_contract.py:752: in test_the_driver_use_check_fails_on
+    assert broken != text
+E   AssertionError: assert '# S9 and the result block\n\nRead at S9, and at every stop of a `--plan-run` start.\n\n## After each verb\n\n- Read t...\n- not read: none\n\nA file whose name starts `.tmp-` is left out of the plan hash (`_files_under` in `inputs.py`).\n' != '# S9 and the result block\n\nRead at S9, and at every stop of a `--plan-run` start.\n\n## After each verb\n\n- Read t...\n- not read: none\n\nA file whose name starts `.tmp-` is left out of the plan hash (`_files_under` in `inputs.py`).\n'
+=========================== short test summary info ============================
+FAILED tests/skills/iteration_clickup/test_inputs_contract.py::test_the_ref_names_how_the_driver_uses_the_files_inputs_py_does_not_read
+FAILED tests/skills/iteration_clickup/test_inputs_contract.py::test_the_driver_use_check_fails_on[the S3 text worker is not named]
+================== 2 failed, 2 passed, 97 deselected in 1.00s ==================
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
