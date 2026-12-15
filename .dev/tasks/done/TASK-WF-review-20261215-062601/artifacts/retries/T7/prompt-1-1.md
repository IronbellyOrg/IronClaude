1aa202d5661b9bf491e7c19938cf4dc3d60968cc
Review one task for spec compliance.

Task brief: ## Task 7: Add the stub and finish subcommands for stub-first outputs

Depends on: Task 6

Add `stub <version> --dir <output-dir> --templates <skill base>/templates` and `finish <version> --dir <output-dir> --lineage <passed|failed|unverified>` to `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py`, with cases in `tests/skills/test_post_release_manifest.py`. `stub` copies the two templates into the output directory with `status: incomplete` (manifest) and `Status: incomplete` (report) and the version and tag filled in. If a `complete` manifest for this version already exists at the target, `stub` writes `post-release-manifest.json.new` and `post-release-report.md.new` instead and reports `mode=beside`; it never overwrites a finished manifest. `finish` checks that the manifest is valid JSON for this version, sets `status` to `complete` and the given `lineage`, replaces the report's first line with `Status: complete`, and moves any `.new` pair over the final names (`os.replace`, no delete). It refuses (`RESOLVE finish REFUSED reason=...`) when the manifest is missing, is not for this version or is invalid.

Acceptance criteria:
- Tests (failing first) cover: a stub left by an aborted run is not accepted as a baseline by `baseline`; a rerun of a finished version leaves the finished manifest byte-identical until `finish`; `finish` makes the manifest a baseline for the next higher version; `finish` refuses a manifest for another version and a broken file.
- Every output line of the script has the shape `RESOLVE <subcommand> <WORD> key=value ...`, checked by one parametrized test.

AC ids: T7.AC1, T7.AC2
T7.AC1 = Tests (failing first) cover: a stub left by an aborted run is not accepted as a baseline by `baseline`; a rerun of a finished version leaves the finished manifest byte-identical until `finish`; `finish` makes the manifest a baseline for the next higher version; `finish` refuses a manifest for another version and a broken file.
T7.AC2 = Every output line of the script has the shape `RESOLVE <subcommand> <WORD> key=value ...`, checked by one parametrized test.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: 1aa202d5661b9bf491e7c19938cf4dc3d60968cc
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
index fc27bf83d..d9ec4a063 100755
--- a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -10,9 +10,15 @@ re-derives by hand what this script decided.
                        default branch (read live), fetch, and is the tag on that branch?
   baseline <version> [--output <dir>] [--also <dir>]... [--default-branch <name>]
                        the highest earlier release whose manifest is a usable baseline
+  stub <version> --dir <output-dir> --templates <skill base>/templates
+                       the two output files, `incomplete`, before any scanning starts
+  finish <version> --dir <output-dir> --lineage <passed|failed|unverified>
+                       mark the pair `complete`; a rerun's `.new` pair replaces the old pair
 
 Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
 the tag is not local yet, that one tag (fetched without force, so a tag is never moved or deleted).
