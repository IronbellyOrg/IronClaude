5201371ea5012957cd72c417a9c4770099ccbbd3
Review one task for spec compliance.

Task brief: ## Task 6: Add the baseline subcommand and the manifest tests

Depends on: Task 2, Task 5

Add `baseline <version> [--output <dir>] [--also <dir>]... [--default-branch <name>]` to `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` and extend `tests/skills/test_post_release_manifest.py` (F-01). It reads `post-release-manifest.json` from `.dev/releases/**`, `docs/testing/**`, each `--also` directory and the `--output` directory (under the repository root of the current directory), and prints `RESOLVE baseline FOUND tag=<t> path=<p> ...` or `RESOLVE baseline NONE reason=...`. Eligibility: valid JSON that names a non-empty `tag` and has `status` `complete`, or no `status` key with `schema_version` 1. Tags are ordered as version numbers: an optional leading `v`, dotted numbers compared numerically with missing parts as zero, and a prerelease suffix such as `-rc.1` sorts below the same release and above the previous one (prerelease identifiers compare as semver does); a tag that does not parse is skipped and counted. Only a tag strictly below the version's is a candidate; the highest wins. Two manifests with the same tag: the later `generated_at` wins, then the path in text order, and the line reports `ties=<n>`. The line also reports `skipped_incomplete`, `skipped_no_tag`, `skipped_bad_json`, `skipped_unordered`, and `behind=<n|unknown>`: with `--default-branch`, the number of commits `refs/remotes/origin/<name>` has that `HEAD` lacks (git `rev-list --count HEAD..refs/remotes/origin/<name>`), so a search run from an old branch says that newer manifests may be missing.

Acceptance criteria:
- Tests (failing first) cover: an `incomplete` manifest is refused as a baseline while a `complete` one that records a red install and open gaps is accepted; a schema 1 manifest with no `status` is accepted; two manifests with one tag pick the later `generated_at`; `v6.2.0-rc.1` is below `v6.2.0` and above `v6.1.9`; a manifest only in a custom `--output` directory is found; a manifest with no `tag` and one with broken JSON are skipped and counted; a version equal to a manifest's tag is not a baseline for itself; `behind` is a positive number when the checkout lacks origin commits.
- The manifest template case of Task 2 lives in this test file and passes.

AC ids: T6.AC1, T6.AC2
T6.AC1 = Tests (failing first) cover: an `incomplete` manifest is refused as a baseline while a `complete` one that records a red install and open gaps is accepted; a schema 1 manifest with no `status` is accepted; two manifests with one tag pick the later `generated_at`; `v6.2.0-rc.1` is below `v6.2.0` and above `v6.1.9`; a manifest only in a custom `--output` directory is found; a manifest with no `tag` and one with broken JSON are skipped and counted; a version equal to a manifest's tag is not a baseline for itself; `behind` is a positive number when the checkout lacks origin commits.
T6.AC2 = The manifest template case of Task 2 lives in this test file and passes.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: 5201371ea5012957cd72c417a9c4770099ccbbd3
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
index 3f5dbc7d9..fc27bf83d 100755
--- a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -8,16 +8,21 @@ re-derives by hand what this script decided.
   tag <version>        read-only: is the tag the published tag (local and origin, by commit)?
   lineage <version> [--refresh]
                        default branch (read live), fetch, and is the tag on that branch?
+  baseline <version> [--output <dir>] [--also <dir>]... [--default-branch <name>]
+                       the highest earlier release whose manifest is a usable baseline
 
