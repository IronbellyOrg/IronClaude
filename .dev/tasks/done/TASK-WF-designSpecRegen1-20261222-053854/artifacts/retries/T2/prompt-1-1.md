5c5fc2d4e60582b3611ef5971e50672f900301ba
Review one task for spec compliance.

Task brief: ## Task 2: Add the manifest guards G1, G2 and G3 to the manifest test file

Depends on: Task 1

Covers: REQ-1041004

Edit only `tests/review/test_review_manifest.py`. The file already builds stages from `mf.STATES` (lines 48-59 and 84), which cannot notice an edit of the stage tuple, so add three tests that stand on literals. All three pass on today's source.

Add `test_stage_tuple_is_pinned`: `mf.STATES` equals `("frozen", "resolved", "dispatched", "collected", "calibrated", "clustered", "debated", "validated", "published")`, written out literally (`src/superclaude/cli/review/manifest.py:39-49`).

Add `test_default_manifest_shape_is_pinned`: the manifest from `fresh()` has exactly these 15 keys, written out literally: `schema`, `run_id`, `invocation`, `history`, `t2_engine_requested`, `t2_engine_effective`, `frozen`, `input_tree_sha256`, `policy_sha256`, `state`, `stages`, `attempts`, `reviewers_requested`, `reviewers_resolved`, `reviewers_complete` (`manifest.py:121-146`); `schema` is `review-panel-manifest/1`, `state` is `frozen`, `list(stages)` is `["frozen"]`, the `frozen` mapping has exactly the seven names of `FROZEN_FIELDS` written out literally, and `mf.sha256_json(fresh())` equals the literal digest from `./artifacts/base-constants.md`. A comment names where the constant was captured.

Add `test_recorded_shadow_manifests_still_validate` with the 13 directory names below, each read as `.dev/reflect/<name>/panel/manifest.json` from the repository root. Each file must exist, `mf.validate(m)` must return an empty list, and the stage names of the manifest must equal the known stages: `set(m["stages"]) == set(mf.STATES)`, an equality and not a subset check. Use `pytest.skip` only when the folder `.dev/reflect` itself is absent (a source archive or trimmed checkout); a listed file that is missing while the folder exists fails the test. The 13 names, each starting with `pre-TASK-WF-`, are: `detachTheCcsessi-20261102-034618-shadow03`, `addTheSharedCode-20261111-193909-shadow04`, `fixTheScIssueWor-20261104-162205-shadow05`, `authorizedNarrow-20261106-214325-shadow06`, `renameTheScIssue-20261104-174359-shadow07`, `planTheExplicitl-20261110-024937-shadow08`, `implementIronbel-20261104-130647-shadow09`, `implementFrOnb1O-20261023-180618-shadow10`, `implementTheDesi-20261031-182028-shadow11`, `devGuideFenceFix-20261104-204854-shadow12`, `fixIssue412SVeri-20261106-215543-shadow13`, `designOutput-20261111-193642-shadow14`, `analyzeCodegraph-20261111-193557-shadow15`. These are the published shadow manifests that the rule of `scripts/reflect_shadow_exit.py:209-222` selects; the unfinished `shadow02` is not listed.

Acceptance criteria:
- `uv run pytest tests/review/test_review_manifest.py -q` passes and the three new tests are among the passed ones; the third is not skipped in this checkout. The summary line is saved in `./artifacts/t2-manifest-tests.md`.
- The default manifest output, the pinned stage tuple and the 13 recorded manifests are pinned by literals, not by `mf.STATES` or a glob; for each of the 13 the test asserts equality of its stage set with `set(mf.STATES)`, so a published manifest that lost a stage fails the test.
- The literal digest equals the value in `./artifacts/base-constants.md`.
- `manifest.py` is unchanged and no file under `.dev/reflect/` is touched.
- `uv run ruff check tests/review/test_review_manifest.py` is clean.
Global constraints: ## Constraints