+`stub` and `finish` write only the two output files (and their `.new` pair) in `--dir`; a finished
+manifest is never overwritten, and nothing is deleted.
 
 Git is always called with an argument list, never through a shell, and with prompts off.
 """
@@ -295,6 +301,17 @@ def _repo_root():
     return Path(out.strip() if code == 0 and out.strip() else os.getcwd()).resolve()
 
 
+def _is_complete(data):
+    """A finished manifest: status `complete`, or no status key and schema_version 1.
+
+    Schema 1 had no status: it was written once, at the end of its run.
+    """
+    if "status" in data:
+        return data["status"] == "complete"
+    version = data.get("schema_version")
+    return version == 1 and not isinstance(version, bool)
+
+
 def _classify(path):
     """('ok', (order key, tag, generated_at)) or (the reason it is skipped, None)."""
     try:
@@ -306,13 +323,7 @@ def _classify(path):
     tag = data.get("tag")
     if not isinstance(tag, str) or not tag.strip():
         return "no_tag", None
-    if "status" in data:
-        eligible = data["status"] == "complete"
-    else:
-        # Schema 1 had no status: it was written once, at the end of its run.
-        version = data.get("schema_version")
-        eligible = version == 1 and not isinstance(version, bool)
-    if not eligible:
+    if not _is_complete(data):
         return "incomplete", None
     key = _tag_key(tag.strip())
     if key is None:
@@ -398,7 +409,169 @@ def cmd_baseline(args):
     emit("baseline", "FOUND", tag=info[1], path=shown(path), ties=len(group), **report)
 
 
-COMMANDS = {"tag": cmd_tag, "lineage": cmd_lineage, "baseline": cmd_baseline}
+# --- stub and finish ---------------------------------------------------------------------------
+
+REPORT_NAME = "post-release-report.md"
+LINEAGE_VALUES = ("passed", "failed", "unverified")
+_STUB_USAGE = "stub <version> --dir <output-dir> --templates <skill base>/templates"
+_FINISH_USAGE = (
+    "finish <version> --dir <output-dir> --lineage <passed|failed|unverified>"
+)
+
+
+def _parse(args, flags, usage_text):
+    """(the one positional, {flag: value}); every flag of `flags` is required, once."""
+    values, positional = {}, []
+    i = 0
+    while i < len(args):
+        arg = args[i]
+        if arg in flags:
+            if i + 1 >= len(args) or arg in values:
+                usage(usage_text)
+            values[arg] = args[i + 1]
+            i += 2
+        elif arg.startswith("--"):
+            usage(usage_text)
+        else:
+            positional.append(arg)
+            i += 1
+    if len(positional) != 1 or set(values) != set(flags):
+        usage(usage_text)
+    return positional[0], values
+
+
+def _read_manifest(path):
+    """The manifest as a dict, or None when the file is missing or is not a JSON object."""
+    try:
+        data = json.loads(path.read_text(encoding="utf-8"))
+    except (OSError, ValueError):
+        return None
+    return data if isinstance(data, dict) else None
+
+
+def _write_text(path, text):
+    """Write through a temporary file and os.replace, so a stop half way leaves no half file."""
+    temp = path.with_name(path.name + ".tmp")
+    temp.write_text(text, encoding="utf-8")
+    os.replace(temp, path)
+
+
+def _dump(data):
+    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"
+
+
+def _with_status(text, status):
+    """The report text with its first line set to `Status: <status>`."""
+    lines = text.splitlines(keepends=True)
+    first = f"Status: {status}\n"
+    if lines and lines[0].startswith("Status:"):
+        lines[0] = first
+    else:
+        lines.insert(0, first + "\n")
+    return "".join(lines)
+
+
+def cmd_stub(args):
+    version, opts = _parse(args, ("--dir", "--templates"), _STUB_USAGE)
+    out, templates = Path(opts["--dir"]), Path(opts["--templates"])
+    manifest_template = templates / MANIFEST_NAME
+    report_template = templates / REPORT_NAME
+    if not manifest_template.is_file() or not report_template.is_file():
+        emit("stub", "REFUSED", reason="template-missing")
+        return
+    template = _read_manifest(manifest_template)
+    if template is None:
+        emit("stub", "REFUSED", reason="template-invalid")
+        return
+    mode, final = "fresh", out / MANIFEST_NAME
+    if final.exists():
+        existing = _read_manifest(final)
+        if existing is None or existing.get("version") != version:
+            emit("stub", "REFUSED", reason="existing-manifest-not-replaceable")
+            return
+        if _is_complete(existing):
+            mode = "beside"  # a finished manifest is never overwritten, only replaced by finish
+        elif existing.get("status") != "incomplete":
+            emit("stub", "REFUSED", reason="existing-manifest-not-replaceable")
+            return
+    suffix = ".new" if mode == "beside" else ""
+    manifest = dict(template, version=version, tag=version)
+    manifest.update(status="incomplete", lineage="unverified")
+    report = report_template.read_text(encoding="utf-8")
+    for placeholder in ("`<version>`", "`<tag>`"):
+        report = report.replace(placeholder, f"`{version}`")
+    out.mkdir(parents=True, exist_ok=True)
+    manifest_path, report_path = (
+        out / (MANIFEST_NAME + suffix),
+        out / (REPORT_NAME + suffix),
+    )
+    _write_text(manifest_path, _dump(manifest))
+    _write_text(report_path, _with_status(report, "incomplete"))
+    emit(
+        "stub",
+        "CREATED",
+        version=version,
+        tag=version,
+        mode=mode,
+        manifest=manifest_path,
+        report=report_path,
+    )
+
+
+def cmd_finish(args):
+    version, opts = _parse(args, ("--dir", "--lineage"), _FINISH_USAGE)
+    lineage = opts["--lineage"]
+    if lineage not in LINEAGE_VALUES:
+        usage("--lineage must be one of passed|failed|unverified")
+    out = Path(opts["--dir"])
+    beside = (out / (MANIFEST_NAME + ".new")).exists()
+    suffix = ".new" if beside else ""
+    manifest_path, report_path = (
+        out / (MANIFEST_NAME + suffix),
+        out / (REPORT_NAME + suffix),
+    )
+    if not manifest_path.is_file():
+        emit("finish", "REFUSED", reason="manifest-missing")
+        return
+    data = _read_manifest(manifest_path)
+    tag = data.get("tag") if data else None
+    if data is None or not isinstance(tag, str) or not tag.strip():
+        emit("finish", "REFUSED", reason="manifest-invalid")
+        return
+    if data.get("version") != version:
+        emit("finish", "REFUSED", reason="manifest-other-version")
+        return
+    if not report_path.is_file():
+        emit("finish", "REFUSED", reason="report-missing")
+        return
+    data.update(status="complete", lineage=lineage)
+    # The report first and the manifest last: the manifest is what makes this run a baseline.
+    _write_text(
+        report_path,
+        _with_status(report_path.read_text(encoding="utf-8"), "complete"),
+    )
+    _write_text(manifest_path, _dump(data))
+    if beside:
+        os.replace(report_path, out / REPORT_NAME)
+        os.replace(manifest_path, out / MANIFEST_NAME)
+    emit(
+        "finish",
+        "DONE",
+        version=version,
+        lineage=lineage,
+        mode="beside" if beside else "inplace",
+        manifest=out / MANIFEST_NAME,
+        report=out / REPORT_NAME,
+    )
+
+
+COMMANDS = {
+    "tag": cmd_tag,
+    "lineage": cmd_lineage,
+    "baseline": cmd_baseline,
+    "stub": cmd_stub,
+    "finish": cmd_finish,
+}
 
 
 def entry(argv):
diff --git a/tests/skills/test_post_release_manifest.py b/tests/skills/test_post_release_manifest.py
index 7de8b1875..cd9823032 100644
--- a/tests/skills/test_post_release_manifest.py
+++ b/tests/skills/test_post_release_manifest.py
@@ -6,6 +6,7 @@ real git repositories; they are added with the script.
 """
 
 import json
