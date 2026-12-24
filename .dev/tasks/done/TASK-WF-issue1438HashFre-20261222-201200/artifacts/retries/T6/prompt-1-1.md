4f6c92b2ef160f90b50bade46b5816d8e37d1963
Review one task for spec compliance.

Task brief: ## Task 6: Build the freeze and verify module

Depends on: Task 5

Create `src/superclaude/cli/review/grader_eval/freeze.py`. `freeze` writes `tests/review/grader_eval/freeze.json` with a study id and these groups: cases (the sha256 of `cases.json` and of each rendered batch prompt); scorers (the sha256 of every `grader_eval/*.py` file, `src/superclaude/cli/review/grader.py`, `stoprule.py`, `refs/rubric.md`, `refs/canaries.json`, `analysis-plan.md`, the decide modules `stats.py`, `calls.py`, `evidence.py` and `runner_supervisor.py`); arms (the sha256 of `arms.json` and of the tier file); and an environment group (the git head, the Python version, the `uv.lock` digest and the digests of `process.py`, `runner_env.py` and `runner_judge.py`) that is recorded and reported and never gates. The root hash is built with `sha256_json` from `src/superclaude/cli/review/panel.py` over the three gated groups only, and is stored in `freeze.json`. The full `verify` recomputes the cases, scorers and arms groups and names the first group and item that differs; it prints an environment difference as a report line and never fails on it. `run` reads its freeze root from the stored `freeze.json` and never recomputes it. A CI variant checks only the stored hashes of `cases.json`, `arms.json` and `analysis-plan.md` and that every result row's freeze root equals the stored root; it regenerates no prompt and hashes no scorer source, so later edits to `stoprule.py` by others do not break unrelated builds. `freeze` refuses when `results.jsonl` already holds a scored row of the same study id; a new study id starts new storage and keeps the old files.

Covers: REQ-1438001