- Source files that may change: `src/superclaude/cli/review/findings_v2.py` and `src/superclaude/cli/review/findings.py`. Test files that may change: `tests/review/test_review_findings_v2.py`, `tests/review/test_review_cluster.py`, `tests/review/test_review_verify_citations.py`, `tests/review/test_review_manifest.py`. Plan evidence goes under `./artifacts/` of this package. Nothing else is edited.
- Never edited: `src/superclaude/cli/review/verify_cmd.py`, `src/superclaude/cli/review/cluster.py`, `src/superclaude/cli/review/manifest.py`, the body of `check_citation_file` in `findings.py`, anything under `src/superclaude/cli/review/decide/`, anything under `.claude/` or `.dev/reflect/`, and no new module or fixture file is created.
- Advisory stays the default. `review verify-citations` gets no new option.
- File groups for later separate commits, so no task may edit a file outside its group: group A is `tests/review/test_review_manifest.py`; group B is `findings_v2.py`, `tests/review/test_review_findings_v2.py` and `tests/review/test_review_cluster.py`; group C is `findings.py` and `tests/review/test_review_verify_citations.py`. The default-output pin (Task 9) lives in group C because it shares a test file with the strict tests; the design put it in the first commit, and the pull request body records that move and offers the owner the choice.
- Base constants (digests and expected console bytes) are captured once, on the untouched tree, by Task 1 and only when its green-base condition holds. They are written into tests as literals and are never regenerated from changed code.
- New strict tests reach the exception class as `fnd.CitationCheckError` through the module object inside the test body and never by a module-level import, so a run on the untouched source fails inside each test and the other tests in the file still run.
- Evidence files keep only summary and failure lines of test runs, never a whole verbose log.
- The rebase onto `origin/integration`, the commits, the push and the pull request are outside these tasks: the run's submission steps do them after Task 10, using the file groups above. After the rebase those steps re-run the three pins G1, G2 and T9 on the rebased tip, and re-capture a constant only when a diff of its inputs (`manifest.py`, `verify_cmd.py`, the fixtures) between the capture base and the new base shows an upstream change, naming that commit.
- The allowed-files check of the submission steps runs on the staged set (`git diff --cached --name-only`, which must be non-empty) before each commit, and `git status --porcelain` lists untracked files; a list of unstaged changes alone is never accepted as that check.
Start sha: 5c5fc2d4e60582b3611ef5971e50672f900301ba
Diff against the start snapshot: git diff <start tree> -- tests/review/test_review_manifest.py
diff --git a/tests/review/test_review_manifest.py b/tests/review/test_review_manifest.py
index 921d5898b..1cd0cbc04 100644
--- a/tests/review/test_review_manifest.py
+++ b/tests/review/test_review_manifest.py
@@ -5,6 +5,7 @@ from __future__ import annotations
 import copy
 import hashlib
 import json
+from pathlib import Path
 
 import pytest
 from click.testing import CliRunner
@@ -86,6 +87,99 @@ def test_all_states_are_advanced_in_order_with_none_skipped():
     assert (m["reviewers_requested"], m["reviewers_resolved"]) == (3, 3)
 
 