+import re
 import subprocess
 import sys
 from pathlib import Path
@@ -15,10 +16,12 @@ import pytest
 from tests.skills.post_release_fixtures import (
     DEFAULT_BRANCH,
     SCRIPT,
+    TEMPLATES,
     env,
     git,
     make_repos,
     run_resolve,
+    snapshot,
 )
 
 _SKILL = (
@@ -245,6 +248,22 @@ def test_behind_counts_origin_commits_the_checkout_lacks(tmp_path):
     assert fields["tag"] == "v1.0.0"
 
 
+def test_baseline_writes_nothing(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(repos, ".dev/releases/a", tag="v1.0.0", status="complete")
+
+    def files():
+        return sorted(
+            (p.relative_to(repos.work).as_posix(), p.read_bytes())
+            for p in repos.work.rglob("*")
+            if p.is_file() and ".git" not in p.relative_to(repos.work).parts
+        )
+
+    before = (files(), snapshot(repos.work))
+    _baseline(repos, "v1.1.0", "--default-branch", DEFAULT_BRANCH)
+    assert (files(), snapshot(repos.work)) == before
+
+
 def test_behind_is_unknown_without_a_default_branch_or_a_tracking_ref(tmp_path):
     repos = make_repos(tmp_path)
     _put(repos, ".dev/releases/a", tag="v1.0.0", status="complete")
@@ -265,3 +284,217 @@ def test_baseline_with_a_wrong_argument_list_is_a_usage_error(tmp_path, args):
         capture_output=True,
     )
     assert result.returncode == 2 and "baseline <version>" in result.stderr
+
+
+# --- stub and finish: the output exists from the start and is complete only at the end -----------
+# (findings M2, M3: a run that stops half way leaves an `incomplete` stub, never a baseline)
+
+_MANIFEST_NAME = "post-release-manifest.json"
+_REPORT_NAME = "post-release-report.md"
+
+
+def _stub(repos, version, rel, templates=None):
+    args = ("stub", version, "--dir", rel, "--templates", str(templates or TEMPLATES))
+    sub, word, fields, code = run_resolve(repos.work, *args)
+    assert sub == "stub" and code == 0
+    return word, fields
+
+
+def _finish(repos, version, rel, lineage="passed"):
+    args = ("finish", version, "--dir", rel, "--lineage", lineage)
+    sub, word, fields, code = run_resolve(repos.work, *args)
+    assert sub == "finish" and code == 0
+    return word, fields
+
+
+def _read(repos, rel, name):
+    return (repos.work / rel / name).read_text(encoding="utf-8")
+
+
+def _finished(repos, rel, version, **extra):
+    """A finished manifest and report for `version`, as an earlier complete run left them."""
+    _put(repos, rel, tag=version, version=version, status="complete", **extra)
+    (repos.work / rel / _REPORT_NAME).write_text(
+        "Status: complete\n\nold body\n", encoding="utf-8"
+    )
+
+
+def test_stub_writes_an_incomplete_pair_with_version_and_tag_filled_in(tmp_path):
+    repos = make_repos(tmp_path)
+    word, fields = _stub(repos, "v1.1.0", "out")
+    assert word == "CREATED" and fields["mode"] == "fresh"
+    data = json.loads(_read(repos, "out", _MANIFEST_NAME))
+    assert data["schema_version"] == 2 and data["status"] == "incomplete"
+    assert data["lineage"] == "unverified"
+    assert data["version"] == data["tag"] == "v1.1.0"
+    report = _read(repos, "out", _REPORT_NAME)
+    assert report.splitlines()[0] == "Status: incomplete"
+    assert "`v1.1.0`" in report and "<version>" not in report.split("-->")[1]
+    # The template files are left alone.
+    assert json.loads(_MANIFEST.read_text(encoding="utf-8"))["version"].startswith("<")
+
+
+def test_a_stub_left_by_an_aborted_run_is_not_a_baseline(tmp_path):
+    repos = make_repos(tmp_path)
+    _stub(repos, "v1.1.0", ".dev/releases/v1.1.0")
+    word, fields = _baseline(repos, "v1.2.0")
+    assert word == "NONE" and fields["skipped_incomplete"] == "1"
+
+
+def test_finish_turns_the_stub_into_the_baseline_of_the_next_version(tmp_path):
+    repos = make_repos(tmp_path)
+    rel = ".dev/releases/v1.1.0"
+    _stub(repos, "v1.1.0", rel)
+    stub_lines = _read(repos, rel, _REPORT_NAME).splitlines()
+    word, fields = _finish(repos, "v1.1.0", rel, "failed")
+    assert word == "DONE" and fields["mode"] == "inplace"
+    data = json.loads(_read(repos, rel, _MANIFEST_NAME))
+    assert data["status"] == "complete" and data["lineage"] == "failed"
+    lines = _read(repos, rel, _REPORT_NAME).splitlines()
+    assert lines[0] == "Status: complete"
+    assert lines[1:] == stub_lines[1:]
+    word, fields = _baseline(repos, "v1.2.0")
+    assert word == "FOUND" and fields["tag"] == "v1.1.0"
+
+
+def test_a_rerun_of_a_finished_version_keeps_the_finished_manifest_until_finish(
+    tmp_path,
+):
+    repos = make_repos(tmp_path)
+    rel = ".dev/releases/v1.1.0"
+    _finished(repos, rel, "v1.1.0", marker="the finished one")
+    before = (_read(repos, rel, _MANIFEST_NAME), _read(repos, rel, _REPORT_NAME))
+    word, fields = _stub(repos, "v1.1.0", rel)
+    assert word == "CREATED" and fields["mode"] == "beside"
+    assert (
+        _read(repos, rel, _MANIFEST_NAME),
+        _read(repos, rel, _REPORT_NAME),
+    ) == before
+    assert (repos.work / rel / f"{_MANIFEST_NAME}.new").is_file()
+    assert (repos.work / rel / f"{_REPORT_NAME}.new").is_file()
+    # The finished manifest is still the baseline while the rerun is open.
+    word, _ = _baseline(repos, "v1.2.0")
+    assert word == "FOUND"
+    word, fields = _finish(repos, "v1.1.0", rel, "unverified")
+    assert word == "DONE" and fields["mode"] == "beside"
+    new = json.loads(_read(repos, rel, _MANIFEST_NAME))
+    assert new["status"] == "complete" and new["lineage"] == "unverified"
+    assert "marker" not in new
+    assert _read(repos, rel, _REPORT_NAME).splitlines()[0] == "Status: complete"
+    assert not (repos.work / rel / f"{_MANIFEST_NAME}.new").exists()
+    assert not (repos.work / rel / f"{_REPORT_NAME}.new").exists()
+
+
+def test_stub_leaves_an_earlier_incomplete_stub_replaceable(tmp_path):
+    repos = make_repos(tmp_path)
+    _stub(repos, "v1.1.0", "out")
+    word, fields = _stub(repos, "v1.1.0", "out")
+    assert word == "CREATED" and fields["mode"] == "fresh"
+
+
+@pytest.mark.parametrize(
+    "existing",
+    [
+        "{ broken",
+        json.dumps({"version": "v1.0.0", "tag": "v1.0.0", "status": "complete"}),
+    ],
+)
+def test_stub_refuses_to_replace_a_manifest_it_cannot_vouch_for(tmp_path, existing):
+    repos = make_repos(tmp_path)
+    _put_raw(repos, "out", existing)
+    word, fields = _stub(repos, "v1.1.0", "out")
+    assert word == "REFUSED" and fields["reason"] == "existing-manifest-not-replaceable"
+    assert _read(repos, "out", _MANIFEST_NAME) == existing
+    assert not (repos.work / "out" / _REPORT_NAME).exists()
+
+
+def test_stub_refuses_when_a_template_is_missing(tmp_path):
+    repos = make_repos(tmp_path)
+    word, fields = _stub(repos, "v1.1.0", "out", templates=repos.work / "no-templates")
+    assert word == "REFUSED" and fields["reason"] == "template-missing"
+    assert not (repos.work / "out").exists()
+
+
+def test_finish_refuses_a_manifest_that_is_missing_for_another_version_or_broken(
+    tmp_path,
+):
+    repos = make_repos(tmp_path)
+    word, fields = _finish(repos, "v1.1.0", "none-here")
+    assert word == "REFUSED" and fields["reason"] == "manifest-missing"
+    _stub(repos, "v1.0.0", "other")
+    before = _read(repos, "other", _MANIFEST_NAME)
+    word, fields = _finish(repos, "v1.1.0", "other")
+    assert word == "REFUSED" and fields["reason"] == "manifest-other-version"
+    assert _read(repos, "other", _MANIFEST_NAME) == before
+    _put_raw(repos, "broken", "{ broken")
+    word, fields = _finish(repos, "v1.1.0", "broken")
+    assert word == "REFUSED" and fields["reason"] == "manifest-invalid"
+    assert _read(repos, "broken", _MANIFEST_NAME) == "{ broken"
+    # A stub that lost its report is not finished either.
+    _stub(repos, "v1.1.0", "lost")
+    (repos.work / "lost" / _REPORT_NAME).rename(repos.work / "lost" / "moved.md")
+    word, fields = _finish(repos, "v1.1.0", "lost")
+    assert word == "REFUSED" and fields["reason"] == "report-missing"
+    assert json.loads(_read(repos, "lost", _MANIFEST_NAME))["status"] == "incomplete"
+
+
+def test_finish_with_an_unknown_lineage_is_a_usage_error(tmp_path):
+    repos = make_repos(tmp_path)
+    _stub(repos, "v1.1.0", "out")
+    args = ("finish", "v1.1.0", "--dir", "out", "--lineage", "maybe")
+    result = subprocess.run(
+        [sys.executable, str(SCRIPT), *args],
+        cwd=repos.work,
+        env=env(),
+        text=True,
+        capture_output=True,
+    )
+    assert result.returncode == 2 and "passed|failed|unverified" in result.stderr
+    assert json.loads(_read(repos, "out", _MANIFEST_NAME))["status"] == "incomplete"
+
+
+_LINE = re.compile(r"^RESOLVE (tag|lineage|baseline|stub|finish) [A-Z_]+( \S+=\S*)*$")
+
+
+def _every_subcommand_once(repos):
+    """The raw stdout of one call per subcommand, covering a decided and a refused answer."""
+    work = repos.work
+    repos.tag_seed("v1.1.0")
+    git(work, "fetch", "-q", "origin")
+    calls = [
+        ("tag", "v1.1.0"),
+        ("tag", "bad..name"),
+        ("lineage", "v1.1.0"),
+        ("lineage", "v9.9.9"),
+        ("baseline", "v1.1.0"),
+        ("stub", "v1.1.0", "--dir", "o", "--templates", str(TEMPLATES)),
+        ("stub", "v1.1.0", "--dir", "o", "--templates", "nowhere"),
+        ("baseline", "v1.2.0", "--output", "o"),
+        ("finish", "v1.1.0", "--dir", "o", "--lineage", "passed"),
+        ("finish", "v1.1.0", "--dir", "nothing", "--lineage", "passed"),
+        ("baseline", "v1.2.0", "--output", "o"),
+    ]
+    for call in calls:
+        result = subprocess.run(
+            [sys.executable, str(SCRIPT), *call],
+            cwd=work,
+            env=env(),
+            text=True,
+            capture_output=True,
+        )
+        assert result.returncode == 0, (call, result.stderr)
+        yield call, result.stdout
+
+
+def test_every_output_line_has_the_one_documented_shape(tmp_path):
+    repos = make_repos(tmp_path)
+    seen = set()
+    for call, stdout in _every_subcommand_once(repos):
+        assert stdout.count("\n") == 1, (call, stdout)
+        assert _LINE.match(stdout.rstrip("\n")), (call, stdout)
+        _, sub, word, *_rest = stdout.split()
+        assert sub == call[0]
+        seen.add((sub, word))
+    # The cases above really reached a decided and a refused or empty answer of each new word.
+    assert {("stub", "CREATED"), ("stub", "REFUSED"), ("finish", "DONE")} <= seen
+    assert {("finish", "REFUSED"), ("baseline", "NONE"), ("baseline", "FOUND")} <= seen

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
