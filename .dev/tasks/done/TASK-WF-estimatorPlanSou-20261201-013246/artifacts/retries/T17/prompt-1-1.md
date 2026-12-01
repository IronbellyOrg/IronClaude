c9b087a7dbc4798d1aff372d19390aba53b74f80
Review one task for spec compliance.

Task brief: ## Task 17: Write the `estimate collect` command for shadow records

Depends on: Task 15

Add `collect` to `src/superclaude/cli/estimate/cli.py` with a module `src/superclaude/cli/estimate/collect.py`: it copies every `result.json` from the checkout it runs in and from each worktree path listed by `orca worktree list` (read-only; an unavailable `orca` is reported and skipped) into `.dev/estimation/shadow/<owner>-<repo>-<n>-<run-id>.json`, never overwriting a file, and adds the actual merged paths when the issue has closed (read-only `gh api ... --method GET` with the repository named). Records are plain JSON, one per run, never edited. `.dev/estimation/shadow/` is already ignored by `.dev/estimation/.gitignore` (Task 1) until Clay decides whether shadow records are tracked (design section 10 names that as Clay's call). This task does not edit `refs/estimate.md`: outside its constants block it must stay byte-identical from Task 7 on.

Acceptance criteria:
- T17.AC1: Tests in `tests/estimate/test_collect.py` pass for: copying from two fake worktrees, skipping a missing `orca`, refusing to overwrite an existing record, adding the merged paths for a closed issue with a fake `gh`, and the file name pattern.
- T17.AC2: `uv run superclaude estimate collect --help` exits 0, `tests/cli/test_estimate_registered.py` lists `collect` and `build-table`, and `tests/estimate/test_gh_calls.py` covers the new calls (repository named, `--method GET`, no mutation).
- T17.AC3: `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass.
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
Start sha: c9b087a7dbc4798d1aff372d19390aba53b74f80
Diff against the start snapshot: diff --git a/src/superclaude/cli/estimate/cli.py b/src/superclaude/cli/estimate/cli.py
index e4eafd5a4..f51bc7eee 100644
--- a/src/superclaude/cli/estimate/cli.py
+++ b/src/superclaude/cli/estimate/cli.py
@@ -13,6 +13,7 @@ import click
 from superclaude.cli.estimate import (
     acquire,
     build_dataset,
+    collect,
     estimate_table,
     rebuild,
     survey,
@@ -85,6 +86,27 @@ def table_command(folder: str) -> None:
     )
 
 
+@estimate_group.command("collect")
+@click.option(
+    "--root",
+    default=str(visibility.ROOT),
+    show_default=True,
+    type=click.Path(file_okay=False),
+    help="Estimation root; records go to <root>/shadow/.",
+)
+@click.option(
+    "--checkout",
+    "checkouts",
+    multiple=True,
+    type=click.Path(exists=True, file_okay=False),
+    help="Another checkout to read besides this one and the orca worktrees.",
+)
+def collect_command(root: str, checkouts: tuple[str, ...]) -> None:
+    """Copy the shadow records of claims into <root>/shadow/ (never overwrites)."""
+    for line in collect.run(root, checkouts)["lines"]:
+        click.echo(line)
+
+
 @estimate_group.command("build-table")
 @click.option(
     "--snapshot",
diff --git a/src/superclaude/cli/estimate/collect.py b/src/superclaude/cli/estimate/collect.py
new file mode 100644
index 000000000..e4973ac79
--- /dev/null
+++ b/src/superclaude/cli/estimate/collect.py
@@ -0,0 +1,347 @@
+"""Collect the shadow records of the claim estimate (design section 7).
+
+Each claim writes ``<D>/estimate/<run-id>/result.json`` with ``<D>`` =
+``.dev/issues/<N>/``. ``run`` copies every such file found in the checkout it runs
+in, in each extra checkout named by the caller and in each worktree path listed by
+``orca worktree list --json`` into
+``<root>/shadow/<owner>-<repo>-<n>-<run-id>.json`` (owner and repo in lower case).
+
+A shadow file is never overwritten, never edited and never deleted. When the issue
+is closed and the file is new, the actual merged paths are added to the copied JSON
+(``merged_paths``, ``merged_prs``, ``merged_paths_read_at``) from read-only GitHub
+calls (``--method GET``, repository named). A GitHub read that fails leaves the
+record as copied and the reason is reported; it never fails the run.
+
+Everything else is read-only too: ``git rev-parse --show-toplevel``, ``git -C
+<checkout> remote get-url origin`` and ``orca worktree list --json``.
+"""
+
+from __future__ import annotations
+
+import json
+import re
+import subprocess
+import time
+from datetime import datetime, timezone
+from pathlib import Path
+
+from superclaude.cli.estimate import acquire, records, survey, visibility
+
+MERGED_KEYS = ("merged_paths", "merged_prs", "merged_paths_read_at")
+PER_PAGE = acquire.PER_PAGE
+MAX_PAGES = acquire.MAX_PAGES
+ORCA_LIMIT = 1000  # rows asked of `orca worktree list`; a longer list would be cut
+
+_NAME = r"[A-Za-z0-9._-]+"
+# The same accepted forms as parse_origin_url in the skill script origin_repo.py
+# (a test compares the two).
+_ORIGIN_PATTERNS = (
+    re.compile(rf"^https://github\.com/(?P<owner>{_NAME})/(?P<repo>{_NAME})/?$"),
+    re.compile(rf"^git@github\.com:(?P<owner>{_NAME})/(?P<repo>{_NAME})/?$"),
+)
+_RUN_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
+
+
+class CollectError(Exception):
+    """A read that cannot be completed; its text is the reported reason."""
+
+
+class OrcaUnavailable(Exception):
+    """``orca worktree list`` cannot be read; its text is the reported reason."""
+
+
+def parse_origin_url(url):
+    """Return ``owner/repo`` for a GitHub origin URL, else ``None``."""
+    for pattern in _ORIGIN_PATTERNS:
+        match = pattern.match((url or "").strip())
+        if match:
+            owner, repo = match.group("owner"), match.group("repo")
+            if repo.endswith(".git"):
+                repo = repo[: -len(".git")]
+            if not repo or owner in (".", "..") or repo in (".", ".."):
+                return None
+            return f"{owner}/{repo}"
+    return None
+
+
+def _run_git(args):
+    """Run a read-only git command; return (returncode, stdout)."""
+    try:
+        proc = subprocess.run(args, capture_output=True, text=True, timeout=60)
+    except (OSError, subprocess.SubprocessError):
+        return 1, ""
+    return proc.returncode, proc.stdout
+
+
+def parse_orca_paths(text):
+    """Worktree paths of the JSON ``orca worktree list --json`` printed.
+
+    The rows are ``result.worktrees``; each row names its folder in ``path`` (or
+    ``git.path``). A row without a path is ignored.
+    """
+    try:
+        data = json.loads(text)
+    except ValueError as exc:
+        raise OrcaUnavailable("output is not JSON") from exc
+    if isinstance(data, dict) and isinstance(data.get("result"), (dict, list)):
+        data = data["result"]
+    if isinstance(data, dict):
+        data = data.get("worktrees")
+    if not isinstance(data, list):
+        raise OrcaUnavailable("output has no worktree list")
+    paths = []
+    for row in data:
+        if not isinstance(row, dict):
+            continue
+        path = row.get("path") or (row.get("git") or {}).get("path")
+        if isinstance(path, str) and path:
+            paths.append(path)
+    return paths
+
+
+def _orca_paths():
+    try:
+        proc = subprocess.run(
+            ["orca", "worktree", "list", "--json", "--limit", str(ORCA_LIMIT)],
+            capture_output=True,
+            text=True,
+            timeout=60,
+        )
+    except FileNotFoundError as exc:
+        raise OrcaUnavailable("orca is not installed") from exc
+    except (OSError, subprocess.SubprocessError) as exc:
+        raise OrcaUnavailable(str(exc)[:200] or "orca could not run") from exc
+    if proc.returncode != 0:
+        first = (proc.stderr or proc.stdout or "").strip().splitlines()[:1]
+        raise OrcaUnavailable(f"exit {proc.returncode} {' '.join(first)}"[:200])
+    return parse_orca_paths(proc.stdout)
+
+
+def _same_record(existing, source):
+    """True when ``existing`` is ``source`` or ``source`` plus the merged keys."""
+    if existing == source:
+        return True
+    try:
+        old, new = json.loads(existing), json.loads(source)
+    except ValueError:
+        return False
+    if not isinstance(old, dict) or not isinstance(new, dict):
+        return False
+    return {k: v for k, v in old.items() if k not in MERGED_KEYS} == new
+
+
+def _pages(gh, path):
+    items = []
+    for page in range(1, MAX_PAGES + 1):
+        data = gh.json(
+            [
+                "gh",
+                "api",
+                path,
+                "--method",
+                "GET",
+                "-f",
+                f"per_page={PER_PAGE}",
+                "-f",
+                f"page={page}",
+            ]
+        )
+        if not isinstance(data, list):
+            raise CollectError(f"{path}: expected a list")
+        items.extend(item for item in data if isinstance(item, dict))
+        if len(data) < PER_PAGE:
+            return items
+    raise CollectError(f"{path}: more than {MAX_PAGES} pages")
+
+
+def _cross_referenced_pulls(repo, events):
+    found = set()
+    for event in events:
+        issue = (event.get("source") or {}).get("issue") or {}
+        origin = (issue.get("repository") or {}).get("full_name") or repo
+        if (
+            event.get("event") == "cross-referenced"
+            and "pull_request" in issue
+            and isinstance(issue.get("number"), int)
+            and origin.lower() == repo.lower()
+        ):
+            found.add(issue["number"])
+    return found
+
+
+def read_merged(gh, repo, number):
+    """Return ``(extra keys or None, note)`` for issue ``number`` of ``repo``.
+
+    ``None`` with an empty note means the issue is open. Raises ``CollectError`` or a
+    survey error when a read fails or is incomplete.
+    """
+    issue = gh.json(["gh", "api", f"repos/{repo}/issues/{number}", "--method", "GET"])
+    if not isinstance(issue, dict):
+        raise CollectError("the issue answer is not an object")
+    if issue.get("state") != "closed":
+        return None, ""
+    events = _pages(gh, f"repos/{repo}/issues/{number}/timeline")
+    candidates = _cross_referenced_pulls(repo, events)
+    prs, paths = [], set()
+    for pr_number in sorted(candidates):
+        pr = gh.json(
+            ["gh", "api", f"repos/{repo}/pulls/{pr_number}", "--method", "GET"]
+        )
+        if not isinstance(pr, dict) or not pr.get("merged_at"):
+            continue
+        pr = {**pr, "number": pr_number}
+        if not records.link_channels(
+            number, repo, pr, issue.get("closed_at"), candidates
+        ):
+            continue
+        files = _pages(gh, f"repos/{repo}/pulls/{pr_number}/files")
+        declared = pr.get("changed_files") or 0
+        if len(files) < declared or declared >= acquire.FILES_CAP:
+            raise CollectError(
+                f"pull request #{pr_number}: {len(files)} of {declared} files listed"
+            )
+        prs.append(pr_number)
+        paths.update(f["filename"] for f in files if isinstance(f.get("filename"), str))
+    if not prs:
+        return None, "closed, no linked merged pull request found"
+    return {"merged_paths": sorted(paths), "merged_prs": prs}, ""
+
+
+def _bound(root):
+    try:
+        return survey.retry_bound(root)
+    except (OSError, ValueError, KeyError, TypeError):
+        return 1
+
+
+def _issue_number(result_file):
+    folder = result_file.parent.parent.parent.name
+    return str(int(folder)) if folder.isdigit() else None
+
+
+def _find_records(checkout):
+    pattern = ".dev/issues/*/estimate/*/result.json"
+    return sorted(p for p in Path(checkout).glob(pattern) if p.is_file())
+
+
+def _checkouts(extra, git, orca, lines, counts):
+    """The distinct checkout folders to read: this one, ``extra``, then orca's."""
+    found = []
+    rc, top = git(["git", "rev-parse", "--show-toplevel"])
+    if rc == 0 and top.strip():
+        found.append(top.strip())
+    else:
+        lines.append("skipped .: not inside a git checkout")
+        counts["skipped"] += 1
+    found.extend(str(p) for p in extra)
+    try:
+        found.extend(orca())
+    except OrcaUnavailable as exc:
+        lines.append(f"orca unavailable: {exc}")
+    seen, out = set(), []
+    for path in found:
+        key = str(Path(path).resolve())
+        if key not in seen:
+            seen.add(key)
+            out.append(Path(path))
+    return out
+
+
+def run(
+    root=visibility.ROOT,
+    extra_checkouts=(),
+    *,
+    orca=None,
+    git=None,
+    runner=None,
+    sleeper=time.sleep,
+    clock=None,
+    bound=None,
+):
+    """Collect the shadow records; return ``{"lines": [...], "new", ...}``.
+
+    ``orca`` returns the worktree paths (or raises ``OrcaUnavailable``), ``git`` and
+    ``runner`` are the read-only git and gh runners (each takes an argument list and
+    returns ``(returncode, stdout)``), ``clock`` returns the current UTC datetime.
+    """
+    orca = orca or _orca_paths
+    git = git or _run_git
+    runner = runner or survey._run_gh
+    clock = clock or (lambda: datetime.now(timezone.utc))
+    shadow = Path(root) / "shadow"
+    gh = survey.Gh(runner, sleeper, _bound(root) if bound is None else bound)
+    lines = []
+    counts = {"new": 0, "unchanged": 0, "kept": 0, "skipped": 0}
+    for checkout in _checkouts(extra_checkouts, git, orca, lines, counts):
+        found = _find_records(checkout)
+        if not found:
+            continue
+        rc, url = git(["git", "-C", str(checkout), "remote", "get-url", "origin"])
+        origin = parse_origin_url(url) if rc == 0 else None
+        if origin is None:
+            lines.append(f"skipped {checkout}: no parseable origin remote")
+            counts["skipped"] += 1
+            continue
+        for result_file in found:
+            run_id, number = result_file.parent.name, _issue_number(result_file)
+            if number is None or not _RUN_ID.match(run_id):
+                lines.append(
+                    f"skipped {result_file}: issue or run folder name unusable"
+                )
+                counts["skipped"] += 1
+                continue
+            name = f"{origin.lower().replace('/', '-')}-{number}-{run_id}.json"
+            lines.append(
+                _collect_one(
+                    result_file, shadow / name, name, origin, int(number), gh, clock
+                )
+            )
+            kind = lines[-1].split(" ", 1)[0]
+            counts[{"copied": "new"}.get(kind, kind)] += 1
+    lines.append(
+        f"collected {counts['new']} new, {counts['unchanged']} unchanged, "
+        f"{counts['kept']} kept, {counts['skipped']} skipped"
+    )
+    return {"lines": lines, **counts}
+
+
+def _collect_one(source_file, dest, name, origin, number, gh, clock):
+    """Copy one record to ``dest`` unless it exists; return its report line."""
+    source = source_file.read_bytes()
+    if dest.exists():
+        return _existing_line(dest, name, source)
+    data, note = source, ""
+    owner = origin.split("/", 1)[0]
+    try:
+        record = json.loads(source)
+    except ValueError:
+        record = None
+    if isinstance(record, dict) and not any(k in record for k in MERGED_KEYS):
+        if owner.lower() != survey.OWNER.lower():
+            note = f"merged paths not read: repository is not under {survey.OWNER}"
+        else:
+            try:
+                extra, note = read_merged(gh, origin, number)
+            except (survey.SurveyError, CollectError, ValueError, TypeError) as exc:
+                extra, note = None, f"merged paths not read: {exc}"[:200]
+            if extra:
+                stamp = clock().astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
+                merged = {**record, **extra, "merged_paths_read_at": stamp}
+                data = (json.dumps(merged, sort_keys=True, indent=2) + "\n").encode()
+                note = (
+                    f"merged paths added: {len(extra['merged_prs'])} pull requests, "
+                    f"{len(extra['merged_paths'])} paths"
+                )
+    dest.parent.mkdir(parents=True, exist_ok=True)
+    try:
+        with open(dest, "xb") as handle:
+            handle.write(data)
+    except FileExistsError:
+        return _existing_line(dest, name, source)
+    return f"copied {name} ({note})" if note else f"copied {name}"
+
+
+def _existing_line(dest, name, source):
+    if _same_record(dest.read_bytes(), source):
+        return f"unchanged {name}"
+    return f"kept existing {name} (different content)"
diff --git a/tests/cli/test_estimate_registered.py b/tests/cli/test_estimate_registered.py
index 0c5b7b8ca..90af4030b 100644
--- a/tests/cli/test_estimate_registered.py
+++ b/tests/cli/test_estimate_registered.py
@@ -13,7 +13,15 @@ from superclaude.cli.main import main
 REPO_ROOT = Path(__file__).resolve().parents[2]
 ESTIMATION = REPO_ROOT / ".dev" / "estimation"
 SNAPSHOT = ESTIMATION / "dataset" / "4ee616f7a807"
-SUBCOMMANDS = ["survey", "acquire", "build-dataset", "rebuild", "table"]
+SUBCOMMANDS = [
+    "survey",
+    "acquire",
+    "build-dataset",
+    "rebuild",
+    "table",
+    "build-table",
+    "collect",
+]
 
 
 def test_estimate_group_is_registered() -> None:
diff --git a/tests/estimate/test_collect.py b/tests/estimate/test_collect.py
new file mode 100644
index 000000000..54c108226
--- /dev/null
+++ b/tests/estimate/test_collect.py
@@ -0,0 +1,435 @@
+"""Task 17: ``superclaude estimate collect`` copies the shadow records of claims.
+
+No test touches the network, the real orca or the real ``.dev/estimation/shadow/``:
+git, orca and gh are injected fakes, and every folder is under ``tmp_path``.
+"""
+
+from __future__ import annotations
+
+import importlib.util
+import json
+import tempfile
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.estimate import collect, survey
+from superclaude.cli.main import main
+from tests.estimate.conftest import GhHarness
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+ORIGIN_SCRIPT = (
+    REPO_ROOT
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-issue-protocol"
+    / "scripts"
+    / "origin_repo.py"
+)
+REPO = "IronbellyOrg/IronClaude"
+URL = f"https://github.com/{REPO}.git"
+NOW = datetime(2026, 12, 1, 12, 0, 0, tzinfo=timezone.utc)
+
+
+def clock():
+    return NOW
+
+
+def noop_sleep(_):
+    return None
+
+
+def make_record(checkout, number, run, **extra):
+    folder = Path(checkout) / ".dev" / "issues" / str(number) / "estimate" / run
+    folder.mkdir(parents=True)
+    record = {"run": run, "phase": 1, "predicted_paths": ["a.py"], **extra}
+    text = json.dumps(record, sort_keys=True, indent=2) + "\n"
+    (folder / "result.json").write_text(text, encoding="utf-8")
+    return text
+
+
+class FakeGit:
+    """Answers the two read-only git calls of the collector."""
+
+    def __init__(self, top, origins):
+        self.top, self.origins, self.calls = str(top), origins, []
+
+    def __call__(self, args):
+        self.calls.append(list(args))
+        if args[:3] == ["git", "rev-parse", "--show-toplevel"]:
+            return 0, self.top + "\n"
+        if args[1] == "-C" and args[3:] == ["remote", "get-url", "origin"]:
+            url = self.origins.get(args[2])
+            return (0, url + "\n") if url else (1, "")
+        raise AssertionError(f"unexpected git call: {args}")
+
+
+def unavailable(reason="orca is not installed"):
+    def fake():
+        raise collect.OrcaUnavailable(reason)
+
+    return fake
+
+
+def no_gh(args):
+    raise AssertionError(f"no gh call expected: {args}")
+
+
+def gather(tmp_path, origins, top, orca, runner=no_gh, extra=(), root=None):
+    root = root or tmp_path / "estimation"
+    result = collect.run(
+        root,
+        extra,
+        orca=orca,
+        git=FakeGit(top, {str(k): v for k, v in origins.items()}),
+        runner=runner,
+        sleeper=noop_sleep,
+        clock=clock,
+        bound=1,
+    )
+    return root / "shadow", result
+
+
+def closed_issue_gh(files=None, changed_files=2):
+    """A harness for issue 5 closed by pull request 7 (pull request 8 is unmerged)."""
+    base = f"repos/{REPO}"
+    timeline = [
+        {
+            "event": "cross-referenced",
+            "source": {"issue": {"number": 7, "pull_request": {}}},
+        },
+        {
+            "event": "cross-referenced",
+            "source": {"issue": {"number": 8, "pull_request": {}}},
+        },
+        {"event": "cross-referenced", "source": {"issue": {"number": 9}}},
+        {"event": "labeled"},
+    ]
+    files = (
+        [{"filename": "src/b.py"}, {"filename": "src/a.py"}] if files is None else files
+    )
+
+    def page_of(items):
+        def payload(args):
+            page = next(int(a[5:]) for a in args if a.startswith("page="))
+            return items[(page - 1) * 100 : page * 100]
+
+        return payload
+
+    def is_path(path):
+        return lambda args: args[2] == path
+
+    gh = GhHarness()
+    gh.add(
+        is_path(f"{base}/issues/5"),
+        payload={"state": "closed", "closed_at": "2026-12-01T10:00:30Z"},
+    )
+    gh.add(is_path(f"{base}/issues/5/timeline"), payload=timeline)
+    gh.add(
+        is_path(f"{base}/pulls/7"),
+        payload={
+            "merged_at": "2026-12-01T10:00:00Z",
+            "body": "Closes #5",
+            "head": {"ref": "x"},
+            "changed_files": changed_files,
+        },
+    )
+    gh.add(is_path(f"{base}/pulls/8"), payload={"merged_at": None, "body": "#5"})
+    gh.add(is_path(f"{base}/pulls/7/files"), payload=page_of(files))
+    return gh
+
+
+def drive_collect(_=None):
+    """Used by test_gh_calls.py: run the collector over a closed issue."""
+    gh = closed_issue_gh()
+    with tempfile.TemporaryDirectory() as tmp:
+        tmp = Path(tmp)
+        make_record(tmp / "main", 5, "run-1")
+        gather(tmp, {tmp / "main": URL}, tmp / "main", unavailable(), gh)
+    return gh
+
+
+def test_copies_the_records_of_this_checkout_and_two_worktrees(tmp_path):
+    main_co, wt1, wt2 = (tmp_path / n for n in ("main", "wt1", "wt2"))
+    texts = {
+        "main": make_record(main_co, 5, "run-a"),
+        "wt1": make_record(wt1, 6, "run-b"),
+        "wt2": make_record(wt2, 7, "run-c"),
+    }
+    open_issue = GhHarness().add(
+        lambda a: a[2].endswith(("/issues/5", "/issues/6", "/issues/7")),
+        payload={"state": "open"},
+    )
+    shadow, result = gather(
+        tmp_path,
+        {main_co: URL, wt1: f"git@github.com:{REPO}", wt2: URL},
+        main_co,
+        lambda: [str(wt1), str(wt2), str(main_co)],  # main_co listed twice
+        open_issue,
+    )
+    base = "ironbellyorg-ironclaude"
+    assert sorted(p.name for p in shadow.iterdir()) == [
+        f"{base}-5-run-a.json",
+        f"{base}-6-run-b.json",
+        f"{base}-7-run-c.json",
+    ]
+    assert (shadow / f"{base}-5-run-a.json").read_text() == texts["main"]
+    assert (shadow / f"{base}-6-run-b.json").read_text() == texts["wt1"]
+    assert (shadow / f"{base}-7-run-c.json").read_text() == texts["wt2"]
+    assert result["lines"] == [
+        f"copied {base}-5-run-a.json",
+        f"copied {base}-6-run-b.json",
+        f"copied {base}-7-run-c.json",
+        "collected 3 new, 0 unchanged, 0 kept, 0 skipped",
+    ]
+
+
+def test_a_missing_orca_is_reported_and_this_checkout_is_still_collected(tmp_path):
+    main_co = tmp_path / "main"
+    make_record(main_co, 5, "run-a")
+    shadow, result = gather(
+        tmp_path,
+        {main_co: URL},
+        main_co,
+        unavailable("orca is not installed"),
+        GhHarness().add("issues/5", payload={"state": "open"}),
+    )
+    assert result["lines"][0] == "orca unavailable: orca is not installed"
+    assert (shadow / "ironbellyorg-ironclaude-5-run-a.json").is_file()
+    assert result["lines"][-1].startswith("collected 1 new")
+
+
+def test_the_default_orca_call_reports_when_orca_is_not_installed(monkeypatch):
+    monkeypatch.setenv("PATH", "")
+    with pytest.raises(collect.OrcaUnavailable, match="not installed"):
+        collect._orca_paths()
+
+
+def test_orca_output_is_parsed_defensively():
+    rows = {"result": {"worktrees": [{"path": "/a"}, {"git": {"path": "/b"}}, {}, 3]}}
+    assert collect.parse_orca_paths(json.dumps(rows)) == ["/a", "/b"]
+    assert collect.parse_orca_paths(json.dumps([{"path": "/c"}])) == ["/c"]
+    for bad in ("not json", "{}", '{"result": {"worktrees": 5}}'):
+        with pytest.raises(collect.OrcaUnavailable):
+            collect.parse_orca_paths(bad)
+
+
+def test_an_existing_record_is_never_overwritten(tmp_path):
+    main_co = tmp_path / "main"
+    text = make_record(main_co, 5, "run-a")
+    root = tmp_path / "estimation"
+    kept = root / "shadow" / "ironbellyorg-ironclaude-5-run-a.json"
+    kept.parent.mkdir(parents=True)
+    kept.write_text('{"edited": true}\n', encoding="utf-8")
+    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), root=root)
+    assert kept.read_text() == '{"edited": true}\n'
+    assert result["lines"][-2:] == [
+        "kept existing ironbellyorg-ironclaude-5-run-a.json (different content)",
+        "collected 0 new, 0 unchanged, 1 kept, 0 skipped",
+    ]
+    kept.write_text(text, encoding="utf-8")
+    _, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), root=root)
+    assert result["lines"][-2:] == [
+        "unchanged ironbellyorg-ironclaude-5-run-a.json",
+        "collected 0 new, 1 unchanged, 0 kept, 0 skipped",
+    ]
+
+
+def test_the_file_name_is_owner_repo_number_run_id_in_lower_case(tmp_path):
+    main_co = tmp_path / "main"
+    make_record(main_co, "0012", "20261201-ab.c_d")
+    origin = "https://github.com/IronbellyOrg/Iron.Claude_X-y/"
+    gh = GhHarness().add("issues/12", payload={"state": "open"})
+    shadow, _ = gather(tmp_path, {main_co: origin}, main_co, unavailable(), gh)
+    assert [p.name for p in shadow.iterdir()] == [
+        "ironbellyorg-iron.claude_x-y-12-20261201-ab.c_d.json"
+    ]
+
+
+def test_a_checkout_without_a_parseable_origin_is_skipped(tmp_path):
+    main_co, wt = tmp_path / "main", tmp_path / "wt"
+    make_record(main_co, 5, "run-a")
+    make_record(wt, 6, "run-b")
+    gh = GhHarness().add("issues/6", payload={"state": "open"})
+    shadow, result = gather(
+        tmp_path,
+        {main_co: "https://example.com/x/y.git"},  # not GitHub; wt has no origin
+        wt,
+        lambda: [str(main_co)],
+        gh,
+    )
+    assert list(shadow.parent.glob("shadow/*")) == []
+    assert result["lines"] == [
+        f"skipped {wt}: no parseable origin remote",
+        f"skipped {main_co}: no parseable origin remote",
+        "collected 0 new, 0 unchanged, 0 kept, 2 skipped",
+    ]
+    assert gh.calls == []
+
+
+def test_a_checkout_without_records_is_not_asked_for_its_origin(tmp_path):
+    main_co = tmp_path / "main"
+    main_co.mkdir()
+    git = FakeGit(main_co, {})
+    result = collect.run(
+        tmp_path / "e", orca=unavailable(), git=git, runner=no_gh, bound=1
+    )
+    assert all("get-url" not in call for call in git.calls)
+    assert result["lines"][-1] == "collected 0 new, 0 unchanged, 0 kept, 0 skipped"
+
+
+def test_the_merged_paths_are_added_for_a_closed_issue(tmp_path):
+    main_co = tmp_path / "main"
+    text = make_record(main_co, 5, "run-a")
+    gh = closed_issue_gh()
+    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
+    name = "ironbellyorg-ironclaude-5-run-a.json"
+    saved = json.loads((shadow / name).read_text())
+    assert saved["merged_paths"] == ["src/a.py", "src/b.py"]
+    assert saved["merged_prs"] == [7]
+    assert saved["merged_paths_read_at"] == "2026-12-01T12:00:00Z"
+    assert {k: v for k, v in saved.items() if not k.startswith("merged_")} == (
+        json.loads(text)
+    )
+    assert result["lines"][-2] == (
+        f"copied {name} (merged paths added: 1 pull requests, 2 paths)"
+    )
+    # every read names the repository and uses GET (the harness checked it too)
+    assert all(c[1] == "api" and "GET" in c for c in gh.calls)
+    assert not any("pulls/8/files" in " ".join(c) for c in gh.calls)
+
+
+def test_a_second_run_changes_nothing_and_reports_unchanged(tmp_path):
+    main_co = tmp_path / "main"
+    make_record(main_co, 5, "run-a")
+    shadow, _ = gather(
+        tmp_path, {main_co: URL}, main_co, unavailable(), closed_issue_gh()
+    )
+    before = {p.name: p.read_bytes() for p in shadow.iterdir()}
+    calls = []
+
+    def counting(args):
+        calls.append(args)
+        return no_gh(args)
+
+    _, second = gather(tmp_path, {main_co: URL}, main_co, unavailable(), counting)
+    assert {p.name: p.read_bytes() for p in shadow.iterdir()} == before
+    assert calls == []  # an existing record is never read from GitHub again
+    assert second["lines"][-2:] == [
+        "unchanged ironbellyorg-ironclaude-5-run-a.json",
+        "collected 0 new, 1 unchanged, 0 kept, 0 skipped",
+    ]
+
+
+def test_the_merged_paths_of_an_open_issue_are_not_added(tmp_path):
+    main_co = tmp_path / "main"
+    text = make_record(main_co, 5, "run-a")
+    gh = GhHarness().add("issues/5", payload={"state": "open"})
+    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
+    name = "ironbellyorg-ironclaude-5-run-a.json"
+    assert (shadow / name).read_text() == text
+    assert result["lines"][-2] == f"copied {name}"
+    assert len(gh.calls) == 1
+
+
+def test_a_failed_gh_read_leaves_the_record_plain_and_is_reported(tmp_path):
+    main_co = tmp_path / "main"
+    text = make_record(main_co, 5, "run-a")
+    gh = GhHarness().add("issues/5", rc=1, payload="HTTP 502")
+    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
+    name = "ironbellyorg-ironclaude-5-run-a.json"
+    assert (shadow / name).read_text() == text
+    assert result["lines"][-2] == f"copied {name} (merged paths not read: HTTP 502)"
+
+
+def test_an_incomplete_file_list_leaves_the_record_plain(tmp_path):
+    main_co = tmp_path / "main"
+    text = make_record(main_co, 5, "run-a")
+    gh = closed_issue_gh(files=[{"filename": "a.py"}], changed_files=2)
+    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
+    name = "ironbellyorg-ironclaude-5-run-a.json"
+    assert (shadow / name).read_text() == text
+    assert "1 of 2 files listed" in result["lines"][-2]
+
+
+def test_the_file_list_is_read_page_by_page(tmp_path):
+    main_co = tmp_path / "main"
+    make_record(main_co, 5, "run-a")
+    files = [{"filename": f"f{i:03d}.py"} for i in range(101)]
+    gh = closed_issue_gh(files=files, changed_files=101)
+    shadow, _ = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
+    saved = json.loads((shadow / "ironbellyorg-ironclaude-5-run-a.json").read_text())
+    assert saved["merged_paths"] == sorted(f["filename"] for f in files)
+
+
+def test_a_closed_issue_without_a_linked_merged_pull_request_stays_plain(tmp_path):
+    main_co = tmp_path / "main"
+    text = make_record(main_co, 5, "run-a")
+    gh = GhHarness()
+    gh.add(lambda a: a[2].endswith("/issues/5"), payload={"state": "closed"})
+    gh.add(lambda a: a[2].endswith("/timeline"), payload=[])
+    shadow, result = gather(tmp_path, {main_co: URL}, main_co, unavailable(), gh)
+    name = "ironbellyorg-ironclaude-5-run-a.json"
+    assert (shadow / name).read_text() == text
+    assert "no linked merged pull request" in result["lines"][-2]
+
+
+def test_a_repository_of_another_owner_is_copied_without_any_gh_read(tmp_path):
+    main_co = tmp_path / "main"
+    text = make_record(main_co, 5, "run-a")
+    other = "https://github.com/SuperClaude-Org/SuperClaude_Framework"
+    shadow, result = gather(tmp_path, {main_co: other}, main_co, unavailable())
+    name = "superclaude-org-superclaude_framework-5-run-a.json"
+    assert (shadow / name).read_text() == text
+    assert "merged paths not read" in result["lines"][-2]
+
+
+def test_a_record_that_is_not_json_is_copied_as_it_is(tmp_path):
+    main_co = tmp_path / "main"
+    folder = main_co / ".dev" / "issues" / "5" / "estimate" / "run-a"
+    folder.mkdir(parents=True)
+    (folder / "result.json").write_bytes(b"not json\n")
+    shadow, _ = gather(tmp_path, {main_co: URL}, main_co, unavailable())
+    assert (
+        shadow / "ironbellyorg-ironclaude-5-run-a.json"
+    ).read_bytes() == b"not json\n"
+
+
+def test_origin_parsing_matches_the_claim_script():
+    spec = importlib.util.spec_from_file_location("origin_repo", ORIGIN_SCRIPT)
+    script = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(script)
+    for url in (
+        "https://github.com/Own/Repo",
+        "https://github.com/Own/Repo.git/",
+        "git@github.com:Own/Repo.git",
+        "git@github.com:Own/Repo",
+        "https://example.com/Own/Repo",
+        "ssh://git@github.com/Own/Repo",
+        "https://github.com/Own/..",
+        "https://github.com/Own",
+        "",
+    ):
+        assert collect.parse_origin_url(url) == script.parse_origin_url(url), url
+
+
+def test_the_command_reads_the_given_root_and_checkout(tmp_path, monkeypatch):
+    extra = tmp_path / "extra"
+    make_record(extra, 5, "run-a")
+    monkeypatch.setattr(collect, "_orca_paths", unavailable())
+    monkeypatch.setattr(
+        collect, "_run_git", FakeGit(tmp_path / "none", {str(extra): URL})
+    )
+    monkeypatch.setattr(survey, "_run_gh", GhHarness().add("issues/5", payload={}))
+    root = tmp_path / "estimation"
+    result = CliRunner().invoke(
+        main, ["estimate", "collect", "--root", str(root), "--checkout", str(extra)]
+    )
+    assert result.exit_code == 0, result.output
+    assert result.output.splitlines()[-1] == (
+        "collected 1 new, 0 unchanged, 0 kept, 0 skipped"
+    )
+    assert (root / "shadow" / "ironbellyorg-ironclaude-5-run-a.json").is_file()
diff --git a/tests/estimate/test_gh_calls.py b/tests/estimate/test_gh_calls.py
index 2c13f0e7c..832678508 100644
--- a/tests/estimate/test_gh_calls.py
+++ b/tests/estimate/test_gh_calls.py
@@ -48,11 +48,18 @@ def drive_acquire(_):
     return drive()
 
 
+def drive_collect(_):
+    from tests.estimate.test_collect import drive_collect as drive
+
+    return drive()
+
+
 # Later tasks add their module here.
 DRIVERS = {
     "visibility": drive_visibility,
     "survey": drive_survey,
     "acquire": drive_acquire,
+    "collect": drive_collect,
 }
 
 

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t17-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.
Judgement points given to the reviewer by the coordinator: (1) the collector reads GitHub only for repositories under the owner IronbellyOrg (other origins are copied without a read and reported); (2) when an issue is closed, `merged_paths`, `merged_prs` and `merged_paths_read_at` are added to the copied JSON before it is written (only when the shadow file does not exist yet), as the task says "adds the actual merged paths when the issue has closed"; a record is never rewritten later; (3) `parse_origin_url` is a copy of the skill script's rule (checked against it by a test); (4) the real orca output shape (`result.worktrees[].path`) was read once with a real read-only `orca worktree list --json`.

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