+# ------------------------------------------------------------ pins that stand on literals (issue 1041)
+# The tests above build their stages from `mf.STATES`, so they cannot notice an edit of the stage tuple.
+
+
+def test_stage_tuple_is_pinned():
+    assert mf.STATES == (
+        "frozen",
+        "resolved",
+        "dispatched",
+        "collected",
+        "calibrated",
+        "clustered",
+        "debated",
+        "validated",
+        "published",
+    )
+
+
+# Captured once on the untouched base (branch head 7efa22639, base gate green) by
+# capture_base_constants.py of the plan package TASK-WF-designSpecRegen1-20261222-053854;
+# never regenerated from edited code.
+DEFAULT_MANIFEST_SHA256 = (
+    "a1722320b365f3adb1f84a45a59f562b542e96526ea1661b32d25610f7333398"
+)
+
+
+def test_default_manifest_shape_is_pinned():
+    m = fresh()
+    assert sorted(m) == sorted(
+        [
+            "schema",
+            "run_id",
+            "invocation",
+            "history",
+            "t2_engine_requested",
+            "t2_engine_effective",
+            "frozen",
+            "input_tree_sha256",
+            "policy_sha256",
+            "state",
+            "stages",
+            "attempts",
+            "reviewers_requested",
+            "reviewers_resolved",
+            "reviewers_complete",
+        ]
+    )
+    assert m["schema"] == "review-panel-manifest/1"
+    assert m["state"] == "frozen"
+    assert list(m["stages"]) == ["frozen"]
+    assert sorted(m["frozen"]) == sorted(
+        [
+            "snapshot_ref",
+            "snapshot_sha256",
+            "input_tree_sha256",
+            "template_sha256",
+            "tiers_sha256",
+            "brief_template_sha256",
+            "schema_ids",
+        ]
+    )
+    assert mf.sha256_json(fresh()) == DEFAULT_MANIFEST_SHA256
+
+
+RECORDED_SHADOW_RUNS = [
+    "detachTheCcsessi-20261102-034618-shadow03",
+    "addTheSharedCode-20261111-193909-shadow04",
+    "fixTheScIssueWor-20261104-162205-shadow05",
+    "authorizedNarrow-20261106-214325-shadow06",
+    "renameTheScIssue-20261104-174359-shadow07",
+    "planTheExplicitl-20261110-024937-shadow08",
+    "implementIronbel-20261104-130647-shadow09",
+    "implementFrOnb1O-20261023-180618-shadow10",
+    "implementTheDesi-20261031-182028-shadow11",
+    "devGuideFenceFix-20261104-204854-shadow12",
+    "fixIssue412SVeri-20261106-215543-shadow13",
+    "designOutput-20261111-193642-shadow14",
+    "analyzeCodegraph-20261111-193557-shadow15",
+]
+
+
+def test_recorded_shadow_manifests_still_validate():
+    reflect = Path(__file__).resolve().parents[2] / ".dev" / "reflect"
+    if not reflect.is_dir():
+        pytest.skip("no .dev/reflect folder (source archive or trimmed checkout)")
+    for name in RECORDED_SHADOW_RUNS:
+        path = reflect / f"pre-TASK-WF-{name}" / "panel" / "manifest.json"
+        assert path.is_file(), f"recorded manifest missing: {path}"
+        m = json.loads(path.read_text())
+        assert mf.validate(m) == [], name
+        assert set(m["stages"]) == set(mf.STATES), name
+
+
 def test_replaying_an_identical_advance_is_a_no_op():
     m = walk(fresh(), "dispatched")
     before = copy.deepcopy(m)

git status --short -- src tests docs:
 M tests/review/test_review_manifest.py

=== new file (evidence): .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/t2-manifest-tests.md
# Task 2 evidence

`uv run pytest tests/review/test_review_manifest.py -q -rs`: `63 passed in 1.97s` (60 before, 3 new); no skip.

The three new tests, run with `-v`:
- `tests/review/test_review_manifest.py::test_stage_tuple_is_pinned PASSED`
- `tests/review/test_review_manifest.py::test_default_manifest_shape_is_pinned PASSED`
- `tests/review/test_review_manifest.py::test_recorded_shadow_manifests_still_validate PASSED` (not skipped: `.dev/reflect` exists in this checkout)

`uv run ruff check tests/review/test_review_manifest.py`: `All checks passed!`; `uv run ruff format --check`: `1 file already formatted`.

The default-manifest digest literal in the test, `a1722320b365f3adb1f84a45a59f562b542e96526ea1661b32d25610f7333398`, equals the value in `./base-constants.md`.

=== for reference, the constants file the test digest must equal: .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/base-constants.md line 11-15 (read it from disk)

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
