e01a4ffc446c86b61d4cf4e182306890d1770bc6
Review one task for spec compliance.

Task brief: ## Task 4: Promote `rebuild` and finish the test split

Depends on: Task 3

Move `rebuild.py` (imports `acquire`, `build_dataset`, `classify_paths`, `table`, `visibility`) into `src/superclaude/cli/estimate/` with the same behaviour and a stub under `.dev/estimation/tools/`. Move `test_build_dataset.py` to `tests/estimate/` (its imports `acquire`, `adapters`, `records`, `build_dataset`, `rebuild`, `table` and the helpers `test_records` and `test_classify_paths` are all in the package or in `tests/estimate/` after this task). The cases of the old `test_classify_paths.py` that call `per_claim` (`per_claim.launch_level`, `chain_row`, `differs`, `generate`, `PerClaimError`) stay in `.dev/estimation/tools/test_per_claim_cases.py` (renamed from `test_classify_paths.py`, which no longer exists under `.dev`), and import their helpers from `tests.estimate` (through the `conftest.py` of Task 2). `per_claim.py`, `findings_figures.py`, `proposal_figures.py`, `scope_check.py` and `backtest_baseline.py` with their tests and templates stay under `.dev/estimation/tools/` as the frozen evidence generators: they write the P0 documents only, and `backtest_baseline.py` imports eleven helpers of `findings_figures.py`, so it is not promoted in this plan (its command is deferred and Task 18 says so).