-Writes: `tag` writes nothing. `lineage` writes only remote-tracking refs and, when the tag is not
-local yet, that one tag (fetched without force, so a tag is never moved or deleted).
+Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
+the tag is not local yet, that one tag (fetched without force, so a tag is never moved or deleted).
 
 Git is always called with an argument list, never through a shell, and with prompts off.
 """
 
+import json
 import os
+import re
 import subprocess
 import sys
+from pathlib import Path
 
 MAX_SIMILAR = 10
 
@@ -251,7 +256,149 @@ def cmd_lineage(args):
     emit("lineage", result, **out)
 
 
-COMMANDS = {"tag": cmd_tag, "lineage": cmd_lineage}
+# --- baseline ----------------------------------------------------------------------------------
+
+MANIFEST_NAME = "post-release-manifest.json"
+_TAG_RE = re.compile(
+    r"^v?(\d+(?:\.\d+)*)(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?(?:\+[0-9A-Za-z.-]+)?$"
+)
+_BASELINE_USAGE = (
+    "baseline <version> [--output <dir>] [--also <dir>]... [--default-branch <name>]"
+)
+
+
+def _tag_key(tag):
+    """Sort key of a version tag, or None when it does not parse (semver precedence).
+
+    An optional leading `v`; dotted numbers compared as numbers with missing parts as zero; a
+    prerelease sorts below the same release, and its dotted identifiers compare as semver says
+    (numeric ones as numbers and below the others). Build metadata (`+...`) is ignored.
+    """
+    match = _TAG_RE.match(tag)
+    if not match:
+        return None
+    numbers = [int(part) for part in match.group(1).split(".")]
+    while numbers and numbers[-1] == 0:
+        numbers.pop()
+    pre = match.group(2)
+    if pre is None:
+        return (tuple(numbers), 1, ())
+    ids = tuple(
+        (0, int(item), "") if item.isdigit() else (1, 0, item)
+        for item in pre.split(".")
+    )
+    return (tuple(numbers), 0, ids)
+
+
+def _repo_root():
+    code, out, _ = git("rev-parse", "--show-toplevel")
+    return Path(out.strip() if code == 0 and out.strip() else os.getcwd()).resolve()
+
+
+def _classify(path):
+    """('ok', (order key, tag, generated_at)) or (the reason it is skipped, None)."""
+    try:
+        data = json.loads(path.read_text(encoding="utf-8"))
+    except (OSError, ValueError):
+        return "bad_json", None
+    if not isinstance(data, dict):
+        return "bad_json", None
+    tag = data.get("tag")
+    if not isinstance(tag, str) or not tag.strip():
+        return "no_tag", None
+    if "status" in data:
+        eligible = data["status"] == "complete"
+    else:
+        # Schema 1 had no status: it was written once, at the end of its run.
+        version = data.get("schema_version")
+        eligible = version == 1 and not isinstance(version, bool)
+    if not eligible:
+        return "incomplete", None
+    key = _tag_key(tag.strip())
+    if key is None:
+        return "unordered", None
+    return "ok", (key, tag.strip(), str(data.get("generated_at") or ""))
+
+
+def _behind(branch):
+    """Commits `refs/remotes/origin/<branch>` has that HEAD lacks, or 'unknown'."""
+    if not branch:
+        return "unknown"
+    code, out, _ = git("rev-list", "--count", f"HEAD..refs/remotes/origin/{branch}")
+    return out.strip() if code == 0 and out.strip().isdigit() else "unknown"
+
+
+def cmd_baseline(args):
+    version = output = branch = None
+    also = []
+    i = 0
+    while i < len(args):
+        arg = args[i]
+        if arg in ("--output", "--also", "--default-branch"):
+            if i + 1 >= len(args):
+                usage(_BASELINE_USAGE)
+            value = args[i + 1]
+            i += 2
+            if arg == "--also":
+                also.append(value)
+            elif arg == "--output":
+                output = value
+            else:
+                branch = value
+        elif arg.startswith("--") or version is not None:
+            usage(_BASELINE_USAGE)
+        else:
+            version = arg
+            i += 1
+    if version is None:
+        usage(_BASELINE_USAGE)
+    root = _repo_root()
+    places = [root / ".dev" / "releases", root / "docs" / "testing"]
+    places += [Path(d) for d in also + ([output] if output else [])]
+    found = {}
+    for place in places:
+        if place.is_dir():
+            for path in place.rglob(MANIFEST_NAME):
+                if path.is_file():
+                    found[path.resolve()] = path.resolve()
+
+    def shown(path):
+        try:
+            return path.relative_to(root).as_posix()
+        except ValueError:
+            return str(path)
+
+    counts = {"incomplete": 0, "no_tag": 0, "bad_json": 0, "unordered": 0}
+    candidates = []
+    for path in sorted(found, key=shown):
+        kind, info = _classify(path)
+        if kind == "ok":
+            candidates.append((path, info))
+        else:
+            counts[kind] += 1
+    report = {f"skipped_{name}": number for name, number in counts.items()}
+    report["behind"] = _behind(branch)
+    limit = _tag_key(version)
+    if limit is None:
+        emit("baseline", "NONE", reason="bad-version", **report)
+        return
+    below = [(p, info) for p, info in candidates if info[0] < limit]
+    if not below:
+        reason = (
+            "no-manifest"
+            if not found
+            else ("none-eligible" if not candidates else "none-below")
+        )
+        emit("baseline", "NONE", reason=reason, **report)
+        return
+    top = max(info[0] for _, info in below)
+    group = [(p, info) for p, info in below if info[0] == top]
+    # `below` is in path order and max keeps the first of equals: later generated_at, then path.
+    path, info = max(group, key=lambda item: item[1][2])
+    emit("baseline", "FOUND", tag=info[1], path=shown(path), ties=len(group), **report)
+
+
+COMMANDS = {"tag": cmd_tag, "lineage": cmd_lineage, "baseline": cmd_baseline}
 
 
 def entry(argv):
diff --git a/tests/skills/test_post_release_manifest.py b/tests/skills/test_post_release_manifest.py
index 28551e322..7de8b1875 100644
--- a/tests/skills/test_post_release_manifest.py
+++ b/tests/skills/test_post_release_manifest.py
@@ -6,8 +6,21 @@ real git repositories; they are added with the script.
 """
 
 import json
