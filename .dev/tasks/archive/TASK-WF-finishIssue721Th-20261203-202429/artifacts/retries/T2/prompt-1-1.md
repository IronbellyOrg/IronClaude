49165880d3795db6b95fe46c6840d8d378af5356
Review one task for spec compliance.

Task brief: 
## Task 2: Let `rebuild` re-scan the session logs on this machine

Depends on: Task 1

Today `rebuild` in `src/superclaude/cli/estimate/rebuild.py` reads `local/<first_id>/transcript-intervals.jsonl`, the scan of 30 Nov 2026, and `rebuild()` refuses when the interval hash differs from the first snapshot, so logs written since then are never used; `transcripts.run` in `src/superclaude/cli/estimate/transcripts.py` can scan `~/.claude/projects` (`transcripts.PROJECTS`, `scan(projects, repos)`) but no `superclaude estimate` verb calls it and it needs a pending survey. Add an optional `projects` argument to `rebuild.rebuild` and a flag `--rescan-transcripts` (with `--projects DIRECTORY`, default `transcripts.PROJECTS`) to `rebuild_command` in `src/superclaude/cli/estimate/cli.py`. When the flag is given, `rebuild` scans the projects folder with `transcripts.scan` for the repositories that `survey.scope_of` reads from `survey.json` in `dataset/<first_id>/` and `survey-local.json` in `local/<first_id>/`, writes `transcript-intervals.jsonl` and `transcript-coverage.json` into `visibility.pending_root(visibility.NON_PUBLIC, root)` in the same sorted form and through the same `visibility.write_record` call as `transcripts.run` (move that shared part into one function in `transcripts.py`; do not copy it), and passes that interval file to `build_dataset.run`. The raw-input hash equality check stays; only the interval-hash equality is skipped, because the interval file is meant to differ. Without the flag nothing changes. Add `tests/estimate/test_rebuild.py` with a fixture snapshot and a fixture projects folder in `tmp_path`.

Acceptance criteria:
- T2.AC1: `uv run superclaude estimate rebuild --help` lists `--rescan-transcripts` and `--projects`; the registration tests of `tests/cli/test_estimate_registered.py` other than `test_estimate_table_is_repeatable_and_matches_stored` (which fails until Task 6, see Task 1) still pass.
- T2.AC2: `tests/estimate/test_rebuild.py` proves three things: a record whose only matching events sit in a transcript added after the first snapshot goes from `active_coverage` `unavailable` to `complete`; without the flag the result equals today's result byte for byte; and a changed raw page still raises `RebuildError`.
- T2.AC3: No message text reaches any written file (the test reuses the check of `tests/estimate/test_transcripts.py::test_no_message_text_reaches_any_output_file`).
- T2.AC4: `uv run pytest tests/estimate/test_transcripts.py tests/estimate/test_build_dataset.py tests/estimate/test_committed_privacy.py tests/estimate/test_rebuild.py -q` passes.
Global constraints: 
## Constraints