Acceptance criteria:
T6.AC1: Tests in `tests/review/test_grader_evaluation.py` tamper with each gated group in turn (a case, an arm, a scorer file including `evidence.py`, the analysis plan, the tier file) and show that the full `verify` fails naming that group, that the CI variant fails only for the cases file, the arms file, the analysis plan or a row's freeze root, and that `freeze` is refused when a scored row of the same study exists.
T6.AC2: A test changes the git head (a commit that changes no gated input) and shows that `verify` reports the new head without failing and that a resumed stage raises no freeze-root error; a second study id starts new storage and leaves the first study's files unchanged.
T6.AC3: The root hash is the same for two runs over the same inputs and changes when any gated item changes.
T6.AC4: The committed `freeze.json` is not written yet (Task 9 writes it); the module and its tests pass with `uv run pytest tests/review/test_grader_evaluation.py -v`.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: 4f6c92b2ef160f90b50bade46b5816d8e37d1963
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t6-test.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t6-test.log
new file mode 100644
index 000000000..5a787102f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t6-test.log
@@ -0,0 +1,12 @@
+== freeze.json present:
+analysis-plan.md
+arms.json
+cases.json
+== decide status
+== format and lint
+6 files already formatted
+All checks passed!
+== tests
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+======================== 252 passed, 1 warning in 5.32s ========================
diff --git a/src/superclaude/cli/review/grader_eval/freeze.py b/src/superclaude/cli/review/grader_eval/freeze.py
new file mode 100644
index 000000000..b14f78a2c
--- /dev/null
+++ b/src/superclaude/cli/review/grader_eval/freeze.py
@@ -0,0 +1,276 @@
+"""Freeze and verify of the grader evaluation (issue 1438).
+
+Cases, scorers and arms are hashed before any scored call. The root hash covers those three
+groups only. The environment (git head, Python, `uv.lock`, the launcher files) is recorded and
+reported, and never gates: a commit that changes no gated input must not stop a stage.
+
+- `freeze` writes `freeze.json` and refuses when the study already has a scored result row.
+- `verify` recomputes the three gated groups and names the first group and item that differs.
+- `verify_ci` checks only the stored hashes of the case file, the arms file and the analysis
+  plan, and that every result row carries the stored root; it regenerates no prompt and hashes
+  no scorer source.
+- `stored_root` is what a run reads; a run never recomputes the root.
+
+The first study keeps its files in `tests/review/grader_eval/`; a later study id uses its own
+folder `studies/<study id>/` and leaves the earlier files unchanged.
+"""
+
+from __future__ import annotations
+
+import hashlib
+import json
+import subprocess
+import sys
+from collections.abc import Callable, Mapping
+from dataclasses import dataclass
+from datetime import datetime, timezone
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.review.grader_eval import arms as arms_mod
+from superclaude.cli.review.grader_eval import batches
+from superclaude.cli.review.panel import sha256_json
+
+SCHEMA = "grader-eval-freeze/1"
+FIRST_STUDY = arms_mod.STUDY_ID
+GATED = ("cases", "scorers", "arms")
+ROW_STUDY = "study"
+ROW_SCORED = "scored"
+ROW_ROOT = "freeze_root"
+
+_EVAL = "tests/review/grader_eval"
+_DECIDE = "src/superclaude/cli/review/decide/eval"
+_SKILL = "src/superclaude/skills/sc-spec-panel-stoprule-protocol"
+CASES_FILE = f"{_EVAL}/cases.json"
+ARMS_FILE = f"{_EVAL}/arms.json"
+PLAN_FILE = f"{_EVAL}/analysis-plan.md"
+TIERS_FILE = "src/superclaude/cli/review/data/review-tiers.default.json"
+SCORER_GLOB = "src/superclaude/cli/review/grader_eval/*.py"
+SCORER_FILES = (
+    "src/superclaude/cli/review/grader.py",
+    f"{_SKILL}/scripts/stoprule.py",
+    f"{_SKILL}/refs/rubric.md",
+    f"{_SKILL}/refs/canaries.json",
+    PLAN_FILE,
+    f"{_DECIDE}/stats.py",
+    f"{_DECIDE}/calls.py",
+    f"{_DECIDE}/evidence.py",
+    f"{_DECIDE}/runner_supervisor.py",
+)
+ENV_FILES = (
+    "src/superclaude/cli/pipeline/process.py",
+    f"{_DECIDE}/runner_env.py",
+    f"{_DECIDE}/runner_judge.py",
+)
+CI_FILES = (CASES_FILE, ARMS_FILE, PLAN_FILE)
+
+
+class FreezeError(Exception):
+    """A freeze or verify step was refused."""
+
+
+class FreezeMismatch(FreezeError):
+    """A gated input differs from the stored freeze; `group` and `item` name the first difference."""
+
+    def __init__(self, group: str, item: str):
+        super().__init__(f"{group}: {item} differs from the freeze")
+        self.group = group
+        self.item = item
+
+
+@dataclass(frozen=True)
+class Layout:
+    """Where the study files live. `head` replaces `git rev-parse HEAD` (tests)."""
+
+    repo: Path = batches.REPO
+    head: Callable[[], str] | None = None
+
+    @property
+    def eval_dir(self) -> Path:
+        return self.repo / _EVAL
+
+    def path(self, rel: str) -> Path:
+        return self.repo / rel
+
+
+def sha256_file(path: Path) -> str:
+    return hashlib.sha256(path.read_bytes()).hexdigest()
+
+
+def storage_dir(layout: Layout, study_id: str) -> Path:
+    base = layout.eval_dir
+    return base if study_id == FIRST_STUDY else base / "studies" / study_id
+
+
+def study_id_of(layout: Layout) -> str:
+    return json.loads(layout.path(ARMS_FILE).read_text(encoding="utf-8"))["study_id"]
+
+
+def read_rows(layout: Layout, study_id: str) -> list[dict[str, Any]]:
+    path = storage_dir(layout, study_id) / "results.jsonl"
+    if not path.exists():
+        return []
+    return [
+        json.loads(line)
+        for line in path.read_text(encoding="utf-8").splitlines()
+        if line.strip()
+    ]
+
+
+def has_scored_rows(layout: Layout, study_id: str) -> bool:
+    return any(
+        r.get(ROW_SCORED) is True and r.get(ROW_STUDY) == study_id
+        for r in read_rows(layout, study_id)
+    )
+
+
+def scorer_paths(layout: Layout) -> list[str]:
+    found = sorted(
+        p.relative_to(layout.repo).as_posix()
+        for p in layout.repo.glob(SCORER_GLOB)
+        if p.is_file()
+    )
+    return sorted(set(found) | set(SCORER_FILES))
+
+
+def _hash_all(layout: Layout, rels) -> dict[str, str]:
+    out = {}
+    for rel in rels:
+        path = layout.path(rel)
+        if not path.is_file():
+            raise FreezeError(f"gated input missing: {rel}")
+        out[rel] = sha256_file(path)
+    return out
+
+
+def compute_groups(layout: Layout) -> dict[str, dict[str, str]]:
+    """The three gated groups: item name to sha256."""
+    cases_path = layout.path(CASES_FILE)
+    data = batches.load_cases(cases_path)
+    prompts = batches.rendered_prompts(data)
+    cases = _hash_all(layout, [CASES_FILE])
+    for batch_id, text in sorted(prompts.items()):
+        cases[f"prompt:{batch_id}"] = hashlib.sha256(text.encode("utf-8")).hexdigest()
+    return {
+        "cases": cases,
+        "scorers": _hash_all(layout, scorer_paths(layout)),
+        "arms": _hash_all(layout, [ARMS_FILE, TIERS_FILE]),
+    }
+
+
+def root_hash(groups: Mapping[str, Any]) -> str:
+    """`sha256_json` over the three gated groups only."""
+    return sha256_json({g: groups[g] for g in GATED})
+
+
+def environment(layout: Layout) -> dict[str, Any]:
+    """Recorded and reported, never gating."""
+    if layout.head is not None:
+        head = layout.head()
+    else:
+        try:
+            head = subprocess.run(
+                ["git", "rev-parse", "HEAD"],
+                cwd=layout.repo,
+                capture_output=True,
+                text=True,
+                check=True,
+            ).stdout.strip()
+        except (OSError, subprocess.CalledProcessError):
+            head = "unknown"
+    lock = layout.path("uv.lock")
+    env = {
+        "git_head": head,
+        "python": sys.version.split()[0],
+        "uv_lock": sha256_file(lock) if lock.is_file() else None,
+    }
+    for rel in ENV_FILES:
+        path = layout.path(rel)
+        env[rel] = sha256_file(path) if path.is_file() else None
+    return env
+
+
+def load_freeze(layout: Layout, study_id: str) -> dict[str, Any]:
+    path = storage_dir(layout, study_id) / "freeze.json"
+    if not path.is_file():
+        raise FreezeError(f"no freeze.json for study {study_id}; run freeze first")
+    data = json.loads(path.read_text(encoding="utf-8"))
+    if data.get("schema") != SCHEMA:
+        raise FreezeError(f"{path}: schema must be {SCHEMA}")
+    return data
+
+
+def stored_root(layout: Layout, study_id: str) -> str:
+    """The freeze root a run reads. It is never recomputed."""
+    return load_freeze(layout, study_id)["root"]
+
+
+def freeze(
+    layout: Layout = Layout(), study_id: str | None = None, now: str | None = None
+) -> dict[str, Any]:
+    """Write `freeze.json` for the study; refused when the study has a scored row."""
+    study = study_id or study_id_of(layout)
+    if has_scored_rows(layout, study):
+        raise FreezeError(
+            f"study {study} has a scored row: a change after the first scored call is a rerun; "
+            "start a new study id"
+        )
+    groups = compute_groups(layout)
+    doc = {
+        "schema": SCHEMA,
+        "study_id": study,
+        "frozen_at": now or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
+        "root": root_hash(groups),
+        **groups,
+        "environment": environment(layout),
+    }
+    out = storage_dir(layout, study)
+    out.mkdir(parents=True, exist_ok=True)
+    (out / "freeze.json").write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
+    return doc
+
+
+def verify(layout: Layout = Layout(), study_id: str | None = None) -> dict[str, Any]:
+    """Recompute the three gated groups. Raises `FreezeMismatch` naming the first group and item
+    that differs; environment differences are returned as report lines and never fail."""
+    study = study_id or study_id_of(layout)
+    stored = load_freeze(layout, study)
+    current = compute_groups(layout)
+    for group in GATED:
+        old, new = stored[group], current[group]
+        for item in sorted(set(old) | set(new)):
+            if old.get(item) != new.get(item):
+                raise FreezeMismatch(group, item)
+    if root_hash(current) != stored["root"]:
+        raise FreezeMismatch("root", "root hash")
+    lines = []
+    now = environment(layout)
+    for key in sorted(set(stored["environment"]) | set(now)):
+        if stored["environment"].get(key) != now.get(key):
+            lines.append(
+                f"environment: {key} changed from {stored['environment'].get(key)} to {now.get(key)}"
+            )
+    return {"ok": True, "root": stored["root"], "environment": lines}
+
+
+def verify_ci(layout: Layout = Layout(), study_id: str | None = None) -> dict[str, Any]:
+    """The CI check: stored hashes of the case file, the arms file and the analysis plan, and the
+    freeze root of every result row. No prompt is rendered and no scorer source is hashed."""
+    study = study_id or study_id_of(layout)
+    stored = load_freeze(layout, study)
+    flat = {**stored["cases"], **stored["scorers"], **stored["arms"]}
+    for rel in CI_FILES:
+        path = layout.path(rel)
+        if not path.is_file() or sha256_file(path) != flat.get(rel):
+            group = (
+                "cases"
+                if rel == CASES_FILE
+                else "arms"
+                if rel == ARMS_FILE
+                else "scorers"
+            )
+            raise FreezeMismatch(group, rel)
+    for n, row in enumerate(read_rows(layout, study), start=1):
+        if row.get(ROW_ROOT) != stored["root"]:
+            raise FreezeMismatch("results", f"row {n} freeze root")
+    return {"ok": True, "root": stored["root"]}
diff --git a/tests/review/test_grader_evaluation.py b/tests/review/test_grader_evaluation.py
index cc2e0f9d8..d0af93108 100644
--- a/tests/review/test_grader_evaluation.py
+++ b/tests/review/test_grader_evaluation.py
@@ -6,6 +6,7 @@ Later tasks add the batch, arm, scoring, freeze and runner tests to this file.
 import copy
 import json
 import re