Acceptance criteria:
- T4.AC1: `uv run pytest tests/estimate -q` and `uv run pytest .dev/estimation/tools -q` both pass, run separately, and `uv run ruff check src/superclaude/cli/estimate tests/estimate` passes.
- T4.AC2: The total test count of `tests/estimate` plus `.dev/estimation/tools` is not lower than the 383 tests recorded at the end of phase P0 (the run prints both counts; skips for absent `local/` and `raw/` data are listed).
- T4.AC3: The `check` modes of `findings_figures.py`, `proposal_figures.py` and `backtest_baseline.py` report 0 problems, `scope_check.py` and `test_scope_check.py` stay unchanged under `.dev/estimation/tools/` (same sha256 as before the task) and `test_scope_check.py` still passes inside the pytest run of that folder, and the SHA-256 values listed in `.dev/estimation/evidence/proposal.md` still equal the files.
- T4.AC4: `grep -rn "from tools" tests/estimate` finds nothing, and `grep -rn "sys.path.insert" src/superclaude/cli/estimate` finds nothing.
Global constraints: ## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named here.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py:878-927`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 18 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change). These two requirements are met in the structure and shown working on fixtures that set the owner values. Under the shipped constants every class is thin (FR-23), so no figure is produced; the evidence does not show projected time growing with complexity for every issue type (the Bug class `complex` has a lower median than the class `medium`, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`). No task may say otherwise.
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders). Every task that changes a file under `src/superclaude/` ends with `make sync-dev`, `make verify-sync` and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, whose hits are checked against the allowed list of the repository `CLAUDE.md`.
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`; never stage `.claude/` contents (only `.claude/settings.json` is tracked). New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed. The folder `.dev/estimation/` is untracked today and its tests and documents are committed with the pull request (everything except `local/`, `shadow/` and `dataset/*/raw/`, which Task 1 sets in `.dev/estimation/.gitignore`; the manifest of the raw pages, `dataset/4af79006e845/raw-manifest.json`, is committed too, and the committed derived records, the snapshot `dataset/4ee616f7a807/` and the non-raw files of `dataset/4af79006e845/`, are not ignored); every test that reads data kept only on this host (`local/`, `raw/`) skips when that data is absent; every check that "nothing changed" compares file hashes or `git status --porcelain`, never `git diff --stat`, which cannot see untracked files.
- A test that pins unchanged text pins literals written in the test, never the text of an earlier commit (`git show HEAD:` is green only until the commit).
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges and nothing goes to `master` or `integration`; `SuperClaude-Org/SuperClaude_Framework` is never touched; the Orca link flags `--issue` and `--pr` are never passed for this repository. The pull request is opened later by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. `.dev/tasks/` is always staged (`git add .dev/tasks`); no task commits.
Start sha: e01a4ffc446c86b61d4cf4e182306890d1770bc6
Diff against the start snapshot: diff --git a/.dev/estimation/tools/rebuild.py b/.dev/estimation/tools/rebuild.py
index 35e229052..9d0f35aea 100644
--- a/.dev/estimation/tools/rebuild.py
+++ b/.dev/estimation/tools/rebuild.py
@@ -1,101 +1,14 @@
-"""Rebuild a finished snapshot with the draft subsystem registry so every record carries ``subsystems`` (no network).
+"""Stub: the module moved to ``superclaude.cli.estimate.rebuild``.
 
-Run from the repository root: ``uv run python -I .dev/estimation/tools/rebuild.py <first snapshot id>``.
-
-The rebuild reads raw pages, the survey files and the transcript interval file from the folders of the first snapshot
-(``dataset/<id>/`` and ``local/<id>/``), runs no acquisition, writes the rebuilt records into the pending folders,
-computes the new identifier (the registry hash is one of its inputs), finalizes so the new records sit under it, and runs
-the table on the new snapshot. It copies none of its inputs: the new manifest names the first snapshot in
-``input_snapshot`` and holds the same raw hashes, so the 69 MB raw folder stays in one place. The first snapshot is never
-written to.
+``tools.rebuild`` is the same module object, so ``from tools import rebuild`` keeps
+working for the tools and tests that stay in this folder. Run as a script
+(``uv run python -I .dev/estimation/tools/rebuild.py <first snapshot id>``) it still runs the module's main.
 """
-from __future__ import annotations
-
-import json
-import shutil
+import importlib
+import runpy
 import sys
-from pathlib import Path
-
-try:
-    from tools import acquire, build_dataset, classify_paths, table, visibility
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import acquire, build_dataset, classify_paths, table, visibility
-
-
-class RebuildError(build_dataset.BuildError):
-    """A rebuild that stops before it publishes anything."""
-
-
-def raw_folder(repo, vis, public_in, local_in):
-    return (Path(public_in) if vis == visibility.PUBLIC else Path(local_in)) / "raw" / repo.replace("/", "__")
-
-
-def issue_labels(folder):
-    """``{issue number: [label names]}`` of the stored issue pages of one repository."""
-    out = {}
-    for issue in acquire.load_pages(folder, "issues"):
-        if "pull_request" not in issue:
-            out[issue["number"]] = [lab["name"] if isinstance(lab, dict) else lab for lab in issue.get("labels") or []]
-    return out
-
-
-def truncated_pull_requests(folder):
-    """``{pull request number: files_truncated}`` from the stored index of one repository."""
-    index = acquire.load_pages(folder, "index")[0]
-    return {int(n): bool(v["files_truncated"]) for n, v in index["pull_requests"].items()}
-
-
-def make_postprocess(registry, public_in, local_in):
-    """The ``postprocess(record, repo, vis)`` hook that fills ``subsystems`` with the result of ``classify_paths``."""
-    cache = {}
-
-    def inputs(repo, vis):
-        if repo not in cache:
-            folder = raw_folder(repo, vis, public_in, local_in)
-            cache[repo] = (issue_labels(folder), truncated_pull_requests(folder))
-        return cache[repo]
-
-    def fill(rec, repo, vis):
-        labels, truncated = inputs(repo, vis)
-        prs = [{"number": p["number"], "paths": p["changed_paths"], "files_truncated": truncated.get(p["number"], False)}
-               for p in rec["merged_prs"]]
-        rec["subsystems"] = classify_paths.classify_change(prs, registry, labels.get(rec["issue_number"], []))
-
-    return fill
-
-
-def rebuild(first_id, root=visibility.ROOT, registry_path=None, summary_dir=".dev/issues"):
-    """Rebuild snapshot ``first_id`` with the registry; return the new snapshot identifier."""
-    root = Path(root)
-    public_in, local_in = root / "dataset" / first_id, root / "local" / first_id
-    if not (public_in / "manifest.json").is_file() or not (public_in / "survey.json").is_file():
-        raise RebuildError(f"{public_in} is not a finished snapshot (manifest.json or survey.json missing)")
-    for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
-        if visibility.pending_root(side, root).exists():
-            raise RebuildError(f"{visibility.pending_root(side, root)} exists; a rebuild never overwrites a pending folder")
-    registry_path = Path(registry_path or root / "subsystems.json")
-    registry = classify_paths.load_registry(registry_path)
-    first = json.loads((public_in / "manifest.json").read_text(encoding="utf-8"))
-    interval = local_in / "transcript-intervals.jsonl"
-    try:
-        manifest = build_dataset.run(
-            root, public_in=public_in, local_in=local_in, postprocess=make_postprocess(registry, public_in, local_in),
-            summary_dir=summary_dir, interval_path=interval, registry_path=registry_path, input_snapshot=first_id)
-        same = (manifest["source_hashes"] == first["source_hashes"]
-                and manifest["transcript_interval_sha256"] == first["transcript_interval_sha256"])
-        if not same:
-            raise RebuildError("the inputs read for the rebuild differ from the hashes of the first snapshot")
-    except BaseException:  # nothing is published: remove the half-written pending folders this call made
-        for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
-            shutil.rmtree(visibility.pending_root(side, root), ignore_errors=True)
-        raise
-    sid = build_dataset.finalize(root)
-    table.run(root / "dataset" / sid)
-    return sid
-
 
 if __name__ == "__main__":
-    if len(sys.argv) != 2:
-        sys.exit("usage: rebuild.py <first snapshot id>")
-    print(f"new snapshot {rebuild(sys.argv[1])}")
+    runpy.run_module("superclaude.cli.estimate.rebuild", run_name="__main__")
+else:
+    sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.rebuild")
diff --git a/.dev/estimation/tools/test_per_claim_cases.py b/.dev/estimation/tools/test_per_claim_cases.py
new file mode 100644
index 000000000..dc223cfaf
--- /dev/null
+++ b/.dev/estimation/tools/test_per_claim_cases.py
@@ -0,0 +1,101 @@
+import json
+from decimal import Decimal
+
+import pytest
+
+from superclaude.cli.estimate import build_dataset as bd
+from superclaude.cli.estimate import rebuild, records, visibility
+from superclaude.cli.estimate import table as tb
+from tests.estimate.test_classify_paths import SAMPLE, first_snapshot
+from tools import per_claim
+
+
+def skill_dir(tmp_path):
+    folder = tmp_path / "refs"
+    folder.mkdir(exist_ok=True)
+    (folder / "claim.md").write_text("| complex | over 16 hours, or more than one subsystem, or a security or data-migration change |\n"
+                                     "3. Resolve the level `<L>`. Feature complex gives worktree.\n")
+    (folder / "chains.md").write_text("| Feature, simple | `/model claude-gw-tier2` | 1. a |\n| Bug, medium | `/model claude-gw-tier1b` | 1. b |\n")
+    return folder
+
+
+# ---- the per-claim table ----
+
+def test_launch_level_and_chain_row_follow_the_skill_rules():
+    level = per_claim.launch_level
+    assert level("Bug", "complex", Decimal(40)) == ("full", "bug")
+    assert level("Feature", "simple", Decimal(4)) == ("full", "simple or medium feature of 16 hours or less")
+    assert level("Feature", "medium", Decimal(16)) == ("full", "simple or medium feature of 16 hours or less")
+    assert level("Feature", "medium", Decimal("16.5")) == ("worktree", "feature over 16 hours")
+    assert level("Feature", "complex", Decimal(2)) == ("worktree", "complex feature")
+    assert level("Feature", "not-complex", Decimal(2))[0] == "full"
+    for unreadable in (("Task", "simple", Decimal(1)), (None, "simple", Decimal(1)), ("Feature", None, Decimal(1)),
+                       ("Feature", "huge", Decimal(1)), ("Bug", "simple", None)):
+        assert level(*unreadable) == ("worktree", "could not read type, complexity or hours")
+    assert per_claim.chain_row("Feature", "medium") == "Feature, medium" and per_claim.chain_row("Bug", "complex") == "Bug, complex"
+    assert per_claim.chain_row("Feature", "not-complex").startswith("Feature, simple or medium")
+    assert per_claim.chain_row("Task", "simple").startswith("no row")
+
+
+def test_a_difference_is_complex_against_complex_and_simple_or_medium_against_not_complex():
+    assert not per_claim.differs("complex", "complex") and not per_claim.differs("simple", "not-complex")
+    assert not per_claim.differs("medium", "not-complex")
+    assert per_claim.differs("medium", "complex") and per_claim.differs("complex", "not-complex")
+
+
+def test_the_rebuild_gives_every_record_subsystems_and_the_per_claim_file_flags_a_difference(tmp_path):
+    root, first = first_snapshot(tmp_path)
+    sid = rebuild.rebuild(first, root, summary_dir=None)
+    rows = tb.load(root / "dataset" / sid / "dataset.jsonl")
+    assert [r["subsystems"]["entries"] for r in rows] == [["docs", "skills"]]  # the record is medium: its two entries differ
+    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
+    text = committed.read_text()
+    assert "DIFFERS" in text and "ironbellyorg/ironclaude#1" in text
+    assert "| ironbellyorg/ironclaude#1 | Feature | 2 | medium | complex | DIFFERS |" in text
+    assert "UNVERIFIED" in text and "security, data-migration" in text
+    assert text.endswith("\n") and not text.endswith("\n\n") and not any(ln != ln.rstrip() for ln in text.splitlines())
+
+
+def test_the_committed_file_holds_no_per_claim_row_of_a_non_public_repository_and_the_local_file_does(tmp_path):
+    root, first = first_snapshot(tmp_path)
+    sid = rebuild.rebuild(first, root, summary_dir=None)
+    public = tb.load(root / "dataset" / sid / "dataset.jsonl")[0]
+    secret = {**public, "record_key": "ironbellyorg/secretrepo#77", "repo": "IronbellyOrg/SecretRepo", "issue_number": 77,
+              "issue_url": "https://github.com/IronbellyOrg/SecretRepo/issues/77"}
+    (root / "local" / sid).mkdir(parents=True, exist_ok=True)
+    (root / "local" / sid / "dataset.jsonl").write_text(bd.jsonl([secret], records.FIELDS))
+    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
+    text, local_text = committed.read_text(), local.read_text()
+    assert "secretrepo#77" not in text and "issues/77" not in text and "ironbellyorg/secretrepo" not in text
+    assert "| IronbellyOrg/SecretRepo | 1 | 1 | 2 | 0 | 1 |" in text  # counts only: records, claims, mapped, ignored, unmapped
+    assert "| ironbellyorg/secretrepo#77 |" in local_text and "ironbellyorg/ironclaude#1 |" not in local_text
+    assert committed == root / "evidence" / "registry-per-claim.md"
+    assert local == root / "local" / "evidence" / "registry-per-claim-local.md"
+    with pytest.raises(visibility.RouteError):  # the router refuses a per-record file of a non-public repository outside local/
+        visibility.write_record(visibility.NON_PUBLIC, root / "evidence" / "x.md", "x", root)
+
+
+def test_the_per_claim_writer_refuses_a_snapshot_built_with_another_registry(tmp_path):
+    root, first = first_snapshot(tmp_path)
+    sid = rebuild.rebuild(first, root, summary_dir=None)
+    (root / "subsystems.json").write_text(json.dumps({**SAMPLE, "repository": "x/y"}, indent=2) + "\n")
+    with pytest.raises(per_claim.PerClaimError):
+        per_claim.generate(root, sid, skill_dir(tmp_path))
+    with pytest.raises(tb.TableError, match="subsystems.json"):
+        tb.run(root / "dataset" / sid)
+
+
+def test_per_claim_reports_the_skill_as_unreadable_when_its_files_are_missing(tmp_path):
+    root, first = first_snapshot(tmp_path)
+    sid = rebuild.rebuild(first, root, summary_dir=None)
+    committed, _ = per_claim.generate(root, sid, tmp_path / "nowhere")
+    assert "UNVERIFIED: the installed skill files" in committed.read_text()
+
+
+def test_the_flag_labels_of_the_issue_reach_the_record_and_the_per_claim_file(tmp_path):
+    root, first = first_snapshot(tmp_path, files=("src/superclaude/cli/a.py",), labels=("security", "bug"))
+    sid = rebuild.rebuild(first, root, summary_dir=None)
+    row = tb.load(root / "dataset" / sid / "dataset.jsonl")[0]["subsystems"]
+    assert row["entry_count"] == 1 and row["flag_labels"] == ["security"] and row["structural"] == "complex"
+    text = per_claim.generate(root, sid, skill_dir(tmp_path))[0].read_text()
+    assert "claims in this table whose flag is set: 1" in text and "| security | 1 |" in text
diff --git a/src/superclaude/cli/estimate/rebuild.py b/src/superclaude/cli/estimate/rebuild.py
new file mode 100644
index 000000000..faaa1183d
--- /dev/null
+++ b/src/superclaude/cli/estimate/rebuild.py
@@ -0,0 +1,144 @@
+"""Rebuild a finished snapshot with the draft subsystem registry so every record carries ``subsystems`` (no network).
+
+Run from the repository root: ``uv run python -I .dev/estimation/tools/rebuild.py <first snapshot id>``.
+
+The rebuild reads raw pages, the survey files and the transcript interval file from the folders of the first snapshot
+(``dataset/<id>/`` and ``local/<id>/``), runs no acquisition, writes the rebuilt records into the pending folders,
+computes the new identifier (the registry hash is one of its inputs), finalizes so the new records sit under it, and runs
+the table on the new snapshot. It copies none of its inputs: the new manifest names the first snapshot in
+``input_snapshot`` and holds the same raw hashes, so the 69 MB raw folder stays in one place. The first snapshot is never
+written to.
+"""
+
+from __future__ import annotations
+
+import json
+import shutil
+import sys
+from pathlib import Path
+
+from superclaude.cli.estimate import (
+    acquire,
+    build_dataset,
+    classify_paths,
+    table,
+    visibility,
+)
+
+
+class RebuildError(build_dataset.BuildError):
+    """A rebuild that stops before it publishes anything."""
+
+
+def raw_folder(repo, vis, public_in, local_in):
+    return (
+        (Path(public_in) if vis == visibility.PUBLIC else Path(local_in))
+        / "raw"
+        / repo.replace("/", "__")
+    )
+
+
+def issue_labels(folder):
+    """``{issue number: [label names]}`` of the stored issue pages of one repository."""
+    out = {}
+    for issue in acquire.load_pages(folder, "issues"):
+        if "pull_request" not in issue:
+            out[issue["number"]] = [
+                lab["name"] if isinstance(lab, dict) else lab
+                for lab in issue.get("labels") or []
+            ]
+    return out
+
+
+def truncated_pull_requests(folder):
+    """``{pull request number: files_truncated}`` from the stored index of one repository."""
+    index = acquire.load_pages(folder, "index")[0]
+    return {
+        int(n): bool(v["files_truncated"]) for n, v in index["pull_requests"].items()
+    }
+
+
+def make_postprocess(registry, public_in, local_in):
+    """The ``postprocess(record, repo, vis)`` hook that fills ``subsystems`` with the result of ``classify_paths``."""
+    cache = {}
+
+    def inputs(repo, vis):
+        if repo not in cache:
+            folder = raw_folder(repo, vis, public_in, local_in)
+            cache[repo] = (issue_labels(folder), truncated_pull_requests(folder))
+        return cache[repo]
+
+    def fill(rec, repo, vis):
+        labels, truncated = inputs(repo, vis)
+        prs = [
+            {
+                "number": p["number"],
+                "paths": p["changed_paths"],
+                "files_truncated": truncated.get(p["number"], False),
+            }
+            for p in rec["merged_prs"]
+        ]
+        rec["subsystems"] = classify_paths.classify_change(
+            prs, registry, labels.get(rec["issue_number"], [])
+        )
+
+    return fill
+
+
+def rebuild(
+    first_id, root=visibility.ROOT, registry_path=None, summary_dir=".dev/issues"
+):
+    """Rebuild snapshot ``first_id`` with the registry; return the new snapshot identifier."""
+    root = Path(root)
+    public_in, local_in = root / "dataset" / first_id, root / "local" / first_id
+    if (
+        not (public_in / "manifest.json").is_file()
+        or not (public_in / "survey.json").is_file()
+    ):
+        raise RebuildError(
+            f"{public_in} is not a finished snapshot (manifest.json or survey.json missing)"
+        )
+    for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
+        if visibility.pending_root(side, root).exists():
+            raise RebuildError(
+                f"{visibility.pending_root(side, root)} exists; a rebuild never overwrites a pending folder"
+            )
+    registry_path = Path(registry_path or root / "subsystems.json")
+    registry = classify_paths.load_registry(registry_path)
+    first = json.loads((public_in / "manifest.json").read_text(encoding="utf-8"))
+    interval = local_in / "transcript-intervals.jsonl"
+    try:
+        manifest = build_dataset.run(
+            root,
+            public_in=public_in,
+            local_in=local_in,
+            postprocess=make_postprocess(registry, public_in, local_in),
+            summary_dir=summary_dir,
+            interval_path=interval,
+            registry_path=registry_path,
+            input_snapshot=first_id,
+        )
+        same = (
+            manifest["source_hashes"] == first["source_hashes"]
+            and manifest["transcript_interval_sha256"]
+            == first["transcript_interval_sha256"]
+        )
+        if not same:
+            raise RebuildError(
+                "the inputs read for the rebuild differ from the hashes of the first snapshot"
+            )
+    except (
+        BaseException
+    ):  # nothing is published: remove the half-written pending folders this call made
+        for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
+            shutil.rmtree(visibility.pending_root(side, root), ignore_errors=True)
+        raise
+    sid = build_dataset.finalize(root)
+    table.run(root / "dataset" / sid)
+    return sid
+
+
+if __name__ == "__main__":
+    if len(sys.argv) != 2:
+        sys.exit("usage: rebuild.py <first snapshot id>")
+    print(f"new snapshot {rebuild(sys.argv[1])}")
diff --git a/tests/estimate/test_build_dataset.py b/tests/estimate/test_build_dataset.py
new file mode 100644
index 000000000..e16e70321
--- /dev/null
+++ b/tests/estimate/test_build_dataset.py
@@ -0,0 +1,597 @@
+import json
+import shutil
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.estimate import acquire, adapters, records
+from superclaude.cli.estimate import build_dataset as bd
+from tests.estimate.test_records import REPO, claim, issue, make_raw, pr
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+POLICY_SRC = REPO_ROOT / ".dev" / "estimation" / "policy.json"
+PLAIN = {
+    "id": 12,
+    "created_at": "2026-01-01T01:00:00Z",
+    "updated_at": "2026-01-01T01:00:00Z",
+    "body": "hello",
+    "user": {"type": "User"},
+}  # a comment without the claim marker: issue 2 is excluded as unclaimed
+
+
+def prepare(
+    tmp_path, visibility="public", issues=None, comments=None, pulls=None, listed=(1,)
+):
+    """A root with policy files, a synthetic raw folder and a survey that lists it."""
+    issues = issues if issues is not None else [issue(1), issue(2)]
+    comments = comments if comments is not None else {1: [claim(11)], 2: [PLAIN]}
+    pulls = pulls if pulls is not None else [pr(10, ref="issue-1")]
+    make_raw(tmp_path, issues, comments, pulls)
+    root = tmp_path / "estimation"
+    shutil.copy(POLICY_SRC, root / "policy.json")
+    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
+    (root / "policy-hash.txt").write_text(f"{digest} initial freeze\n")
+    survey = {
+        "in_scope": [REPO],
+        "read_time": "2026-11-30T12:00:00Z",
+        "repositories": [
+            {
+                "repository": REPO,
+                "visibility": visibility,
+                "claim_issue_numbers": list(listed),
+            }
+        ],
+    }
+    if visibility == "public":
+        (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
+    else:
+        raw_src = root / "dataset" / "pending" / "raw"
+        (root / "local" / "pending").mkdir(parents=True)
+        shutil.move(str(raw_src), str(root / "local" / "pending" / "raw"))
+        (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
+        (root / "local" / "pending" / "survey-local.json").write_text(
+            json.dumps(survey)
+        )
+    return root
+
+
+def outputs(root):
+    files = {}
+    for side in ("dataset", "local"):
+        for name in (
+            "dataset.jsonl",
+            "rejects.jsonl",
+            "manifest.json",
+            "manifest-local.json",
+        ):
+            p = root / side / "pending" / name
+            if p.is_file():
+                files[f"{side}/{name}"] = p.read_bytes()
+    return files
+
+
+def build(root, **kw):
+    return bd.run(root, summary_dir=None, **kw)
+
+
+def test_two_builds_of_the_same_inputs_are_byte_identical(tmp_path):
+    root = prepare(tmp_path)
+    build(root)
+    first = outputs(root)
+    build(root)
+    assert outputs(root) == first
+    other = prepare(tmp_path / "again")
+    build(other)
+    assert outputs(other) == first  # independent of where and when the build runs
+    assert {
+        "dataset/dataset.jsonl",
+        "dataset/rejects.jsonl",
+        "dataset/manifest.json",
+    } <= set(first)
+
+
+def test_stored_raw_pages_match_their_hashes(tmp_path):
+    root = prepare(tmp_path)
+    build(root)
+    folder = root / "dataset" / "pending" / "raw" / REPO.replace("/", "__")
+    assert acquire.load_pages(
+        folder, "comments", "comments-1-"
+    )  # raises on a hash mismatch
+    assert bd.tree_hash(folder) == build(root)["source_hashes"][f"raw/{REPO}"]
+
+
+def test_outputs_have_one_final_newline_no_trailing_spaces_and_ordered_keys(tmp_path):
+    root = prepare(tmp_path, issues=[issue(2), issue(1)])
+    build(root)
+    for name, data in outputs(root).items():
+        if not data:  # an empty ledger is an empty file
+            continue
+        assert data.endswith(b"\n") and not data.endswith(b"\n\n"), name
+        assert all(not line.endswith((b" ", b"\t")) for line in data.split(b"\n")), name
+    lines = (root / "dataset/pending/dataset.jsonl").read_text().splitlines()
+    rows = [json.loads(ln) for ln in lines]
+    assert [r["record_key"] for r in rows] == sorted(r["record_key"] for r in rows)
+    assert list(rows[0]) == list(records.FIELDS)
+    assert '"elapsed_hours":14.000000' in lines[0]
+
+
+def test_decimals_print_as_plain_numbers_and_a_float_is_refused():
+    assert (
+        bd.dumps({"a": Decimal("14.000000"), "b": Decimal("0.5")})
+        == '{"a":14.000000,"b":0.5}'
+    )
+    with pytest.raises(bd.BuildError):
+        bd.dumps({"a": 1.5})
+
+
+def test_the_manifest_holds_policy_rule_thresholds_hashes_counts_and_a_null_snapshot_id(
+    tmp_path,
+):
+    root = prepare(tmp_path)
+    manifest = build(root)
+    on_disk = json.loads((root / "dataset/pending/manifest.json").read_text())
+    assert on_disk == manifest
+    policy = json.loads(POLICY_SRC.read_text())
+    assert manifest["policy_sha256"] == bd.sha256_bytes(POLICY_SRC.read_bytes())
+    assert manifest["gap_rule"] == "min(gap, T)" and manifest[
+        "idle_thresholds_seconds"
+    ] == [300, 900, 1800]
+    assert (
+        manifest["idle_thresholds_seconds"]
+        == policy["idle_thresholds_seconds"]["illustration"]
+    )
+    assert (
+        manifest["snapshot_id"] is None
+        and manifest["extractor_version"] == bd.EXTRACTOR_VERSION
+    )
+    assert (
+        manifest["included"] == 1
+        and manifest["excluded"] == 1
+        and manifest["raw_data_captured"] == "2026-11-30"
+    )
+    assert set(manifest["source_hashes"]) == {"survey.json", f"raw/{REPO}"}
+    assert (
+        manifest["transcript_interval_sha256"] is None
+        and manifest["registry_sha256"] is None
+    )
+    assert not any(
+        k in manifest for k in ("built_at", "created_at", "run_time", "timestamp")
+    )
+
+
+def test_the_summary_files_a_record_cross_checks_are_in_the_source_hashes(tmp_path):
+    root = prepare(tmp_path)
+    summaries = tmp_path / "issues"
+    (summaries / "1").mkdir(parents=True)
+    summary = summaries / "1" / "issue-summary.md"
+    summary.write_text("- Effort estimate: 8 hours\n")
+    first = bd.run(root, summary_dir=summaries)
+    key = f"issue-summaries/{REPO}"
+    assert key in first["source_hashes"]
+    summary.write_text(
+        "- Effort estimate: 6 hours\n"
+    )  # an edited summary changes the records, so it must change the hashes
+    second = bd.run(root, summary_dir=summaries)
+    assert second["source_hashes"][key] != first["source_hashes"][key]
+    ids = [
+        bd.snapshot_id(m["policy_line"], m["source_hashes"]) for m in (first, second)
+    ]
+    assert ids[0] != ids[1]
+    assert key not in build(root)["source_hashes"]  # no summary read, no entry
+
+
+def test_the_builder_refuses_without_policy_json(tmp_path):
+    root = prepare(tmp_path)
+    (root / "policy.json").unlink()
+    with pytest.raises(bd.PolicyMismatch, match="missing"):
+        build(root)
+    assert "dataset/dataset.jsonl" not in outputs(root)
+
+
+def test_the_builder_refuses_after_an_edit_and_runs_after_a_line_with_a_reason_is_appended(
+    tmp_path,
+):
+    root = prepare(tmp_path)
+    build(root)
+    policy = json.loads((root / "policy.json").read_text())
+    policy["acquisition_retry_bound"]["illustration"] = 4
+    (root / "policy.json").write_text(json.dumps(policy, indent=2) + "\n")
+    with pytest.raises(bd.PolicyMismatch, match="differs from the last line"):
+        build(root)
+    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
+    with (root / "policy-hash.txt").open("a") as fh:
+        fh.write(f"{digest} retry bound changed to 4\n")
+    assert build(root)["policy_sha256"] == digest
+
+
+def test_the_snapshot_identifier_depends_on_every_input():
+    base = dict(
+        policy_line="aaa initial freeze",
+        source_hashes={"survey.json": "s1", "raw/x": "r1"},
+    )
+    one = bd.snapshot_id(**base)
+    assert len(one) == 12 and all(c in "0123456789abcdef" for c in one)
+    assert bd.snapshot_id(**base) == one
+    assert (
+        bd.snapshot_id(**base, registry_hash="reg1") != one
+    )  # a changed registry hash
+    assert bd.snapshot_id(**base, registry_hash="reg1") != bd.snapshot_id(
+        **base, registry_hash="reg2"
+    )
+    assert (
+        bd.snapshot_id(**base, interval_hash="iv1") != one
+    )  # a transcript interval file
+    assert bd.snapshot_id(**base, interval_hash="iv1") != bd.snapshot_id(
+        **base, interval_hash="iv2"
+    )
+    assert (
+        bd.snapshot_id(**{**base, "policy_line": "aaa changed the floor"}) != one
+    )  # last policy-hash.txt line
+    assert (
+        bd.snapshot_id(
+            **{**base, "source_hashes": {"survey.json": "s1", "raw/x": "r2"}}
+        )
+        != one
+    )
+
+
+def test_a_manifest_carries_the_inputs_the_snapshot_identifier_is_computed_from(
+    tmp_path,
+):
+    root = prepare(tmp_path)
+    interval = tmp_path / "intervals.jsonl"
+    interval.write_text('{"issue_key": "x/y#1"}\n')
+    registry = tmp_path / "subsystems.json"
+    registry.write_text("{}\n")
+    plain = build(root)
+    full = build(root, interval_path=interval, registry_path=registry)
+    assert full["transcript_interval_sha256"] == bd.file_hash(interval) and full[
+        "registry_sha256"
+    ] == bd.file_hash(registry)
+    ids = {
+        bd.snapshot_id(
+            m["policy_line"],
+            m["source_hashes"],
+            m["transcript_interval_sha256"],
+            m["registry_sha256"],
+        )
+        for m in (plain, full)
+    }
+    assert len(ids) == 2
+
+
+def test_a_non_public_repository_writes_its_records_under_local_and_the_committed_manifest_holds_counts_only(
+    tmp_path,
+):
+    root = prepare(tmp_path, visibility="non_public")
+    manifest = build(root)
+    local_rows = (root / "local/pending/dataset.jsonl").read_text().splitlines()
+    assert len(local_rows) == 1 and json.loads(local_rows[0])["issue_number"] == 1
+    assert (root / "dataset/pending/dataset.jsonl").read_text() == ""
+    assert (root / "dataset/pending/rejects.jsonl").read_text() == ""
+    assert "no-claim-comment" in (root / "local/pending/rejects.jsonl").read_text()
+    committed = (root / "dataset/pending/manifest.json").read_text()
+    assert manifest["repositories"] == [
+        {
+            "repository": REPO,
+            "visibility": "non_public",
+            "included": 1,
+            "excluded": 1,
+            "claimed_acquired_not_listed": 0,
+        }
+    ]
+    assert "claim-comment" not in committed and manifest["queries"] == {}
+
+
+def interval_file(tmp_path, rows):
+    path = tmp_path / "transcript-intervals.jsonl"
+    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
+    return path
+
+
+def intervals_for_issue_1():
+    # the claim is at 2026-01-01T10:00:00Z and the pull request merges at 2026-01-02T00:00:00Z (14 h)
+    def one(start, end):
+        return adapters.make_interval(
+            "transcript",
+            REPO.lower() + "#1",
+            start,
+            end,
+            "s1",
+            "main",
+            "user",
+            "assistant",
+        )
+
+    return [
+        one("2026-01-01T10:00:00Z", "2026-01-01T10:10:00Z"),
+        one("2026-01-01T23:50:00Z", "2026-01-02T00:00:00Z"),
+    ]
+
+
+def test_records_carry_active_hours_for_every_policy_threshold_and_a_coverage_value(
+    tmp_path,
+):
+    root = prepare(tmp_path)
+    manifest = build(
+        root, interval_path=interval_file(tmp_path, intervals_for_issue_1())
+    )
+    rows = [
+        json.loads(ln)
+        for ln in (root / "dataset/pending/dataset.jsonl").read_text().splitlines()
+    ]
+    assert rows
+    for row in rows:
+        assert [
+            e["idle_seconds"] for e in row["active_hours_by_threshold"]
+        ] == manifest["idle_thresholds_seconds"]
+        assert row["active_coverage"] in ("complete", "partial", "unavailable")
+    assert (
+        rows[0]["active_coverage"] == "complete" and rows[0]["event_span_hours"] == 14.0
+    )
+    assert len(manifest["transcript_interval_sha256"]) == 64
+
+
+def test_the_rebuild_with_an_interval_file_is_byte_identical(tmp_path):
+    root = prepare(tmp_path)
+    intervals = interval_file(tmp_path, intervals_for_issue_1())
+    build(root, interval_path=intervals)
+    first = outputs(root)
+    build(root, interval_path=intervals)
+    assert outputs(root) == first
+
+
+def test_finalize_moves_both_pending_roots_into_folders_named_by_the_identifier(
+    tmp_path,
+):
+    root = prepare(tmp_path)
+    intervals = root / "local" / "pending" / "transcript-intervals.jsonl"
+    intervals.parent.mkdir(parents=True, exist_ok=True)
+    intervals.write_text("".join(json.dumps(r) + "\n" for r in intervals_for_issue_1()))
+    manifest = build(root, interval_path=intervals)
+    expected = bd.snapshot_id(
+        manifest["policy_line"],
+        manifest["source_hashes"],
+        manifest["transcript_interval_sha256"],
+        manifest["registry_sha256"],
+    )
+    sid = bd.finalize(root)
+    assert sid == expected and len(sid) == 12
+    assert (
+        not (root / "dataset" / "pending").exists()
+        and not (root / "local" / "pending").exists()
+    )
+    stored = json.loads((root / "dataset" / sid / "manifest.json").read_text())
+    assert stored["snapshot_id"] == sid
+    assert (
+        root / "local" / sid / "transcript-intervals.jsonl"
+    ).is_file()  # the interval file moves with the snapshot
+    assert (
+        json.loads((root / "local" / sid / "manifest-local.json").read_text())[
+            "snapshot_id"
+        ]
+        == sid
+    )
+
+
+def test_an_identifier_folder_that_exists_is_never_overwritten(tmp_path):
+    root = prepare(tmp_path)
+    build(root)
+    sid = bd.finalize(root)
+    again = prepare(tmp_path / "again")
+    build(again)
+    (again / "dataset" / sid).mkdir()
+    with pytest.raises(Exception, match="already exists"):
+        bd.finalize(again)
+
+
+def test_an_empty_population_stops_the_run(tmp_path):
+    root = tmp_path / "estimation"
+    store = acquire.Store(root, {REPO: "public"})
+    for kind, name, data in (
+        ("issues", "issues-p001", []),
+        ("pulls", "pulls-list-p001", []),
+        (
+            "index",
+            "index",
+            {"closed_issues": [], "claimed_issues": {}, "pull_requests": {}},
+        ),
+    ):
+        store.put(REPO, kind, name, data)
+    shutil.copy(POLICY_SRC, root / "policy.json")
+    (root / "policy-hash.txt").write_text(
+        f"{bd.sha256_bytes(POLICY_SRC.read_bytes())} initial freeze\n"
+    )
+    survey = {
+        "in_scope": [REPO],
+        "repositories": [
+            {"repository": REPO, "visibility": "public", "claim_issue_numbers": []}
+        ],
+    }
+    (root / "dataset/pending/survey.json").write_text(json.dumps(survey))
+    with pytest.raises(records.PopulationGuardError):
+        build(root)
+
+
+def test_postprocess_is_applied_before_the_records_are_written(tmp_path):
+    root = prepare(tmp_path)
+
+    def fill(rec, repo, vis):
+        rec["subsystems"] = ["demo"]
+
+    build(root, postprocess=fill)
+    row = json.loads(
+        (root / "dataset/pending/dataset.jsonl").read_text().splitlines()[0]
+    )
+    assert row["subsystems"] == ["demo"]
+
+
+def test_inputs_can_come_from_another_folder_for_a_rebuild(tmp_path):
+    root = prepare(tmp_path)
+    snapshot = root / "dataset" / "first"
+    shutil.copytree(root / "dataset" / "pending", snapshot)
+    shutil.rmtree(root / "dataset" / "pending")
+    out = bd.run(
+        root, public_in=snapshot, local_in=root / "local" / "first", summary_dir=None
+    )
+    assert out["included"] == 1 and (root / "dataset/pending/dataset.jsonl").is_file()
+
+
+# ---- Task 11: the rebuild with the draft registry ----
+
+
+def tree_bytes(folder):
+    return {
+        p.relative_to(folder).as_posix(): p.read_bytes()
+        for p in sorted(Path(folder).rglob("*"))
+        if p.is_file()
+    }
+
+
+def test_a_manifest_names_its_input_snapshot_only_for_a_rebuild(tmp_path):
+    root = prepare(tmp_path)
+    assert "input_snapshot" not in build(root)
+    assert build(root, input_snapshot="abc")["input_snapshot"] == "abc"
+
+
+def test_the_rebuild_makes_a_new_snapshot_identifier_and_keeps_the_first_snapshot_untouched(
+    tmp_path,
+):
+    from superclaude.cli.estimate import rebuild
+    from superclaude.cli.estimate import table as tb
+    from tests.estimate.test_classify_paths import first_snapshot
+
+    root, first = first_snapshot(tmp_path)
+    before = {side: tree_bytes(root / side / first) for side in ("dataset",)}
+    first_manifest = json.loads(
+        (root / "dataset" / first / "manifest.json").read_text()
+    )
+    new = rebuild.rebuild(first, root, summary_dir=None)
+    assert new != first and len(new) == 12
+    assert {
+        side: tree_bytes(root / side / first) for side in ("dataset",)
+    } == before  # the first snapshot is byte-identical
+    manifest = json.loads((root / "dataset" / new / "manifest.json").read_text())
+    assert manifest["snapshot_id"] == new and manifest["input_snapshot"] == first
+    assert (
+        manifest["registry_sha256"] == bd.file_hash(root / "subsystems.json")
+        and first_manifest["registry_sha256"] is None
+    )
+    assert manifest["snapshot_id"] == bd.snapshot_id(
+        manifest["policy_line"],
+        manifest["source_hashes"],
+        manifest["transcript_interval_sha256"],
+        manifest["registry_sha256"],
+    )
+    assert (
+        manifest["source_hashes"] == first_manifest["source_hashes"]
+    )  # the same raw data, hashed where it already is
+    assert (
+        not (root / "dataset" / new / "raw").exists()
+        and not (root / "dataset" / "pending").exists()
+    )  # nothing copied
+    assert not (root / "local" / "pending").exists()
+    rows = tb.load(root / "dataset" / new / "dataset.jsonl")
+    assert rows and all(
+        r["subsystems"] and r["subsystems"]["entry_count"] is not None for r in rows
+    )
+    first_rows = tb.load(root / "dataset" / first / "dataset.jsonl")
+    assert [{k: v for k, v in r.items() if k != "subsystems"} for r in rows] == [
+        {k: v for k, v in r.items() if k != "subsystems"} for r in first_rows
+    ]  # only subsystems changed
+
+
+def test_the_rebuild_table_has_the_registry_rows_with_n_and_two_builds_are_byte_identical(
+    tmp_path,
+):
+    from superclaude.cli.estimate import rebuild
+    from superclaude.cli.estimate import table as tb
+    from tests.estimate.test_classify_paths import first_snapshot
+
+    root, first = first_snapshot(tmp_path)
+    new = rebuild.rebuild(first, root, summary_dir=None)
+    folder = root / "dataset" / new
+    table = json.loads((folder / "table.json").read_text())
+    assert [f["name"] for f in table["families"]] == ["evidence_only", "draft_registry"]
+    registry = table["families"][1]
+    assert [
+        (c["issue_type"], c["complexity"], c["n_records"]) for c in registry["classes"]
+    ] == [("Feature", "complex", 1)]
+    assert (
+        "### issue type plus complex or not complex"
+        in (folder / "table-report.md").read_text()
+    )
+    first_run = {
+        n: (folder / n).read_bytes() for n in ("table.json", "table-report.md")
+    }
+    for n in first_run:
+        (folder / n).unlink()
+    tb.run(folder)
+    assert {n: (folder / n).read_bytes() for n in first_run} == first_run
+
+
+def test_the_population_guard_of_the_rebuild_reads_the_list_from_the_first_snapshot(
+    tmp_path,
+):
+    from superclaude.cli.estimate import rebuild
+    from tests.estimate.test_classify_paths import first_snapshot
+
+    root, first = first_snapshot(tmp_path)
+    rebuild.rebuild(
+        first, root, summary_dir=None
+    )  # the list sits in dataset/<first>/survey.json: no missing-list error
+    other_root, other_first = first_snapshot(tmp_path / "again")
+    survey_path = other_root / "dataset" / other_first / "survey.json"
+    survey = json.loads(survey_path.read_text())
+    del survey["repositories"][0]["claim_issue_numbers"]
+    survey_path.write_text(json.dumps(survey))
+    with pytest.raises(records.PopulationGuardError, match="no claimed-issue list"):
+        rebuild.rebuild(other_first, other_root, summary_dir=None)
+    assert not (
+        other_root / "dataset" / "pending"
+    ).exists()  # nothing half-written is left behind
+    assert sorted(p.name for p in (other_root / "dataset").iterdir()) == [other_first]
+
+
+def test_the_rebuild_refuses_a_stale_pending_folder_an_unfinished_snapshot_and_a_bad_registry(
+    tmp_path,
+):
+    from superclaude.cli.estimate import classify_paths, rebuild
+    from tests.estimate.test_classify_paths import first_snapshot
+
+    root, first = first_snapshot(tmp_path)
+    (root / "dataset" / "pending").mkdir()
+    with pytest.raises(rebuild.RebuildError, match="pending"):
+        rebuild.rebuild(first, root, summary_dir=None)
+    (root / "dataset" / "pending").rmdir()
+    with pytest.raises(rebuild.RebuildError, match="not a finished snapshot"):
+        rebuild.rebuild("nope", root, summary_dir=None)
+    registry = json.loads((root / "subsystems.json").read_text())
+    registry["entries"][0]["boundary"] = ""
+    (root / "subsystems.json").write_text(json.dumps(registry))
+    with pytest.raises(classify_paths.RegistryError, match="boundary"):
+        rebuild.rebuild(first, root, summary_dir=None)
+
+
+def test_a_changed_registry_gives_another_identifier_than_the_first_snapshot_and_than_another_registry(
+    tmp_path,
+):
+    from superclaude.cli.estimate import rebuild
+    from tests.estimate.test_classify_paths import first_snapshot
+
+    root, first = first_snapshot(tmp_path)
+    one = rebuild.rebuild(first, root, summary_dir=None)
+    registry = json.loads((root / "subsystems.json").read_text())
+    registry["entries"][0]["capability"] = "skill packages, reworded"
+    (root / "subsystems.json").write_text(json.dumps(registry, indent=2) + "\n")
+    two = rebuild.rebuild(first, root, summary_dir=None)
+    assert len({first, one, two}) == 3
+    assert (
+        json.loads((root / "dataset" / two / "manifest.json").read_text())[
+            "registry_sha256"
+        ]
+        != json.loads((root / "dataset" / one / "manifest.json").read_text())[
+            "registry_sha256"
+        ]
+    )

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t4-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.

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