- The owner's brief is `.dev/issues/721/owner-wrapup-1.md`; its decisions are final and are restated in the tasks. Owner values: floor 3, primary idle threshold 900 seconds, clock end `merge`, range quantiles p25 and p75, no extra allowance (`allowance_form` `total_share` with `allowance` 0), simple versus medium line recomputed from the rebuilt data (4 hours unless the data moves it). Acceptance margin, confusion cap and minimum evaluable coverage (id O-9) are "not applicable: no earlier estimator, owner decision 3 Dec 2026". Do not build `superclaude estimate backtest`.
- Work on the branch `clayphi/issue-721-wrapup` (already created from `origin/integration`). Never commit to `integration`, `master` or `main`. Never merge. Never force-push. Never add a remote. Push and the pull request are made by the coordinator session with `/sc:pr-submit --monitor 3`, not by a task. After the pull request is open and its reviews are handled, the coordinator (not a task) writes `.dev/issues/721/result.md` as `owner-wrapup-1.md` asks under "Report back": the new coverage counts, the final values, what the table says for the classes that now have a figure, anything the code refused, and the pull request link. Task 3, Task 4 and Task 9 leave the figures for that report in their evidence files.
- Use UV for every Python run (`uv run pytest`, `uv run python -I`, `uv run superclaude ...`). No network call is needed or allowed in this plan (`rebuild` is offline).
- Commit nothing from a non-public repository: everything under `.dev/estimation/local/` stays ignored by `.dev/estimation/.gitignore`. Public and non-public records stay in their own folders as the snapshot rules say.
- Edit skill text only under `src/superclaude/skills/sc-issue-protocol/`; run `make sync-dev` then `make verify-sync` after a skill text change. The dev copies that `make sync-dev` writes under `.claude/` are never staged and `git add -f` is never used.
- `.dev/tasks/` is always staged with `git add .dev/tasks` when a commit is made. Commit messages end with the line `Co-Authored-By: Claude Code <noreply@anthropic.com>`. Untracked `.dev/issues/` and `.dev/reflect/` files may stay untracked.
- Order matters: `policy.json` is edited before the dataset is rebuilt (a snapshot records the policy hash and `estimate build-table` refuses a mismatch), and `data/estimate-table.json` is rebuilt after the last edit of `refs/estimate.md` (its header holds the definitions hash and the lookup refuses a table whose hash differs).
- Snapshot names: `4af79006e845` is the first snapshot (it holds `survey.json`, `survey-local.json`, `raw/` and `transcript-intervals.jsonl`, and is the input of the rebuild); `4ee616f7a807` is the old rebuilt dataset (the one the old counts 7, 16 and 32 of its 55 public records come from, and the one several tests name). The rebuild writes a third snapshot, called the new snapshot below, and its id is read from the command output.
Start sha: 49165880d3795db6b95fe46c6840d8d378af5356
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/estimate/cli.py b/src/superclaude/cli/estimate/cli.py
index 9629ddcff..f7cb023b1 100644
--- a/src/superclaude/cli/estimate/cli.py
+++ b/src/superclaude/cli/estimate/cli.py
@@ -18,6 +18,7 @@ from superclaude.cli.estimate import (
     rebuild,
     survey,
     table,
+    transcripts,
     visibility,
 )
 
@@ -65,9 +66,26 @@ def build_dataset_command() -> None:
 
 @estimate_group.command("rebuild")
 @click.argument("first_snapshot_id")
-def rebuild_command(first_snapshot_id: str) -> None:
+@click.option(
+    "--rescan-transcripts",
+    is_flag=True,
+    help="Scan the session transcripts again instead of reading the interval file of the first snapshot.",
+)
+@click.option(
+    "--projects",
+    default=str(transcripts.PROJECTS),
+    show_default=True,
+    type=click.Path(file_okay=False),
+    help="Folder of session transcripts; read only with --rescan-transcripts.",
+)
+def rebuild_command(
+    first_snapshot_id: str, rescan_transcripts: bool, projects: str
+) -> None:
     """Rebuild snapshot FIRST_SNAPSHOT_ID with the subsystem registry (no network)."""
-    click.echo(f"new snapshot {rebuild.rebuild(first_snapshot_id)}")
+    new = rebuild.rebuild(
+        first_snapshot_id, projects=projects if rescan_transcripts else None
+    )
+    click.echo(f"new snapshot {new}")
 
 
 @estimate_group.command("table")
diff --git a/src/superclaude/cli/estimate/rebuild.py b/src/superclaude/cli/estimate/rebuild.py
index c8a1f5b0f..9c1e788bb 100644
--- a/src/superclaude/cli/estimate/rebuild.py
+++ b/src/superclaude/cli/estimate/rebuild.py
@@ -21,7 +21,9 @@ from superclaude.cli.estimate import (
     acquire,
     build_dataset,
     classify_paths,
+    survey,
     table,
+    transcripts,
     visibility,
 )
 