+import shutil
 from pathlib import Path
 
 import pytest
@@ -13,6 +14,7 @@ import pytest
 from superclaude.cli.review.decide.eval import stats as decide_stats
 from superclaude.cli.review.grader_eval import arms as ge_arms
 from superclaude.cli.review.grader_eval import batches as ge_batches
+from superclaude.cli.review.grader_eval import freeze as ge_freeze
 from superclaude.cli.review.grader_eval import scoring as ge_scoring
 
 EVAL_DIR = Path(__file__).resolve().parent / "grader_eval"
@@ -465,3 +467,162 @@ def test_best_passing_order_is_consistency_seats_tokens_seconds_id():
     ]
     order = [r["arm_id"] for r in ge_scoring.best_passing(rows)]
     assert order == ["d", "c", "a", "b", "z"]
+
+
+# ---------------------------------------------------------------- freeze (Task 6)
+
+DECIDE_EVIDENCE = "src/superclaude/cli/review/decide/eval/evidence.py"
+GRADER = "src/superclaude/cli/review/grader.py"
+
+
+def _mirror(tmp_path, head="a" * 40):
+    """A copy of every file the freeze reads, so a test can edit one without touching the repo."""
+    real = ge_freeze.Layout()
+    rels = (
+        set(ge_freeze.scorer_paths(real))
+        | {ge_freeze.CASES_FILE, ge_freeze.ARMS_FILE, ge_freeze.TIERS_FILE}
+        | set(ge_freeze.ENV_FILES)
+    )
+    for rel in rels:
+        dest = tmp_path / rel
+        dest.parent.mkdir(parents=True, exist_ok=True)
+        shutil.copy(real.path(rel), dest)
+    return ge_freeze.Layout(repo=tmp_path, head=lambda: head)
+
+
+def _touch(layout, rel):
+    with layout.path(rel).open("a", encoding="utf-8") as fh:
+        fh.write("\n \n")
+
+
+def _write_row(layout, study, **over):
+    row = {"study": study, "scored": False, "freeze_root": "x", **over}
+    folder = ge_freeze.storage_dir(layout, study)
+    folder.mkdir(parents=True, exist_ok=True)
+    with (folder / "results.jsonl").open("a", encoding="utf-8") as fh:
+        fh.write(json.dumps(row) + "\n")
+
+
+GATED_TARGETS = [
+    (ge_freeze.CASES_FILE, "cases"),
+    (ge_freeze.ARMS_FILE, "arms"),
+    (ge_freeze.TIERS_FILE, "arms"),
+    (ge_freeze.PLAN_FILE, "scorers"),
+    (DECIDE_EVIDENCE, "scorers"),
+    (GRADER, "scorers"),
+    ("src/superclaude/cli/review/grader_eval/arms.py", "scorers"),
+]
+
+
+@pytest.fixture
+def frozen(tmp_path):
+    layout = _mirror(tmp_path)
+    doc = ge_freeze.freeze(layout, now="2026-12-23T00:00:00Z")
+    return layout, doc
+
+
+def test_freeze_records_the_three_gated_groups_and_the_environment(frozen):
+    layout, doc = frozen
+    study = ge_freeze.study_id_of(layout)
+    assert doc["study_id"] == study == "grader-eval-1438-1"
+    assert {"cases", "scorers", "arms", "environment", "root", "frozen_at"} <= set(doc)
+    assert ge_freeze.CASES_FILE in doc["cases"]
+    assert any(k.startswith("prompt:B") for k in doc["cases"])
+    assert DECIDE_EVIDENCE in doc["scorers"] and ge_freeze.PLAN_FILE in doc["scorers"]
+    assert ge_freeze.TIERS_FILE in doc["arms"]
+    assert doc["environment"]["git_head"] == "a" * 40
+    assert ge_freeze.stored_root(layout, study) == doc["root"]
+    assert ge_freeze.verify(layout)["ok"] is True
+
+
+@pytest.mark.parametrize("rel,group", GATED_TARGETS)
+def test_full_verify_names_the_group_and_item_that_differ(frozen, rel, group):
+    layout, _ = frozen
+    _touch(layout, rel)
+    with pytest.raises(ge_freeze.FreezeMismatch) as err:
+        ge_freeze.verify(layout)
+    assert err.value.group == group and err.value.item == rel
+
+
+@pytest.mark.parametrize(
+    "rel,fails",
+    [
+        (ge_freeze.CASES_FILE, True),
+        (ge_freeze.ARMS_FILE, True),
+        (ge_freeze.PLAN_FILE, True),
+        (ge_freeze.TIERS_FILE, False),
+        (DECIDE_EVIDENCE, False),
+        (GRADER, False),
+    ],
+)
+def test_ci_variant_fails_only_for_cases_arms_plan_or_a_row_root(frozen, rel, fails):
+    layout, _ = frozen
+    _touch(layout, rel)
+    if fails:
+        with pytest.raises(ge_freeze.FreezeMismatch):
+            ge_freeze.verify_ci(layout)
+    else:
+        assert ge_freeze.verify_ci(layout)["ok"] is True
+
+
+def test_ci_variant_renders_no_prompt_and_checks_row_roots(frozen, monkeypatch):
+    layout, doc = frozen
+    study = doc["study_id"]
+    monkeypatch.setattr(ge_batches, "rendered_prompts", lambda *_: 1 / 0)
+    _write_row(layout, study, freeze_root=doc["root"])
+    assert ge_freeze.verify_ci(layout)["ok"] is True
+    _write_row(layout, study, freeze_root="not-the-root")
+    with pytest.raises(ge_freeze.FreezeMismatch) as err:
+        ge_freeze.verify_ci(layout)
+    assert err.value.group == "results"
+
+
+def test_freeze_is_refused_when_a_scored_row_of_the_study_exists(frozen):
+    layout, doc = frozen
+    study = doc["study_id"]
+    _write_row(layout, study, scored=False)
+    ge_freeze.freeze(layout)
+    _write_row(layout, study, scored=True, freeze_root=doc["root"])
+    with pytest.raises(ge_freeze.FreezeError, match="scored row"):
+        ge_freeze.freeze(layout)
+
+
+def test_a_new_head_is_reported_and_never_fails(frozen):
+    layout, doc = frozen
+    moved = ge_freeze.Layout(repo=layout.repo, head=lambda: "b" * 40)
+    out = ge_freeze.verify(moved)
+    assert out["ok"] is True
+    assert any("git_head" in line and "b" * 40 in line for line in out["environment"])
+    assert ge_freeze.stored_root(moved, doc["study_id"]) == doc["root"]
+    assert ge_freeze.verify_ci(moved)["ok"] is True
+
+
+def test_root_is_stable_and_changes_with_any_gated_item(tmp_path):
+    layout = _mirror(tmp_path)
+    one = ge_freeze.freeze(layout, now="2026-12-23T00:00:00Z")["root"]
+    two = ge_freeze.freeze(layout, now="2026-12-24T00:00:00Z")["root"]
+    assert one == two
+    for rel, _ in GATED_TARGETS:
+        mirror = _mirror(tmp_path / "m" / rel.replace("/", "_"))
+        _touch(mirror, rel)
+        assert ge_freeze.root_hash(ge_freeze.compute_groups(mirror)) != one, rel
+
+
+def test_a_second_study_id_starts_new_storage(frozen):
+    layout, doc = frozen
+    first = ge_freeze.storage_dir(layout, doc["study_id"]) / "freeze.json"
+    before = first.read_bytes()
+    arms_path = layout.path(ge_freeze.ARMS_FILE)
+    data = json.loads(arms_path.read_text(encoding="utf-8"))
+    data["study_id"] = "grader-eval-1438-2"
+    arms_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
+    second = ge_freeze.freeze(layout)
+    folder = ge_freeze.storage_dir(layout, "grader-eval-1438-2")
+    assert folder != first.parent and (folder / "freeze.json").is_file()
+    assert second["study_id"] == "grader-eval-1438-2"
+    assert first.read_bytes() == before
+
+
+def test_verify_refuses_a_missing_freeze(tmp_path):
+    with pytest.raises(ge_freeze.FreezeError, match="no freeze.json"):
+        ge_freeze.verify(_mirror(tmp_path))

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