+import subprocess
+import sys
 from pathlib import Path
 
+import pytest
+
+from tests.skills.post_release_fixtures import (
+    DEFAULT_BRANCH,
+    SCRIPT,
+    env,
+    git,
+    make_repos,
+    run_resolve,
+)
+
 _SKILL = (
     Path(__file__).resolve().parents[2]
     / "src"
@@ -52,3 +65,203 @@ def test_report_template_first_line_is_the_run_status():
 
 def test_report_template_keeps_the_never_assume_an_owner_line():
     assert "never assume an owner/name" in _REPORT.read_text(encoding="utf-8")
+
+
+# --- baseline: which earlier manifest the next run diffs against (findings M2, M3, M9) ------------
+
+
+def _put(repos, rel, **manifest):
+    """Write a manifest under the work clone; `manifest` becomes its JSON object."""
+    path = repos.work / rel / "post-release-manifest.json"
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(json.dumps(manifest), encoding="utf-8")
+    return path
+
+
+def _put_raw(repos, rel, text):
+    path = repos.work / rel / "post-release-manifest.json"
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(text, encoding="utf-8")
+
+
+def _baseline(repos, version, *extra):
+    sub, word, fields, code = run_resolve(repos.work, "baseline", version, *extra)
+    assert sub == "baseline" and code == 0
+    return word, fields
+
+
+def _rel(repos, fields):
+    return Path(fields["path"]).as_posix().removeprefix(repos.work.as_posix() + "/")
+
+
+def test_incomplete_manifest_is_refused_as_a_baseline(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(repos, ".dev/releases/a", tag="v1.0.0", status="incomplete", schema_version=2)
+    word, fields = _baseline(repos, "v1.1.0")
+    assert word == "NONE"
+    assert fields["skipped_incomplete"] == "1"
+
+
+def test_complete_manifest_with_red_install_and_open_gaps_is_accepted(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(
+        repos,
+        ".dev/releases/a",
+        tag="v1.0.0",
+        status="complete",
+        schema_version=2,
+        lineage="failed",
+        workstreams={
+            "A_user_docs": {"gaps": ["no guide for flag x"]},
+            "C_install_deploy": {"e2e": {"ran": True, "result": "failed"}},
+        },
+    )
+    word, fields = _baseline(repos, "v1.1.0")
+    assert word == "FOUND" and fields["tag"] == "v1.0.0"
+    assert _rel(repos, fields) == ".dev/releases/a/post-release-manifest.json"
+
+
+def test_schema_one_manifest_with_no_status_is_accepted(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(repos, "docs/testing/old", tag="v1.0.0", schema_version=1)
+    word, fields = _baseline(repos, "v1.1.0")
+    assert word == "FOUND" and fields["tag"] == "v1.0.0"
+
+
+def test_manifest_without_status_and_not_schema_one_is_not_a_baseline(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(repos, ".dev/releases/a", tag="v1.0.0", schema_version=2)
+    word, fields = _baseline(repos, "v1.1.0")
+    assert word == "NONE" and fields["skipped_incomplete"] == "1"
+
+
+def test_two_manifests_with_one_tag_pick_the_later_generated_at(tmp_path):
+    repos = make_repos(tmp_path)
+    kw = dict(tag="v1.0.0", status="complete", schema_version=2)
+    _put(repos, ".dev/releases/a", generated_at="2026-01-01T00:00:00Z", **kw)
+    _put(repos, ".dev/releases/b", generated_at="2026-02-01T00:00:00Z", **kw)
+    word, fields = _baseline(repos, "v1.1.0")
+    assert word == "FOUND" and fields["ties"] == "2"
+    assert _rel(repos, fields) == ".dev/releases/b/post-release-manifest.json"
+
+
+def test_same_tag_and_same_time_falls_back_to_the_path_in_text_order(tmp_path):
+    repos = make_repos(tmp_path)
+    kw = dict(tag="v1.0.0", status="complete", generated_at="2026-01-01T00:00:00Z")
+    _put(repos, ".dev/releases/b", **kw)
+    _put(repos, ".dev/releases/a", **kw)
+    word, fields = _baseline(repos, "v1.1.0")
+    assert _rel(repos, fields) == ".dev/releases/a/post-release-manifest.json"
+
+
+def test_prerelease_sorts_below_its_release_and_above_the_release_before(tmp_path):
+    repos = make_repos(tmp_path)
+    for rel, tag in (("p", "v6.1.9"), ("q", "v6.2.0-rc.1")):
+        _put(repos, f".dev/releases/{rel}", tag=tag, status="complete")
+    word, fields = _baseline(repos, "v6.2.0")
+    assert word == "FOUND" and fields["tag"] == "v6.2.0-rc.1"
+    # The rc is not a baseline for itself, and the release before it is.
+    word, fields = _baseline(repos, "v6.2.0-rc.1")
+    assert word == "FOUND" and fields["tag"] == "v6.1.9"
+
+
+def test_a_release_is_not_a_baseline_for_its_own_prerelease(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(repos, ".dev/releases/a", tag="v6.2.0", status="complete")
+    word, _ = _baseline(repos, "v6.2.0-rc.1")
+    assert word == "NONE"
+
+
+def test_tags_are_ordered_as_numbers_not_as_text(tmp_path):
+    repos = make_repos(tmp_path)
+    for rel, tag in (("a", "v1.9.0"), ("b", "v1.10.0"), ("c", "1.2")):
+        _put(repos, f".dev/releases/{rel}", tag=tag, status="complete")
+    word, fields = _baseline(repos, "v1.11.0")
+    assert fields["tag"] == "v1.10.0"
+    # A missing part counts as zero: 1.2 equals 1.2.0, so it is not below v1.2.0.
+    word, fields = _baseline(repos, "v1.2.0")
+    assert word == "NONE"
+
+
+def test_manifest_only_in_a_custom_output_directory_is_found(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(repos, "elsewhere/out", tag="v1.0.0", status="complete")
+    word, _ = _baseline(repos, "v1.1.0")
+    assert word == "NONE"
+    word, fields = _baseline(repos, "v1.1.0", "--output", "elsewhere/out")
+    assert word == "FOUND" and fields["tag"] == "v1.0.0"
+    word, fields = _baseline(repos, "v1.1.0", "--also", "elsewhere/out")
+    assert word == "FOUND"
+
+
+def test_no_tag_and_broken_json_are_skipped_and_counted(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(repos, ".dev/releases/a", status="complete")
+    _put(repos, ".dev/releases/b", tag="", status="complete")
+    _put_raw(repos, ".dev/releases/c", "{ not json")
+    _put_raw(repos, ".dev/releases/d", "[1, 2]")
+    _put(repos, ".dev/releases/e", tag="nightly", status="complete")
+    _put(repos, ".dev/releases/f", tag="v1.0.0", status="complete")
+    word, fields = _baseline(repos, "v1.1.0")
+    assert word == "FOUND" and fields["tag"] == "v1.0.0"
+    assert fields["skipped_no_tag"] == "2"
+    assert fields["skipped_bad_json"] == "2"
+    assert fields["skipped_unordered"] == "1"
+    assert fields["skipped_incomplete"] == "0"
+
+
+def test_a_version_equal_to_a_manifest_tag_is_not_a_baseline_for_itself(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(repos, ".dev/releases/a", tag="v1.1.0", status="complete")
+    _put(repos, ".dev/releases/b", tag="v1.2.0", status="complete")
+    word, fields = _baseline(repos, "v1.1.0")
+    assert word == "NONE"
+    assert "reason" in fields
+
+
+def test_nothing_found_says_so_with_a_reason(tmp_path):
+    repos = make_repos(tmp_path)
+    word, fields = _baseline(repos, "v1.1.0")
+    assert word == "NONE" and fields["reason"] == "no-manifest"
+
+
+def test_a_version_that_is_not_a_version_number_is_reported(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(repos, ".dev/releases/a", tag="v1.0.0", status="complete")
+    word, fields = _baseline(repos, "next")
+    assert word == "NONE" and fields["reason"] == "bad-version"
+
+
+def test_behind_counts_origin_commits_the_checkout_lacks(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(repos, ".dev/releases/a", tag="v1.0.0", status="complete")
+    _, fields = _baseline(repos, "v1.1.0", "--default-branch", DEFAULT_BRANCH)
+    assert fields["behind"] == "0"
+    repos.commit(repos.seed, "b.txt")
+    repos.push_seed()
+    git(repos.work, "fetch", "-q", "origin")
+    _, fields = _baseline(repos, "v1.1.0", "--default-branch", DEFAULT_BRANCH)
+    assert fields["behind"] == "1"
+    assert fields["tag"] == "v1.0.0"
+
+
+def test_behind_is_unknown_without_a_default_branch_or_a_tracking_ref(tmp_path):
+    repos = make_repos(tmp_path)
+    _put(repos, ".dev/releases/a", tag="v1.0.0", status="complete")
+    _, fields = _baseline(repos, "v1.1.0")
+    assert fields["behind"] == "unknown"
+    _, fields = _baseline(repos, "v1.1.0", "--default-branch", "no-such-branch")
+    assert fields["behind"] == "unknown"
+
+
+@pytest.mark.parametrize("args", [(), ("--output",), ("a", "b")])
+def test_baseline_with_a_wrong_argument_list_is_a_usage_error(tmp_path, args):
+    repos = make_repos(tmp_path)
+    result = subprocess.run(
+        [sys.executable, str(SCRIPT), "baseline", *args],
+        cwd=repos.work,
+        env=env(),
+        text=True,
+        capture_output=True,
+    )
+    assert result.returncode == 2 and "baseline <version>" in result.stderr
diff --git a/tests/skills/test_post_release_resolve.py b/tests/skills/test_post_release_resolve.py
index 6202e3dfb..ece2d9553 100644
--- a/tests/skills/test_post_release_resolve.py
+++ b/tests/skills/test_post_release_resolve.py
@@ -7,6 +7,7 @@ No network is used. The tests that came first in the history failed with "script
 
 import importlib.util
 import re
+import sys
 
 import pytest
 
@@ -338,6 +339,9 @@ def test_a_tag_that_is_not_local_after_the_fetch_stops_the_run(
     git(repos.seed, "checkout", "-q", "--detach")
     repos.commit(repos.seed, "loose.txt")
     repos.tag_seed("v3.0.0")
+    # No bytecode into the skill folder: a .pyc there is a binary file in the tree that the
+    # text sweeps of the skill tests read.
+    monkeypatch.setattr(sys, "dont_write_bytecode", True)
     spec = importlib.util.spec_from_file_location("resolve_under_test", SCRIPT)
     module = importlib.util.module_from_spec(spec)
     spec.loader.exec_module(module)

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