@@ -86,9 +88,18 @@ def make_postprocess(registry, public_in, local_in):
 
 
 def rebuild(
-    first_id, root=visibility.ROOT, registry_path=None, summary_dir=".dev/issues"
+    first_id,
+    root=visibility.ROOT,
+    registry_path=None,
+    summary_dir=".dev/issues",
+    projects=None,
 ):
-    """Rebuild snapshot ``first_id`` with the registry; return the new snapshot identifier."""
+    """Rebuild snapshot ``first_id`` with the registry; return the new snapshot identifier.
+
+    With ``projects`` (a folder of session transcripts) the transcripts are scanned again for the repositories of the
+    first snapshot's surveys and the new interval file replaces the one of the first snapshot; the raw-input hashes
+    must still equal the first snapshot's, only the interval hash may differ. Without it nothing changes.
+    """
     root = Path(root)
     public_in, local_in = root / "dataset" / first_id, root / "local" / first_id
     if (
@@ -108,6 +119,19 @@ def rebuild(
     first = json.loads((public_in / "manifest.json").read_text(encoding="utf-8"))
     interval = local_in / "transcript-intervals.jsonl"
     try:
+        if projects is not None:
+            if not Path(projects).is_dir():
+                raise RebuildError(f"{projects} is not a folder of session transcripts")
+            # the public survey names the public repositories; the non-public ones are in the local file
+            repos, _ = survey.scope_of(
+                json.loads((public_in / "survey.json").read_text(encoding="utf-8")),
+                local_in / "survey-local.json",
+            )
+            transcripts.scan_and_write(root, projects, repos)
+            interval = (
+                visibility.pending_root(visibility.NON_PUBLIC, root)
+                / "transcript-intervals.jsonl"
+            )
         manifest = build_dataset.run(
             root,
             public_in=public_in,
@@ -118,9 +142,9 @@ def rebuild(
             registry_path=registry_path,
             input_snapshot=first_id,
         )
-        same = (
-            manifest["source_hashes"] == first["source_hashes"]
-            and manifest["transcript_interval_sha256"]
+        same = manifest["source_hashes"] == first["source_hashes"] and (
+            projects is not None  # a rescan is meant to change the interval file
+            or manifest["transcript_interval_sha256"]
             == first["transcript_interval_sha256"]
         )
         # the hashes of the non-public raw folders are in manifest-local.json, never committed
diff --git a/src/superclaude/cli/estimate/transcripts.py b/src/superclaude/cli/estimate/transcripts.py
index 5f281c2fe..a976f6327 100644
--- a/src/superclaude/cli/estimate/transcripts.py
+++ b/src/superclaude/cli/estimate/transcripts.py
@@ -175,13 +175,10 @@ def adapter(context):
 adapters.register("transcript", adapter)
 
 
-def run(root=visibility.ROOT, projects=PROJECTS, survey_path=None):
-    """Scan the transcripts for the in-scope repositories and write the interval and coverage files."""
+def scan_and_write(root, projects, repos):
+    """Scan ``projects`` for ``repos``, sort the intervals and write the interval and coverage files into the
+    non-public pending folder of ``root``; return the coverage dict."""
     root = Path(root)
-    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
-    survey = json.loads(survey_path.read_text(encoding="utf-8"))
-    # the public survey names public repositories; the non-public ones are in the local file
-    repos, _ = scope_of(survey, root / "local" / "pending" / "survey-local.json")
     intervals, coverage = scan(projects, repos)
     intervals.sort(
         key=lambda i: (
@@ -208,6 +205,16 @@ def run(root=visibility.ROOT, projects=PROJECTS, survey_path=None):
     return coverage
 
 
+def run(root=visibility.ROOT, projects=PROJECTS, survey_path=None):
+    """Scan the transcripts for the in-scope repositories and write the interval and coverage files."""
+    root = Path(root)
+    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
+    survey = json.loads(survey_path.read_text(encoding="utf-8"))
+    # the public survey names public repositories; the non-public ones are in the local file
+    repos, _ = scope_of(survey, root / "local" / "pending" / "survey-local.json")
+    return scan_and_write(root, projects, repos)
+
+
 if __name__ == "__main__":
     for key, value in run().items():
         print(f"{key}: {value}")

diff --git a/tests/estimate/test_rebuild.py b/tests/estimate/test_rebuild.py
new file mode 100644
index 000000000..9cec903ae
--- /dev/null
+++ b/tests/estimate/test_rebuild.py
@@ -0,0 +1,227 @@
+"""``rebuild`` with and without a new scan of the session transcripts (--rescan-transcripts)."""
+
+import hashlib
+import json
+import shutil
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.estimate import adapters, classify_paths, rebuild, table
+from superclaude.cli.estimate import build_dataset as bd
+from superclaude.cli.estimate.cli import estimate_group
+from tests.estimate.test_build_dataset import PLAIN, POLICY_SRC
+from tests.estimate.test_classify_paths import SAMPLE
+from tests.estimate.test_records import REPO, claim, issue, make_raw, pr
+from tests.estimate.test_transcripts import MARKER, WT, line, write
+
+# Issue 1 is claimed at 2026-01-01T10:00:00Z and its pull request merges at 2026-01-02T00:00:00Z.
+NEW_TRANSCRIPT = [
+    line("2026-01-01T10:00:00Z", "user", f"{WT}/IronClaude/issue-1"),
+    line("2026-01-01T10:10:00Z", "assistant"),
+    line("2026-01-01T23:50:00Z", "user"),
+    line("2026-01-02T00:00:00Z", "assistant"),
+]
+
+
+def make_world(tmp_path):
+    """A finished first snapshot whose old interval file holds no event of issue 1, and a projects folder
+    with a transcript of issue 1 that was written after it."""
+    make_raw(
+        tmp_path,
+        [issue(1), issue(2)],
+        comments={1: [claim(11)], 2: [PLAIN]},
+        pulls=[pr(10, ref="issue-1")],
+    )
+    root = tmp_path / "estimation"
+    shutil.copy(POLICY_SRC, root / "policy.json")
+    (root / "policy-hash.txt").write_text(
+        f"{bd.sha256_bytes((root / 'policy.json').read_bytes())} initial freeze\n"
+    )
+    survey = {
+        "in_scope": [REPO],
+        "read_time": "2026-11-30T12:00:00Z",
+        "repositories": [
+            {"repository": REPO, "visibility": "public", "claim_issue_numbers": [1]}
+        ],
+    }
+    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
+    (root / "subsystems.json").write_text(json.dumps(SAMPLE, indent=2) + "\n")
+    old = adapters.make_interval(
+        "transcript",
+        REPO.lower() + "#2",
+        "2026-01-01T10:00:00Z",
+        "2026-01-01T10:10:00Z",
+        "s0",
+        "main",
+        "user",
+        "assistant",
+    )
+    interval = root / "local" / "pending" / "transcript-intervals.jsonl"
+    interval.parent.mkdir(parents=True, exist_ok=True)
+    interval.write_text(bd.jsonl([old], adapters.FIELDS))
+    bd.run(root, summary_dir=None, interval_path=interval)
+    first = bd.finalize(root)
+    projects = tmp_path / "projects"
+    write(projects, "-p", "a.jsonl", NEW_TRANSCRIPT)
+    return root, first, projects
+
+
+def tree(folder):
+    return {
+        p.relative_to(folder).as_posix(): p.read_bytes()
+        for p in sorted(Path(folder).rglob("*"))
+        if p.is_file()
+    }
+
+
+def coverage_of_issue_1(root, sid):
+    rows = [
+        json.loads(ln)
+        for ln in (root / "dataset" / sid / "dataset.jsonl").read_text().splitlines()
+    ]
+    (row,) = [r for r in rows if r["issue_number"] == 1]
+    return row["active_coverage"]
+
+
+def test_a_transcript_added_after_the_first_snapshot_makes_the_record_complete(
+    tmp_path,
+):
+    root, first, projects = make_world(tmp_path)
+    before = tree(root / "dataset" / first), tree(root / "local" / first)
+    assert coverage_of_issue_1(root, first) == "unavailable"
+    new = rebuild.rebuild(first, root, summary_dir=None, projects=projects)
+    assert coverage_of_issue_1(root, new) == "complete"
+    manifest = json.loads((root / "dataset" / new / "manifest.json").read_text())
+    first_manifest = json.loads(
+        (root / "dataset" / first / "manifest.json").read_text()
+    )
+    assert manifest["input_snapshot"] == first
+    assert (
+        manifest["transcript_interval_sha256"]
+        != first_manifest["transcript_interval_sha256"]
+    )
+    assert manifest["source_hashes"] == first_manifest["source_hashes"]
+    coverage = json.loads(
+        (root / "local" / new / "transcript-coverage.json").read_text()
+    )
+    assert coverage["intervals"] == 3 and coverage["transcript_files"] == 1
+    interval_file = root / "local" / new / "transcript-intervals.jsonl"
+    assert (
+        manifest["transcript_interval_sha256"]
+        == hashlib.sha256(interval_file.read_bytes()).hexdigest()
+    )
+    assert (tree(root / "dataset" / first), tree(root / "local" / first)) == before
+    assert not (root / "dataset" / "pending").exists()
+    assert not (root / "local" / "pending").exists()
+
+
+def test_without_the_flag_the_result_is_what_the_rebuild_gave_before(tmp_path):
+    root, first, projects = make_world(tmp_path)
+    twin = tmp_path / "twin"
+    shutil.copytree(root, twin)
+    new = rebuild.rebuild(first, root, summary_dir=None)
+    # the body of rebuild() before the flag existed, spelled out against the copy
+    public_in, local_in = twin / "dataset" / first, twin / "local" / first
+    registry_path = twin / "subsystems.json"
+    bd.run(
+        twin,
+        public_in=public_in,
+        local_in=local_in,
+        postprocess=rebuild.make_postprocess(
+            classify_paths.load_registry(registry_path), public_in, local_in
+        ),
+        summary_dir=None,
+        interval_path=local_in / "transcript-intervals.jsonl",
+        registry_path=registry_path,
+        input_snapshot=first,
+    )
+    expected = bd.finalize(twin)
+    table.run(twin / "dataset" / expected)
+    assert new == expected
+    assert tree(root / "dataset" / new) == tree(twin / "dataset" / expected)
+    assert tree(root / "local" / new) == tree(twin / "local" / expected)
+    assert coverage_of_issue_1(root, new) == "unavailable"
+    assert not (root / "local" / new / "transcript-coverage.json").exists()
+
+
+@pytest.mark.parametrize("with_flag", [False, True])
+def test_a_changed_raw_page_still_raises_and_leaves_no_pending_folder(
+    tmp_path, with_flag
+):
+    root, first, projects = make_world(tmp_path)
+    page = (
+        root
+        / "dataset"
+        / first
+        / "raw"
+        / REPO.replace("/", "__")
+        / "pull_detail"
+        / "pull-10.json"
+    )
+    changed = json.loads(page.read_text())
+    changed["title"] = "edited after the first snapshot"
+    text = json.dumps(changed)
+    page.write_text(text)  # the page and its hash agree, so only the tree hash differs
+    page.with_name(page.name + ".sha256").write_text(
+        hashlib.sha256(text.encode("utf-8")).hexdigest() + "\n"
+    )
+    with pytest.raises(rebuild.RebuildError, match="differ from the hashes"):
+        rebuild.rebuild(
+            first, root, summary_dir=None, projects=projects if with_flag else None
+        )
+    assert not (root / "dataset" / "pending").exists()
+    assert not (root / "local" / "pending").exists()
+
+
+def test_a_missing_projects_folder_stops_the_rescan_and_leaves_no_pending_folder(
+    tmp_path,
+):
+    root, first, _ = make_world(tmp_path)
+    with pytest.raises(rebuild.RebuildError, match="not a folder"):
+        rebuild.rebuild(first, root, summary_dir=None, projects=tmp_path / "nowhere")
+    assert not (root / "dataset" / "pending").exists()
+    assert not (root / "local" / "pending").exists()
+
+
+def test_a_failed_scan_leaves_no_pending_folder(tmp_path, monkeypatch):
+    root, first, projects = make_world(tmp_path)
+
+    def broken(root, projects, repos):
+        (root / "local" / "pending").mkdir(parents=True)
+        raise OSError("disk full")
+
+    monkeypatch.setattr(rebuild.transcripts, "scan_and_write", broken)
+    with pytest.raises(OSError):
+        rebuild.rebuild(first, root, summary_dir=None, projects=projects)
+    assert not (root / "local" / "pending").exists()
+
+
+def test_no_message_text_reaches_any_written_file(tmp_path):
+    root, first, projects = make_world(tmp_path)
+    rebuild.rebuild(first, root, summary_dir=None, projects=projects)
+    outputs = [p for p in root.rglob("*") if p.is_file()]
+    assert any(p.name == "transcript-intervals.jsonl" for p in outputs)
+    assert all(MARKER not in p.read_text(errors="replace") for p in outputs)
+    assert all("local" in p.parts for p in outputs if p.name.startswith("transcript"))
+
+
+def test_the_command_passes_the_projects_folder_only_with_the_flag(
+    tmp_path, monkeypatch
+):
+    calls = []
+    monkeypatch.setattr(
+        rebuild, "rebuild", lambda first, **kw: calls.append((first, kw)) or "abc"
+    )
+    runner = CliRunner()
+    plain = runner.invoke(estimate_group, ["rebuild", "f1"])
+    flagged = runner.invoke(
+        estimate_group,
+        ["rebuild", "f1", "--rescan-transcripts", "--projects", str(tmp_path)],
+    )
+    assert plain.exit_code == flagged.exit_code == 0
+    assert "new snapshot abc" in plain.output
+    assert calls == [("f1", {"projects": None}), ("f1", {"projects": str(tmp_path)})]
+    help_text = runner.invoke(estimate_group, ["rebuild", "--help"]).output
+    assert "--rescan-transcripts" in help_text and "--projects DIRECTORY" in help_text


Codegraph context
index_state: fresh
checked_at: 2026-12-03T20:32:18Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721
call codegraph only when index_state: fresh, never to widen scope
Q2b (codegraph_callers on rebuild plus Grep `\b<symbol>\b` floor; rows confirmed by Read of the call sites): dependents of the changed symbols that are NOT in the task's touched set, shown as context only.
- rebuild.rebuild: the new `projects` parameter is optional and last, so the existing calls stay valid: tests/estimate/test_build_dataset.py:503,546,574,583,599,602,607,617,621 (all `rebuild.rebuild(first, root, summary_dir=None)` forms) and .dev/estimation/tools/test_per_claim_cases.py:48 (`rebuild.rebuild(first, root, summary_dir=None)`); rebuild.py:181 (`__main__`, `rebuild(sys.argv[1])`).
- transcripts.run: signature unchanged (root, projects, survey_path); callers tests/estimate/test_transcripts.py:274,315,345,347 call `transcripts.run(root=root, projects=projects)`. transcripts.scan unchanged (tests/estimate/test_transcripts.py:55).
- transcripts.scan_and_write: new; its only callers are transcripts.run and rebuild.rebuild (both in the touched set).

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
