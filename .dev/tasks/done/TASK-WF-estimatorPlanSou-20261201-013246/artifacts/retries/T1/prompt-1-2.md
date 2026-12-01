49d1ba2cccf85df33a5a8abed6adfc6885bf4992
Review one task for spec compliance.

Task brief: ## Task 1: Promote the leaf modules `visibility`, `adapters`, `survey` and `acquire`

Create the package `src/superclaude/cli/estimate/` with an `__init__.py` holding only a docstring, and move these modules from `.dev/estimation/tools/` with the same behaviour: `visibility.py` and `adapters.py` (they import no sibling), `survey.py` (imports `visibility`) and `acquire.py` (imports `visibility` and `survey`: `acquire.py:31-36`). Keep read-only GitHub access through `gh api ... --method GET` with the repository named, and the visibility gate that keeps non-public per-record data under `.dev/estimation/local/`. Rewrite the sibling imports (`from tools import X` with the `sys.path.insert` fallback) to package imports, and make the code pass ruff at line length 88. Create `tests/estimate/` with an `__init__.py` and move `conftest.py` (`check_gh_args`, `GhHarness`, the read-only `gh` allowlist), `test_visibility.py`, `test_survey.py`, `test_acquire.py` and `test_gh_calls.py` there; `test_gh_calls.py` imports `conftest`, `test_survey`, `test_acquire` and `visibility`, which all move in this task. Replace the old imports (`from tools import X`, `from tools.conftest import GhHarness`) by package imports or by `from tests.estimate.conftest import GhHarness`. Replace each moved module under `.dev/estimation/tools/` by a stub (`survey.py`, `acquire.py`, `visibility.py`, `adapters.py`) that makes `tools.<name>` the same module object as `superclaude.cli.estimate.<name>` (`sys.modules[__name__] = importlib.import_module(...)`), so the files that stay (`findings_figures.py`, `proposal_figures.py`, `per_claim.py`, `scope_check.py`, `backtest_baseline.py`, `transcripts.py`, `records.py`, `active_time.py` and the other tests) keep working through `from tools import X`. The moved tests resolve the repository root and `.dev/estimation/policy.json` explicitly (for example `REPO_ROOT = Path(__file__).resolve().parents[2]`), never from the old `parents[1]` of the tools folder. `test_gh_calls.py` asserts that it scanned at least one source file, so an empty folder cannot pass. Edit `.dev/estimation/.gitignore` (it holds `local/` today) to add `shadow/` and `dataset/*/raw/` (the raw pages of the first snapshot are 70 MB of the 71 MB under `dataset/`), and give every test that reads the stored raw folder (`test_records.py:342` has the pattern) a skip when it is absent. Write `.dev/estimation/dataset/4af79006e845/raw-manifest.json` (deterministic JSON: a list of every file under `raw/` with its relative path, size in bytes and sha256, sorted by path; it is not ignored), and add a test in `tests/estimate/` that, when `raw/` is present, fails if the manifest does not list exactly the files present with matching hashes, and that skips when `raw/` is absent.

Acceptance criteria:
- T1.AC1: `uv run pytest tests/estimate -q` passes for the four moved test files with no test deleted or loosened, and `uv run ruff check src/superclaude/cli/estimate tests/estimate` passes.
- T1.AC2: `uv run pytest .dev/estimation/tools -q` still passes, and `uv run python -I .dev/estimation/tools/findings_figures.py check` and `proposal_figures.py check` still report 0 problems.
- T1.AC3: `tests/estimate/test_gh_calls.py` proves that every `gh` call of the package names its repository, carries `--method GET` for `gh api`, and contains no GraphQL mutation (the same assertions as before the move), and fails when the scanned list is empty.
- T1.AC4: The sha256 of every file under `.dev/estimation/evidence/` and `.dev/estimation/dataset/4ee616f7a807/` is the same before and after the task (the check lists the hashes before it starts and compares them after), and `git check-ignore -v` names `.dev/estimation/.gitignore` for `.dev/estimation/local`, `.dev/estimation/shadow` and `.dev/estimation/dataset/4af79006e845/raw` and for no other path under `.dev/estimation/`; `git check-ignore` does not match `.dev/estimation/dataset/4af79006e845/raw-manifest.json`, the files of `.dev/estimation/dataset/4ee616f7a807/` or the non-raw files of `.dev/estimation/dataset/4af79006e845/`.
- T1.AC5: The manifest test in `tests/estimate/` passes with `raw/` present (the manifest lists exactly the files under `raw/` with matching sizes and sha256) and skips with `raw/` absent.
- T1.AC6: `make lint` passes for the new files.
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
Start sha: 49d1ba2cccf85df33a5a8abed6adfc6885bf4992
Diff against the start snapshot: diff --git a/.dev/estimation/.gitignore b/.dev/estimation/.gitignore
index 51b4cfda1..baf69866d 100644
--- a/.dev/estimation/.gitignore
+++ b/.dev/estimation/.gitignore
@@ -1 +1,3 @@
 local/
+shadow/
+dataset/*/raw/
diff --git a/.dev/estimation/tools/acquire.py b/.dev/estimation/tools/acquire.py
index d4e22054a..1dfeab668 100644
--- a/.dev/estimation/tools/acquire.py
+++ b/.dev/estimation/tools/acquire.py
@@ -1,394 +1,14 @@
-"""Acquire raw issue, comment, pull request, commit and edit-history data (read only).
+"""Stub: the module moved to ``superclaude.cli.estimate.acquire``.
 
-For each in-scope repository of ``survey.json`` this stores every response page
-under ``raw/<owner>__<repo>/`` of the pending folder the visibility gate routes it
-to (public: ``dataset/pending/``, otherwise ``local/pending/``). Run from the
-repository root: ``uv run python .dev/estimation/tools/acquire.py``.
-
-What is stored, and what is left out (recorded in ``index.json`` as ``reduced_fields``):
-
-- The closed issue list, every comment of every closed issue, the closed pull request
-  list, and for every merged pull request its detail, full changed-file list and commit
-  list. Calls are paced against the hourly limit (``ensure_budget``).
-- Fields no later task reads are dropped to keep the committed data small: the diff
-  text and URLs of each changed file, and everything of a commit and a pull request
-  except the listed fields (``REDUCED``).
-- In the timeline of a public repository, a cross reference that comes from another
-  repository is stored in full only when that repository is public; otherwise it is
-  redacted, so private titles and bodies never reach a committed path.
+``tools.acquire`` is the same module object, so ``from tools import acquire`` keeps
+working for the tools and tests that stay in this folder. Run as a script
+(``uv run python .dev/estimation/tools/acquire.py``) it still runs the acquisition.
 """
-from __future__ import annotations
-
-import hashlib
-import json
-import re
-import shutil
+import importlib
+import runpy
 import sys
-import time
-from pathlib import Path
-
-try:
-    from tools import visibility
-    from tools.survey import Gh, SurveyError, _run_gh, retry_bound
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import visibility
-    from tools.survey import Gh, SurveyError, _run_gh, retry_bound
-
-MARKER = "sc:issue:claim"
-PER_PAGE = 100
-MAX_PAGES = 200
-RAW_LIMIT = 1_000_000  # bytes; stored pages stay under 1000 KB
-FILES_CAP = 3000  # the pulls/<n>/files endpoint returns at most this many files
-BUDGET_CHECK_EVERY = 100  # calls between rate-limit checks
-BUDGET_FLOOR = 200  # wait for the reset when fewer core calls than this remain
-
-
-def visibility_owner():
-    return "IronbellyOrg"
-
-
-def _pr_fields(p):
-    keep = {k: p.get(k) for k in ("number", "html_url", "title", "state", "merged", "merged_at", "created_at",
-                                  "closed_at", "body", "changed_files", "commits", "additions", "deletions")
-            if k in p}
-    for side in ("head", "base"):
-        if side in p:
-            keep[side] = {"ref": (p[side] or {}).get("ref")}
-    return keep
-
-
-def _commit_fields(c):
-    commit = c.get("commit") or {}
-    return {"sha": c.get("sha"), "parents": [{"sha": x.get("sha")} for x in c.get("parents", [])],
-            "commit": {"author": {"date": (commit.get("author") or {}).get("date")},
-                       "committer": {"date": (commit.get("committer") or {}).get("date")}}}
-
-
-def _file_fields(f):
-    return {k: v for k, v in f.items() if k not in ("patch", "blob_url", "raw_url", "contents_url")}
-
-
-REDUCED = {  # kind -> (function applied to every stored item, plain description for index.json)
-    "pulls": (_pr_fields, "kept number, html_url, title, state, merged, merged_at, created_at, closed_at, body, "
-                          "head.ref, base.ref"),
-    "pull_detail": (_pr_fields, "kept the same fields plus changed_files, commits, additions, deletions"),
-    "pull_files": (_file_fields, "dropped patch, blob_url, raw_url, contents_url"),
-    "pull_commits": (_commit_fields, "kept sha, parents[].sha, commit.author.date, commit.committer.date"),
-}
-
-_BRANCH = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")
-_KEYWORD = re.compile(r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+(?:([\w.-]+/[\w.-]+))?#(\d+)", re.I)
-
-
-class AcquireError(Exception):
-    """Base class of named acquisition stops."""
-
-
-class TruncatedEnumeration(AcquireError):
-    """A paginated list came back shorter than the count GitHub declares for it."""
-
-
-class RetriesExhausted(AcquireError):
-    """A call kept failing after the retry bound of policy.json."""
-
-
-def page_text(obj):
-    """Deterministic page text: sorted keys, one final newline, no trailing spaces."""
-    text = json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
-    if any(line.endswith((" ", "\t")) for line in text.split("\n")):
-        raise AcquireError("page would hold trailing whitespace")
-    return text
-
-
-def split_items(items, limit):
-    """Split a list into chunks whose page text stays at or under ``limit`` bytes."""
-    if len(page_text(items).encode("utf-8")) <= limit or len(items) <= 1:
-        if len(page_text(items).encode("utf-8")) > limit:
-            raise AcquireError("a single item is larger than the page limit")
-        return [items]
-    mid = len(items) // 2
-    return split_items(items[:mid], limit) + split_items(items[mid:], limit)
-
-
-class Store:
-    """Writes raw pages through the visibility router and counts files and items per repository."""
-
-    def __init__(self, root, vis_by_repo):
-        self.root, self.vis = Path(root), vis_by_repo
-        self.files, self.items, self.queries = {}, {}, {}
-
-    def folder(self, repo):
-        return visibility.pending_root(self.vis[repo], self.root) / "raw" / repo.replace("/", "__")
-
-    def reset(self, repo):
-        """Remove this repository's earlier raw pages so a rerun cannot leave stale split pages."""
-        target = self.folder(repo)
-        expected = visibility.pending_root(self.vis[repo], self.root) / "raw"
-        if target.parent != expected:
-            raise AcquireError(f"refusing to clear {target}")
-        shutil.rmtree(target, ignore_errors=True)
-
-    def put(self, repo, kind, name, data):
-        base = self.folder(repo) / kind
-        chunks = split_items(data, RAW_LIMIT) if isinstance(data, list) else [data]
-        for i, chunk in enumerate(chunks, 1):
-            suffix = f"-s{i:02d}" if len(chunks) > 1 else ""
-            text = page_text(chunk)
-            if len(text.encode("utf-8")) > RAW_LIMIT:
-                raise AcquireError(f"page {name} is over the size limit")
-            path = base / f"{name}{suffix}.json"
-            visibility.write_record(self.vis[repo], path, text, self.root)
-            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
-            visibility.write_record(self.vis[repo], path.with_name(path.name + ".sha256"), digest + "\n", self.root)
-        n = len(data) if isinstance(data, list) else 1
-        self.files.setdefault(repo, {})[kind] = self.files.get(repo, {}).get(kind, 0) + len(chunks)
-        self.items.setdefault(repo, {})[kind] = self.items.get(repo, {}).get(kind, 0) + n
-        return len(chunks)
-
-    def note_query(self, repo, kind, args):
-        text = " ".join(args)
-        text = text.replace(repo, "<repo>")
-        text = re.sub(r"/(\d+)(?=/|$| )", "/<n>", text)
-        text = re.sub(r"(?<!per_)page=\d+", "page=<p>", text)
-        text = re.sub(r'(node\(id: ")[^"]+', r"\1<id>", text)
-        text = re.sub(r'(after: ")[^"]+', r"\1<cursor>", text)
-        self.queries.setdefault(repo, {}).setdefault(kind, [])
-        if text not in self.queries[repo][kind]:
-            self.queries[repo][kind].append(text)
-
-
-class Acquirer:
-    def __init__(self, gh, store, classify=None, sleeper=time.sleep, clock=time.time):
-        self.gh, self.store, self.sleeper, self.clock = gh, store, sleeper, clock
-        self._classify, self._seen, self.calls, self.waited, self.repo = classify, {}, 0, 0, None
-
-    def call(self, args):
-        self.calls += 1
-        if self.calls % BUDGET_CHECK_EVERY == 0 and self.repo:
-            self.ensure_budget(self.repo)
-        try:
-            return self.gh.json(args)
-        except SurveyError as exc:
-            raise RetriesExhausted(f"{' '.join(args[:3])}: {exc}") from exc
-
-    def ensure_budget(self, repo):
-        """Wait for the hourly reset when the remaining core calls fall below BUDGET_FLOOR.
-
-        Reads the rate-limit headers of one repository call (``--include``), so the call
-        still names its repository.
-        """
-        rc, out = self.gh.runner(["gh", "api", f"repos/{repo}", "--method", "GET", "--include"])
-        remaining = re.search(r"^x-ratelimit-remaining:\s*(\d+)", out or "", re.I | re.M)
-        reset = re.search(r"^x-ratelimit-reset:\s*(\d+)", out or "", re.I | re.M)
-        if rc == 0 and remaining and reset and int(remaining.group(1)) < BUDGET_FLOOR:
-            pause = max(int(reset.group(1)) - self.clock(), 0) + 5
-            self.waited += pause
-            self.sleeper(pause)
-
-    def other_is_public(self, full_name):
-        if full_name not in self._seen:
-            # Only IronbellyOrg repositories are ever queried; any other origin counts as not shown to be public.
-            ours = bool(full_name) and full_name.startswith(visibility_owner() + "/")
-            self._seen[full_name] = ours and self._classify(full_name) == visibility.PUBLIC
-        return self._seen[full_name]
-
-    def sanitize_timeline(self, repo, events):
-        """In a public repository, keep a cross reference from another repository only if that one is public."""
-        if self.store.vis[repo] != visibility.PUBLIC:
-            return events
-        out = []
-        for e in events:
-            issue = (e.get("source") or {}).get("issue")
-            if e.get("event") == "cross-referenced" and issue is not None:
-                repository = issue.get("repository") or {}
-                origin = repository.get("full_name") or (issue.get("repository_url") or "").split("/repos/")[-1]
-                if origin.lower() != repo.lower() and not self.other_is_public(origin):
-                    e = {"event": e["event"], "created_at": e.get("created_at"), "id": e.get("id"),
-                         "source": {"redacted": "cross reference from a non-public repository"}}
-            out.append(e)
-        return out
-
-    def paged(self, repo, path, kind, name, extra=()):
-        items, page = [], 1
-        while True:
-            args = ["gh", "api", path, "--method", "GET", "-f", f"per_page={PER_PAGE}", "-f", f"page={page}", *extra]
-            self.store.note_query(repo, kind, args)
-            data = self.call(args)
-            if not isinstance(data, list):
-                raise AcquireError(f"{path}: expected a list")
-            kept = self.shape(repo, kind, data)
-            self.store.put(repo, kind, f"{name}-p{page:03d}", kept)
-            items.extend(kept)
-            if len(data) < PER_PAGE:
-                return items
-            page += 1
-            if page > MAX_PAGES:
-                raise TruncatedEnumeration(f"{path}: more than {MAX_PAGES} pages")
-
-    def shape(self, repo, kind, data):
-        if kind == "timeline":
-            return self.sanitize_timeline(repo, data)
-        if kind in REDUCED:
-            return [REDUCED[kind][0](item) for item in data]
-        return data
-
-    def graphql(self, repo, kind, name, query):
-        args = ["gh", "api", "graphql", "-f", f"query={query}"]
-        self.store.note_query(repo, kind, args)
-        data = self.call(args)
-        if data.get("errors"):
-            raise AcquireError(f"GraphQL errors for {name}: {str(data['errors'])[:200]}")
-        self.store.put(repo, kind, name, data)
-        return data
-
-    def acquire_repository(self, repo):
-        owner, name = repo.split("/")
-        self.repo = repo
-        self.store.reset(repo)
-        closed_all = self.paged(repo, f"repos/{repo}/issues", "issues", "issues", ("-f", "state=closed"))
-        issues = [i for i in closed_all if "pull_request" not in i]
-        claimed, claim_comments = {}, {}
-        for issue in issues:
-            n = issue["number"]
-            comments = []
-            if issue.get("comments", 0):
-                comments = self.paged(repo, f"repos/{repo}/issues/{n}/comments", "comments", f"comments-{n}")
-            if len(comments) != issue.get("comments", 0):
-                raise TruncatedEnumeration(
-                    f"{repo}#{n}: {len(comments)} comments acquired, {issue.get('comments')} declared")
-            hits = [c for c in comments if MARKER in (c.get("body") or "")]
-            if hits:
-                claimed[n] = [c["id"] for c in hits]
-                claim_comments[n] = hits
-        pulls = self.paged(repo, f"repos/{repo}/pulls", "pulls", "pulls-list", ("-f", "state=closed"))
-        merged = {p["number"]: p for p in pulls if p.get("merged_at")}
-        timeline_prs = {}
-        for n in sorted(claimed):
-            events = self.paged(repo, f"repos/{repo}/issues/{n}/timeline", "timeline", f"timeline-{n}")
-            timeline_prs[n] = {
-                e["source"]["issue"]["number"] for e in events
-                if e.get("event") == "cross-referenced" and "pull_request" in e.get("source", {}).get("issue", {})
-                and e["source"]["issue"].get("repository", {}).get("full_name", repo) == repo}
-        candidates = link_candidates(repo, sorted(claimed), merged, timeline_prs)
-        details = {pr: self.acquire_pull_request(repo, pr) for pr in sorted(merged)}
-        for n in sorted(claim_comments):
-            for comment in claim_comments[n]:
-                self.acquire_edits(repo, owner, name, comment)
-        index = {"repository": repo, "closed_issues": sorted(i["number"] for i in issues),
-                 "claimed_issues": {str(n): sorted(ids) for n, ids in sorted(claimed.items())},
-                 "candidates": {str(n): prs for n, prs in sorted(candidates.items())},
-                 "merged_pull_requests_listed": len(merged),
-                 "reduced_fields": {k: v[1] for k, v in REDUCED.items()},
-                 "pull_requests": {str(n): d for n, d in sorted(details.items())}}
-        self.store.put(repo, "index", "index", index)
-        derived = self.store.items.setdefault(repo, {})
-        derived["closed_issues"] = len(issues)
-        derived["claimed_issues"] = len(claimed)
-        derived["claim_comments"] = sum(len(v) for v in claim_comments.values())
-        derived["merged_pull_requests"] = len(merged)
-        derived["pull_requests_expanded"] = len(details)
-        derived["files_truncated"] = sum(1 for d in details.values() if d["files_truncated"])
-        return index
-
-    def acquire_pull_request(self, repo, number):
-        detail_args = ["gh", "api", f"repos/{repo}/pulls/{number}", "--method", "GET"]
-        self.store.note_query(repo, "pull_detail", detail_args)
-        detail = self.call(detail_args)
-        self.store.put(repo, "pull_detail", f"pull-{number}", _pr_fields(detail))
-        files = self.paged(repo, f"repos/{repo}/pulls/{number}/files", "pull_files", f"files-{number}")
-        commits = self.paged(repo, f"repos/{repo}/pulls/{number}/commits", "pull_commits", f"commits-{number}")
-        if len(commits) < detail.get("commits", 0):
-            raise TruncatedEnumeration(f"{repo}#{number}: {len(commits)} commits acquired, {detail.get('commits')} declared")
-        declared = detail.get("changed_files", 0)
-        truncated = len(files) < declared or declared >= FILES_CAP
-        return {"changed_files": declared, "paths_acquired": len(files), "files_truncated": truncated,
-                "commits_acquired": len(commits)}
-
-    def acquire_edits(self, repo, owner, name, comment):
-        pages, after = 0, ""
-        while True:
-            cursor = f', after: "{after}"' if after else ""
-            query = (f'query {{ repository(owner: "{owner}", name: "{name}") {{ nameWithOwner }} '
-                     f'node(id: "{comment["node_id"]}") {{ ... on IssueComment {{ databaseId '
-                     f'userContentEdits(first: 100{cursor}) {{ nodes {{ createdAt editedAt deletedAt diff }} '
-                     f'pageInfo {{ hasNextPage endCursor }} }} }} }} }}')
-            data = self.graphql(repo, "claim_edits", f"edits-{comment['id']}-p{pages + 1:03d}", query)
-            pages += 1
-            if not (data.get("data") or {}).get("node"):
-                raise AcquireError(f"claim comment {comment['id']} not found by node id")
-            info = data["data"]["node"]["userContentEdits"]["pageInfo"]
-            if not info["hasNextPage"]:
-                return pages
-            after = info["endCursor"]
-
-
-def link_candidates(repo, claimed_numbers, merged, timeline_prs):
-    """Merged pull requests that may link to each claimed issue (timeline, branch, keyword)."""
-    found = {n: set(timeline_prs.get(n, ())) & set(merged) for n in claimed_numbers}
-    wanted = set(claimed_numbers)
-    for number, pr in merged.items():
-        m = _BRANCH.search((pr.get("head") or {}).get("ref") or "")
-        if m and int(m.group(1)) in wanted:
-            found[int(m.group(1))].add(number)
-        for target_repo, issue in _KEYWORD.findall(pr.get("body") or ""):
-            if (not target_repo or target_repo.lower() == repo.lower()) and int(issue) in wanted:
-                found[int(issue)].add(number)
-    return {n: sorted(prs) for n, prs in found.items()}
-
-
-def load_pages(folder, kind, prefix=""):
-    """Read stored pages of one kind back (hash checked); lists are concatenated.
-
-    ``prefix`` matches the start of the page name; a prefix ending in ``.json`` names one exact page.
-    """
-    out = []
-    pattern = prefix if prefix.endswith(".json") else f"{prefix}*.json"
-    for path in sorted((Path(folder) / kind).glob(pattern)):
-        raw = path.read_bytes()
-        expected = path.with_name(path.name + ".sha256").read_text().strip()
-        if hashlib.sha256(raw).hexdigest() != expected:
-            raise AcquireError(f"hash mismatch: {path}")
-        data = json.loads(raw)
-        out.extend(data) if isinstance(data, list) else out.append(data)
-    return out
-
-
-def run(runner=_run_gh, sleeper=time.sleep, root=visibility.ROOT, bound=None, survey_path=None, clock=time.time):
-    root = Path(root)
-    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
-    survey = json.loads(survey_path.read_text(encoding="utf-8"))
-    gh = Gh(runner, sleeper, retry_bound(root) if bound is None else bound)
-    vis = {repo: visibility.classify(repo, runner) for repo in survey["in_scope"]}
-    store = Store(root, vis)
-    acq = Acquirer(gh, store, classify=lambda r: visibility.classify(r, runner), sleeper=sleeper, clock=clock)
-    for repo in survey["in_scope"]:
-        acq.acquire_repository(repo)
-    summary = {"schema_version": "1",
-               "note": "files = stored page files per kind; items = entries in them (issues includes pull requests)",
-               "repositories": [
-                   {"repository": repo, "visibility": vis[repo],
-                    "files": dict(sorted(store.files.get(repo, {}).items())),
-                    "items": dict(sorted(store.items.get(repo, {}).items()))}
-                   for repo in survey["in_scope"]]}
-    visibility.write_record(visibility.PUBLIC, root / "dataset" / "pending" / "acquire-summary.json",
-                            page_text(_counts_only(summary)), root)
-    for kind_vis, folder, label in ((visibility.PUBLIC, "dataset", "queries.json"),
-                                    (visibility.NON_PUBLIC, "local", "queries-local.json")):
-        q = {r: k for r, k in store.queries.items() if vis[r] == kind_vis}
-        visibility.write_record(kind_vis, root / folder / "pending" / label, page_text(q), root)
-    return summary
-
-
-def _counts_only(summary):
-    """The committed summary holds names and counts, never per-record values."""
-    for entry in summary["repositories"]:
-        if not all(isinstance(v, int) for part in ("files", "items") for v in entry[part].values()):
-            raise AcquireError("summary may hold counts only")
-    return summary
-
 
 if __name__ == "__main__":
-    result = run()
-    for entry in result["repositories"]:
-        print(entry["repository"], entry["visibility"], "files per kind:", entry["files"], "items:", entry["items"])
+    runpy.run_module("superclaude.cli.estimate.acquire", run_name="__main__")
+else:
+    sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.acquire")
diff --git a/.dev/estimation/tools/adapters.py b/.dev/estimation/tools/adapters.py
index 9e3523e89..2ad3cd3fe 100644
--- a/.dev/estimation/tools/adapters.py
+++ b/.dev/estimation/tools/adapters.py
@@ -1,65 +1,9 @@
-"""Interval records and a registry of time-source adapters.
+"""Stub: the module moved to ``superclaude.cli.estimate.adapters``.
 
-Every adapter turns one kind of source (session transcripts today; Orca worker records, watcher audit records
-later) into the same interval record, so the aggregation code never changes when a source is added:
-
-    interval = {source, issue_key, start, end, session_id, agent_kind,
-                prev_type, next_type, prev_session_id, next_session_id}
-
-``issue_key`` is ``<owner>/<repo>#<number>`` in lower case, the same as a dataset ``record_key``. ``start`` and
-``end`` are the ISO timestamps of the two events that bound the interval; ``prev_type`` and ``next_type`` are the
-``type`` values of those two events and ``prev_session_id`` / ``next_session_id`` their session identifiers.
+``tools.adapters`` is the same module object, so ``from tools import adapters``
+keeps working for the tools and tests that stay in this folder.
 """
-from __future__ import annotations
-
-from datetime import datetime
-
-FIELDS = ("source", "issue_key", "start", "end", "session_id", "agent_kind",
-          "prev_type", "next_type", "prev_session_id", "next_session_id")
-
-ADAPTERS = {}  # name -> callable(context) returning a list of interval dicts
-
-
-class AdapterError(Exception):
-    """An adapter returned a malformed interval."""
-
-
-def register(name, fn):
-    """Add an adapter; a later call with the same name replaces it."""
-    ADAPTERS[name] = fn
-    return fn
-
-
-def unregister(name):
-    ADAPTERS.pop(name, None)
-
-
-def seconds(text):
-    return datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()
-
-
-def make_interval(source, issue_key, start, end, session_id, agent_kind, prev_type, next_type,
-                  prev_session_id=None, next_session_id=None):
-    return {"source": source, "issue_key": issue_key, "start": start, "end": end, "session_id": session_id,
-            "agent_kind": agent_kind, "prev_type": prev_type, "next_type": next_type,
-            "prev_session_id": prev_session_id if prev_session_id is not None else session_id,
-            "next_session_id": next_session_id if next_session_id is not None else session_id}
-
-
-def check(interval):
-    missing = [f for f in FIELDS if f not in interval]
-    if missing:
-        raise AdapterError(f"interval lacks {missing}: {interval!r}")
-    if seconds(interval["end"]) < seconds(interval["start"]):
-        raise AdapterError(f"interval ends before it starts: {interval!r}")
-    return interval
-
+import importlib
+import sys
 
-def collect(context, names=None):
-    """Run every registered adapter (or the named ones) and return all intervals, sorted and checked."""
-    out = []
-    for name in (names if names is not None else sorted(ADAPTERS)):
-        out.extend(check(i) for i in ADAPTERS[name](context))
-    out.sort(key=lambda i: (i["issue_key"], seconds(i["start"]), seconds(i["end"]), i["source"],
-                            str(i["session_id"]), i["agent_kind"]))
-    return out
+sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.adapters")
diff --git a/.dev/estimation/tools/survey.py b/.dev/estimation/tools/survey.py
index 9e1347e2f..66f103788 100644
--- a/.dev/estimation/tools/survey.py
+++ b/.dev/estimation/tools/survey.py
@@ -1,215 +1,14 @@
-"""Survey the IronbellyOrg repositories for claim data (read only).
+"""Stub: the module moved to ``superclaude.cli.estimate.survey``.
 
-Writes ``dataset/pending/survey.json`` (counts for every repository, lists only
-for public ones) and ``local/pending/survey-local.json`` (lists and read time of
-non-public repositories). Run from the repository root:
-``uv run python .dev/estimation/tools/survey.py``.
-
-The claim search is ``gh search issues sc:issue:claim --match comments --repo <r>``
-(the unquoted form; a quoted ``"sc:issue:claim"`` is rejected by the CLI).
-Task 4 scans the comments themselves for the marker; the search is the survey.
+``tools.survey`` is the same module object, so ``from tools import survey`` keeps
+working for the tools and tests that stay in this folder. Run as a script
+(``uv run python .dev/estimation/tools/survey.py``) it still runs the survey.
 """
-from __future__ import annotations
-
-import json
-import subprocess
+import importlib
+import runpy
 import sys
-import time
-from datetime import datetime, timezone
-from pathlib import Path
-
-try:
-    from tools import visibility
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import visibility
-
-OWNER = "IronbellyOrg"
-KNOWN_POSITIVE = ("IronbellyOrg/IronClaude", 721)
-MARKER = "sc:issue:claim"
-SEARCH_CAP = 1000
-SEARCH_PAUSE_SECONDS = 2.5  # the search API allows 30 requests a minute
-
-
-class SurveyError(Exception):
-    """Base class of named survey stops."""
-
-
-class RecallCheckFailed(SurveyError):
-    """The known claim of issue 721 was not found; a zero count cannot be trusted."""
-
-
-class NoInScopeRepositories(SurveyError):
-    """No repository holds a claim comment."""
-
-
-def _run_gh(args):
-    try:
-        proc = subprocess.run(args, capture_output=True, text=True, timeout=120)
-    except (OSError, subprocess.SubprocessError) as exc:
-        return 1, str(exc)
-    return proc.returncode, proc.stdout if proc.returncode == 0 else (proc.stderr or proc.stdout)
-
-
-def _now():
-    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
-
-
-def retry_bound(root=visibility.ROOT):
-    policy = json.loads((Path(root) / "policy.json").read_text(encoding="utf-8"))
-    return int(policy["acquisition_retry_bound"]["illustration"])
-
-
-class Gh:
-    """Bounded-retry wrapper around a runner; every failure is an exception here."""
-
-    def __init__(self, runner, sleeper, bound):
-        self.runner, self.sleeper, self.bound = runner, sleeper, max(1, bound)
-
-    def json(self, args, pause=0.0):
-        last = ""
-        for attempt in range(self.bound):
-            if pause:
-                self.sleeper(pause)
-            rc, out = self.runner(args)
-            if rc == 0:
-                try:
-                    return json.loads(out)
-                except ValueError:
-                    last = "invalid JSON"
-            else:
-                last = (out or "").strip()[:200] or f"exit {rc}"
-            if attempt + 1 < self.bound:
-                self.sleeper(2 ** attempt)
-        raise SurveyError(last)
-
-
-def list_repositories(gh):
-    data = gh.json(["gh", "repo", "list", OWNER, "--limit", "200", "--json", "nameWithOwner"])
-    return sorted(r["nameWithOwner"] for r in data)
-
-
-def search_claims(gh, repo):
-    """Return (claimed items [{number,state}], cap_reached) for one repository.
-
-    The CLI returns at most SEARCH_CAP results and does not report the real total, so
-    when the cap is reached the count is a lower bound (flagged by cap_reached).
-    """
-    items = gh.json(["gh", "search", "issues", MARKER, "--match", "comments", "--repo", repo,
-                     "--json", "number,state", "--limit", str(SEARCH_CAP)], pause=SEARCH_PAUSE_SECONDS)
-    return [{"number": i["number"], "state": i["state"]} for i in items], len(items) >= SEARCH_CAP
-
-
-def closed_issue_counts(gh, repo):
-    """Return (closed_numbers, typed_count) from the GraphQL closed-issue connection."""
-    owner, name = repo.split("/")
-    numbers, typed, after = [], 0, None
-    while True:
-        cursor = f', after: "{after}"' if after else ""
-        query = (f'query {{ repository(owner: "{owner}", name: "{name}") {{ issues(states: CLOSED, '
-                 f'first: 100{cursor}) {{ nodes {{ number issueType {{ name }} }} '
-                 f'pageInfo {{ hasNextPage endCursor }} }} }} }}')
-        data = gh.json(["gh", "api", "graphql", "-f", f"query={query}"])
-        conn = data["data"]["repository"]["issues"]
-        for node in conn["nodes"]:
-            numbers.append(node["number"])
-            typed += 1 if node.get("issueType") else 0
-        if not conn["pageInfo"]["hasNextPage"]:
-            return numbers, typed
-        after = conn["pageInfo"]["endCursor"]
-
-
-def field_values(gh, repo, number):
-    return gh.json(["gh", "api", f"repos/{repo}/issues/{number}/issue-field-values", "--method", "GET"])
-
-
-def has_complexity(values):
-    return any(v.get("issue_field_name") == "Complexity" for v in values)
-
-
-def check_complexity_endpoint(gh):
-    """VERIFIED when the issue-field-values endpoint answers a GET with a list."""
-    try:
-        values = field_values(gh, KNOWN_POSITIVE[0], KNOWN_POSITIVE[1])
-    except SurveyError:
-        return "UNVERIFIED"
-    return "VERIFIED" if isinstance(values, list) else "UNVERIFIED"
-
-
-def recall_check(gh):
-    items, _ = search_claims(gh, KNOWN_POSITIVE[0])
-    return "found" if any(i["number"] == KNOWN_POSITIVE[1] for i in items) else "not_found"
-
-
-def survey_repository(gh, repo, visibility_value, endpoint_ok, now):
-    entry = {"repository": repo, "visibility": visibility_value}
-    try:
-        items, cap = search_claims(gh, repo)
-        numbers, typed = closed_issue_counts(gh, repo)
-        closed_claims = sorted(i["number"] for i in items if i["state"] == "closed")
-        filled = None
-        if items and endpoint_ok:
-            filled = sum(1 for n in numbers if has_complexity(field_values(gh, repo, n)))
-    except SurveyError as exc:
-        entry["error"] = str(exc)
-        return entry, [], now()
-    entry.update({"claim_issues": len(items), "claim_issues_closed": len(closed_claims),
-                  "closed_issues": len(numbers), "typed_closed_issues": typed,
-                  "complexity_field_filled": filled, "cap_reached": cap})
-    return entry, closed_claims, now()
-
-
-def run(runner=_run_gh, sleeper=time.sleep, now=_now, root=visibility.ROOT, bound=None):
-    root = Path(root)
-    gh = Gh(runner, sleeper, retry_bound(root) if bound is None else bound)
-    endpoint = check_complexity_endpoint(gh)  # first act: does the field endpoint answer a GET?
-    try:
-        recall = recall_check(gh)
-    except SurveyError as exc:
-        raise RecallCheckFailed(f"recall check could not run: {exc}") from exc
-    if recall != "found":
-        raise RecallCheckFailed(
-            f"the search did not find the known claim of issue {KNOWN_POSITIVE[1]} in "
-            f"{KNOWN_POSITIVE[0]}; zero hits cannot be read as no claims")
-    repos = list_repositories(gh)
-    local_lists, stamps = [], {"public": None, "non_public": None}
-    entries = []
-    for repo in repos:
-        vis = visibility.classify(repo, runner)
-        entry, closed_claims, stamp = survey_repository(gh, repo, vis, endpoint == "VERIFIED", now)
-        stamps[vis] = stamp
-        if vis == visibility.PUBLIC and "error" not in entry:
-            entry["claim_issue_numbers"] = closed_claims
-        if vis != visibility.PUBLIC and "error" not in entry and entry["claim_issues"]:
-            local_lists.append({"repository": repo, "claim_issue_numbers": closed_claims})
-        entries.append(entry)
-    ok = [e for e in entries if "error" not in e]
-    in_scope = [e["repository"] for e in ok if e["claim_issues"] > 0]
-    if not in_scope:
-        raise NoInScopeRepositories("no repository holds a claim comment")
-    doc = {
-        "schema_version": "1", "owner": OWNER, "recall_check": recall,
-        "complexity_endpoint": endpoint, "claim_marker": MARKER,
-        "search_form": "gh search issues sc:issue:claim --match comments --repo <owner>/<repo> --json number,state --limit 1000",
-        "in_scope": in_scope,
-        "out_of_scope": [{"repository": e["repository"], "claim_issues": 0} for e in ok if e["claim_issues"] == 0],
-        "unreadable": [{"repository": e["repository"], "error": e["error"]} for e in entries if "error" in e],
-        "repositories": entries,
-    }
-    if stamps[visibility.PUBLIC]:
-        doc["read_time"] = stamps[visibility.PUBLIC]
-    visibility.write_record(visibility.PUBLIC, root / "dataset" / "pending" / "survey.json", _dump(doc), root)
-    local = {"schema_version": "1", "read_time": stamps[visibility.NON_PUBLIC], "repositories": local_lists}
-    visibility.write_record(visibility.NON_PUBLIC, root / "local" / "pending" / "survey-local.json", _dump(local), root)
-    return doc
-
-
-def _dump(obj):
-    return json.dumps(obj, indent=2, sort_keys=True) + "\n"
-
 
 if __name__ == "__main__":
-    result = run()
-    print(f"in scope: {len(result['in_scope'])}, out of scope: {len(result['out_of_scope'])}, "
-          f"unreadable: {len(result['unreadable'])}, recall check: {result['recall_check']}, "
-          f"complexity endpoint: {result['complexity_endpoint']}")
+    runpy.run_module("superclaude.cli.estimate.survey", run_name="__main__")
+else:
+    sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.survey")
diff --git a/.dev/estimation/tools/test_findings_figures.py b/.dev/estimation/tools/test_findings_figures.py
index 4fb3cf2b7..549ac0f4a 100644
--- a/.dev/estimation/tools/test_findings_figures.py
+++ b/.dev/estimation/tools/test_findings_figures.py
@@ -394,7 +394,11 @@ def test_rendered_feature_row_shows_each_n_with_its_own_status():
     assert cells[6:] == ["not-complex", "2", "n only", "2", "n only", "n only"]
 
 
+RAW_INDEX = ESTIMATION / "dataset" / "4af79006e845" / "raw" / ff.RAW_FOLDER / "index" / "index.json"
+
+
 @pytest.mark.skipif(not (ESTIMATION / "local" / ff.SNAPSHOT / "dataset.jsonl").is_file(), reason="local files are not in this checkout")
+@pytest.mark.skipif(not RAW_INDEX.is_file(), reason="the stored raw data is not present")
 def test_saved_figures_equal_a_fresh_computation():
     fresh = ff.compute(ESTIMATION)
     saved = json.loads(FIGURES.read_text(encoding="utf-8"))
diff --git a/.dev/estimation/tools/test_gh_calls.py b/.dev/estimation/tools/test_gh_calls.py
deleted file mode 100644
index 7d13dc867..000000000
--- a/.dev/estimation/tools/test_gh_calls.py
+++ /dev/null
@@ -1,103 +0,0 @@
-"""One test over every tool: each gh call is read only, names its repository, and writes nothing.
-
-Every module in ``tools/`` that runs ``gh`` needs a driver below. The driver runs the
-module through a recorded-response harness whose ``check_gh_args`` validates the
-argument list of each call at run time. A new tool that calls gh and has no driver
-fails ``test_every_gh_tool_has_a_driver`` by name.
-"""
-import re
-from pathlib import Path
-
-import pytest
-
-from tools import visibility
-from tools.conftest import GhHarness, check_gh_args
-
-TOOLS = Path(__file__).resolve().parent
-SKIP = {"__init__.py", "conftest.py"}
-
-
-def tool_files():
-    return sorted(p for p in TOOLS.glob("*.py") if p.name not in SKIP and not p.name.startswith("test_"))
-
-
-def drive_visibility(_):
-    gh = GhHarness().add("repos/IronbellyOrg/x", payload={"visibility": "public", "archived": False})
-    visibility.classify("IronbellyOrg/x", gh)
-    return gh
-
-
-def drive_survey(_):
-    from tools.test_survey import drive_survey as drive
-    return drive()
-
-
-def drive_acquire(_):
-    from tools.test_acquire import drive_acquire as drive
-    return drive()
-
-
-# Later tasks add their module here.
-DRIVERS = {"visibility": drive_visibility, "survey": drive_survey, "acquire": drive_acquire}
-
-
-def uses_gh(path):
-    return bool(re.search(r'"gh"', path.read_text(encoding="utf-8")))
-
-
-GOOD = [
-    ["gh", "repo", "list", "IronbellyOrg", "--limit", "200", "--json", "nameWithOwner"],
-    ["gh", "api", "repos/IronbellyOrg/IronClaude", "--method", "GET"],
-    ["gh", "api", "repos/IronbellyOrg/IronClaude/pulls/1/files", "--method", "GET", "-f", "page=2"],
-    ["gh", "api", "graphql", "-f", 'query=query { repository(owner: "IronbellyOrg", name: "IronClaude") { id } }'],
-    ["gh", "search", "issues", "sc:issue:claim", "--match", "comments", "--repo", "IronbellyOrg/IronClaude"],
-    ["gh", "pr", "view", "5", "--repo", "IronbellyOrg/IronClaude", "--json", "files"],
-]
-
-BAD = [
-    ["gh", "issue", "comment", "1", "--repo", "IronbellyOrg/IronClaude", "--body", "x"],
-    ["gh", "issue", "edit", "1", "--repo", "IronbellyOrg/IronClaude"],
-    ["gh", "pr", "create", "--repo", "IronbellyOrg/IronClaude"],
-    ["gh", "pr", "view", "5", "--json", "files"],
-    ["gh", "api", "repos/IronbellyOrg/IronClaude"],
-    ["gh", "api", "repos/IronbellyOrg/IronClaude", "-X", "POST"],
-    ["gh", "api", "repos/IronbellyOrg/IronClaude/issues/1/comments", "--method", "POST"],
-    ["gh", "api", "repos/SuperClaude-Org/SuperClaude_Framework", "--method", "GET"],
-    ["gh", "api", "graphql", "-f", 'query=mutation { addComment { id } }'],
-    ["gh", "api", "graphql", "-f", "query=query { viewer { login } }"],
-    ["gh", "api", "search/issues", "--method", "GET", "-f", "q=claim repo:IronbellyOrg/IronClaude"],
-    ["gh", "search", "issues", "sc:issue:claim", "--match", "comments"],
-    ["gh", "repo", "list", "SuperClaude-Org"],
-    ["gh", "label", "create", "x"],
-    ["git", "push"],
-]
-
-
-@pytest.mark.parametrize("args", GOOD)
-def test_validator_accepts_read_only_calls(args):
-    check_gh_args(args)
-
-
-@pytest.mark.parametrize("args", BAD)
-def test_validator_rejects_writes_and_unnamed_repositories(args):
-    with pytest.raises(AssertionError):
-        check_gh_args(args)
-
-
-def test_every_gh_tool_has_a_driver():
-    missing = [p.stem for p in tool_files() if uses_gh(p) and p.stem not in DRIVERS]
-    assert not missing, f"tools that call gh without a driver in test_gh_calls.py: {missing}"
-
-
-def test_no_tool_names_a_write_subcommand_or_a_mutation():
-    pattern = re.compile(r'"(issue|pr)"\s*,\s*"(comment|edit|create|close|reopen|merge|review)"|mutation', re.I)
-    bad = [p.name for p in tool_files() if pattern.search(p.read_text(encoding="utf-8"))]
-    assert not bad, f"write subcommand or mutation in: {bad}"
-
-
-@pytest.mark.parametrize("name", sorted(DRIVERS))
-def test_every_gh_call_of_each_tool_is_validated_at_run_time(name):
-    # The harness raises AssertionError on the first call that breaks a rule.
-    gh = DRIVERS[name](None)
-    assert gh.calls, f"{name} made no gh call through the harness"
-    assert any(c[0] == "gh" for c in gh.calls)
diff --git a/.dev/estimation/tools/visibility.py b/.dev/estimation/tools/visibility.py
index 5869f7625..515c87efd 100644
--- a/.dev/estimation/tools/visibility.py
+++ b/.dev/estimation/tools/visibility.py
@@ -1,130 +1,9 @@
-"""Visibility gate and output router for the estimation evidence tools.
+"""Stub: the module moved to ``superclaude.cli.estimate.visibility``.
 
-The gate asks GitHub (read only) whether a repository is public. Anything
-other than a clear "public, not archived" answer counts as non_public, so a
-failure never leaks private data into a committed path.
-
-The router decides where a per-record file may be written:
-
-- public repository: ``.dev/estimation/dataset/pending/`` (committed) or
-  anywhere under ``.dev/estimation/local/``;
-- non-public repository: anywhere under ``.dev/estimation/local/`` only.
-
-Anything else raises ``RouteError``. ``finalize`` moves the pending folders
-into folders named by the snapshot identifier.
+``tools.visibility`` is the same module object, so ``from tools import visibility``
+keeps working for the tools and tests that stay in this folder.
 """
-from __future__ import annotations
-
-import json
-import re
-import shutil
-import subprocess
-from pathlib import Path
-
-ROOT = Path(".dev/estimation")
-PUBLIC = "public"
-NON_PUBLIC = "non_public"
-_SNAPSHOT_ID = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
-
-
-class RouteError(Exception):
-    """A write or finalize that the router refuses."""
-
-
-def _run_gh(args):
-    """Run a gh command; return (returncode, stdout). Never raises on failure."""
-    try:
-        proc = subprocess.run(args, capture_output=True, text=True, timeout=60)
-    except (OSError, subprocess.SubprocessError):
-        return 1, ""
-    return proc.returncode, proc.stdout
-
-
-def classify(owner_repo, runner=_run_gh):
-    """Return ``public`` only for a public, non-archived repository."""
-    owner, _, repo = owner_repo.partition("/")
-    if not owner or not repo or "/" in repo:
-        return NON_PUBLIC
-    try:
-        rc, out = runner(["gh", "api", f"repos/{owner}/{repo}", "--method", "GET"])
-        data = json.loads(out)
-    except (ValueError, OSError, TypeError):
-        return NON_PUBLIC
-    if rc != 0 or not isinstance(data, dict):
-        return NON_PUBLIC
-    if data.get("visibility") == "public" and data.get("archived") is False:
-        return PUBLIC
-    return NON_PUBLIC
-
-
-def pending_root(visibility, root=ROOT):
-    root = Path(root)
-    if visibility == PUBLIC:
-        return root / "dataset" / "pending"
-    return root / "local" / "pending"
-
-
-def _inside(path, folder):
-    path, folder = Path(path).resolve(), Path(folder).resolve()
-    return path == folder or folder in path.parents
-
-
-def check_write(visibility, path, root=ROOT):
-    """Raise RouteError unless a per-record file may be written at ``path``."""
-    root = Path(root)
-    in_local = _inside(path, root / "local")
-    if visibility == PUBLIC:
-        if in_local or _inside(path, pending_root(PUBLIC, root)):
-            return Path(path)
-        raise RouteError(f"public per-record write outside dataset/pending/ and local/: {path}")
-    if in_local:
-        return Path(path)
-    raise RouteError(f"non-public per-record write outside local/: {path}")
-
-
-def write_record(visibility, path, text, root=ROOT):
-    """Write one per-record file after the router has checked the path."""
-    target = check_write(visibility, path, root)
-    target.parent.mkdir(parents=True, exist_ok=True)
-    target.write_text(text, encoding="utf-8")
-    return target
-
-
-def write_aggregate_counts(owner_repo, counts, root=ROOT):
-    """Write the committed counts-only file of a non-public repository.
-
-    Every value must be a plain integer, so no per-record data can ride along.
-    """
-    if not counts or any(
-        not isinstance(k, str) or isinstance(v, bool) or not isinstance(v, int)
-        for k, v in counts.items()
-    ):
-        raise RouteError("aggregate counts must be a non-empty mapping of str to int")
-    name = owner_repo.replace("/", "__")
-    target = Path(root) / "dataset" / "pending" / "aggregate" / f"{name}.json"
-    target.parent.mkdir(parents=True, exist_ok=True)
-    body = json.dumps({"repository": owner_repo, "counts": dict(sorted(counts.items()))}, indent=2)
-    target.write_text(body + "\n", encoding="utf-8")
-    return target
-
-
-def finalize(snapshot_id, root=ROOT):
-    """Move both pending roots into folders named ``snapshot_id``.
+import importlib
+import sys
 
-    Refuses to overwrite an existing identifier folder (on either side) and
-    checks both sides before moving anything.
-    """
-    if not _SNAPSHOT_ID.match(snapshot_id or ""):
-        raise RouteError(f"invalid snapshot id: {snapshot_id!r}")
-    root = Path(root)
-    pairs = [(root / "dataset" / "pending", root / "dataset" / snapshot_id),
-             (root / "local" / "pending", root / "local" / snapshot_id)]
-    for _, dst in pairs:
-        if dst.exists():
-            raise RouteError(f"snapshot folder already exists: {dst}")
-    moved = [(src, dst) for src, dst in pairs if src.exists()]
-    if not moved:
-        raise RouteError("nothing to finalize: no pending folder exists")
-    for src, dst in moved:
-        shutil.move(str(src), str(dst))
-    return [dst for _, dst in moved]
+sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.visibility")
diff --git a/src/superclaude/cli/estimate/__init__.py b/src/superclaude/cli/estimate/__init__.py
new file mode 100644
index 000000000..f5ff047ee
--- /dev/null
+++ b/src/superclaude/cli/estimate/__init__.py
@@ -0,0 +1 @@
+"""Evidence tools of the claim estimator, promoted from `.dev/estimation/tools`."""
diff --git a/src/superclaude/cli/estimate/acquire.py b/src/superclaude/cli/estimate/acquire.py
new file mode 100644
index 000000000..b91aac488
--- /dev/null
+++ b/src/superclaude/cli/estimate/acquire.py
@@ -0,0 +1,555 @@
+"""Acquire raw issue, comment, pull request, commit and edit-history data (read only).
+
+For each in-scope repository of ``survey.json`` this stores every response page
+under ``raw/<owner>__<repo>/`` of the pending folder the visibility gate routes it
+to (public: ``dataset/pending/``, otherwise ``local/pending/``). Run from the
+repository root: ``uv run python .dev/estimation/tools/acquire.py``.
+
+What is stored, and what is left out (recorded in ``index.json`` as ``reduced_fields``):
+
+- The closed issue list, every comment of every closed issue, the closed pull request
+  list, and for every merged pull request its detail, full changed-file list and commit
+  list. Calls are paced against the hourly limit (``ensure_budget``).
+- Fields no later task reads are dropped to keep the committed data small: the diff
+  text and URLs of each changed file, and everything of a commit and a pull request
+  except the listed fields (``REDUCED``).
+- In the timeline of a public repository, a cross reference that comes from another
+  repository is stored in full only when that repository is public; otherwise it is
+  redacted, so private titles and bodies never reach a committed path.
+"""
+
+from __future__ import annotations
+
+import hashlib
+import json
+import re
+import shutil
+import time
+from pathlib import Path
+
+from superclaude.cli.estimate import visibility
+from superclaude.cli.estimate.survey import Gh, SurveyError, _run_gh, retry_bound
+
+MARKER = "sc:issue:claim"
+PER_PAGE = 100
+MAX_PAGES = 200
+RAW_LIMIT = 1_000_000  # bytes; stored pages stay under 1000 KB
+FILES_CAP = 3000  # the pulls/<n>/files endpoint returns at most this many files
+BUDGET_CHECK_EVERY = 100  # calls between rate-limit checks
+BUDGET_FLOOR = 200  # wait for the reset when fewer core calls than this remain
+
+
+def visibility_owner():
+    return "IronbellyOrg"
+
+
+def _pr_fields(p):
+    keep = {
+        k: p.get(k)
+        for k in (
+            "number",
+            "html_url",
+            "title",
+            "state",
+            "merged",
+            "merged_at",
+            "created_at",
+            "closed_at",
+            "body",
+            "changed_files",
+            "commits",
+            "additions",
+            "deletions",
+        )
+        if k in p
+    }
+    for side in ("head", "base"):
+        if side in p:
+            keep[side] = {"ref": (p[side] or {}).get("ref")}
+    return keep
+
+
+def _commit_fields(c):
+    commit = c.get("commit") or {}
+    return {
+        "sha": c.get("sha"),
+        "parents": [{"sha": x.get("sha")} for x in c.get("parents", [])],
+        "commit": {
+            "author": {"date": (commit.get("author") or {}).get("date")},
+            "committer": {"date": (commit.get("committer") or {}).get("date")},
+        },
+    }
+
+
+def _file_fields(f):
+    return {
+        k: v
+        for k, v in f.items()
+        if k not in ("patch", "blob_url", "raw_url", "contents_url")
+    }
+
+
+REDUCED = {  # kind -> (function applied to every stored item, plain description for index.json)
+    "pulls": (
+        _pr_fields,
+        "kept number, html_url, title, state, merged, merged_at, created_at, closed_at, body, "
+        "head.ref, base.ref",
+    ),
+    "pull_detail": (
+        _pr_fields,
+        "kept the same fields plus changed_files, commits, additions, deletions",
+    ),
+    "pull_files": (_file_fields, "dropped patch, blob_url, raw_url, contents_url"),
+    "pull_commits": (
+        _commit_fields,
+        "kept sha, parents[].sha, commit.author.date, commit.committer.date",
+    ),
+}
+
+_BRANCH = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")
+_KEYWORD = re.compile(
+    r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+(?:([\w.-]+/[\w.-]+))?#(\d+)",
+    re.I,
+)
+
+
+class AcquireError(Exception):
+    """Base class of named acquisition stops."""
+
+
+class TruncatedEnumeration(AcquireError):
+    """A paginated list came back shorter than the count GitHub declares for it."""
+
+
+class RetriesExhausted(AcquireError):
+    """A call kept failing after the retry bound of policy.json."""
+
+
+def page_text(obj):
+    """Deterministic page text: sorted keys, one final newline, no trailing spaces."""
+    text = json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
+    if any(line.endswith((" ", "\t")) for line in text.split("\n")):
+        raise AcquireError("page would hold trailing whitespace")
+    return text
+
+
+def split_items(items, limit):
+    """Split a list into chunks whose page text stays at or under ``limit`` bytes."""
+    if len(page_text(items).encode("utf-8")) <= limit or len(items) <= 1:
+        if len(page_text(items).encode("utf-8")) > limit:
+            raise AcquireError("a single item is larger than the page limit")
+        return [items]
+    mid = len(items) // 2
+    return split_items(items[:mid], limit) + split_items(items[mid:], limit)
+
+
+class Store:
+    """Writes raw pages through the visibility router and counts files and items per repository."""
+
+    def __init__(self, root, vis_by_repo):
+        self.root, self.vis = Path(root), vis_by_repo
+        self.files, self.items, self.queries = {}, {}, {}
+
+    def folder(self, repo):
+        return (
+            visibility.pending_root(self.vis[repo], self.root)
+            / "raw"
+            / repo.replace("/", "__")
+        )
+
+    def reset(self, repo):
+        """Remove this repository's earlier raw pages so a rerun cannot leave stale split pages."""
+        target = self.folder(repo)
+        expected = visibility.pending_root(self.vis[repo], self.root) / "raw"
+        if target.parent != expected:
+            raise AcquireError(f"refusing to clear {target}")
+        shutil.rmtree(target, ignore_errors=True)
+
+    def put(self, repo, kind, name, data):
+        base = self.folder(repo) / kind
+        chunks = split_items(data, RAW_LIMIT) if isinstance(data, list) else [data]
+        for i, chunk in enumerate(chunks, 1):
+            suffix = f"-s{i:02d}" if len(chunks) > 1 else ""
+            text = page_text(chunk)
+            if len(text.encode("utf-8")) > RAW_LIMIT:
+                raise AcquireError(f"page {name} is over the size limit")
+            path = base / f"{name}{suffix}.json"
+            visibility.write_record(self.vis[repo], path, text, self.root)
+            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
+            visibility.write_record(
+                self.vis[repo],
+                path.with_name(path.name + ".sha256"),
+                digest + "\n",
+                self.root,
+            )
+        n = len(data) if isinstance(data, list) else 1
+        self.files.setdefault(repo, {})[kind] = self.files.get(repo, {}).get(
+            kind, 0
+        ) + len(chunks)
+        self.items.setdefault(repo, {})[kind] = (
+            self.items.get(repo, {}).get(kind, 0) + n
+        )
+        return len(chunks)
+
+    def note_query(self, repo, kind, args):
+        text = " ".join(args)
+        text = text.replace(repo, "<repo>")
+        text = re.sub(r"/(\d+)(?=/|$| )", "/<n>", text)
+        text = re.sub(r"(?<!per_)page=\d+", "page=<p>", text)
+        text = re.sub(r'(node\(id: ")[^"]+', r"\1<id>", text)
+        text = re.sub(r'(after: ")[^"]+', r"\1<cursor>", text)
+        self.queries.setdefault(repo, {}).setdefault(kind, [])
+        if text not in self.queries[repo][kind]:
+            self.queries[repo][kind].append(text)
+
+
+class Acquirer:
+    def __init__(self, gh, store, classify=None, sleeper=time.sleep, clock=time.time):
+        self.gh, self.store, self.sleeper, self.clock = gh, store, sleeper, clock
+        self._classify, self._seen, self.calls, self.waited, self.repo = (
+            classify,
+            {},
+            0,
+            0,
+            None,
+        )
+
+    def call(self, args):
+        self.calls += 1
+        if self.calls % BUDGET_CHECK_EVERY == 0 and self.repo:
+            self.ensure_budget(self.repo)
+        try:
+            return self.gh.json(args)
+        except SurveyError as exc:
+            raise RetriesExhausted(f"{' '.join(args[:3])}: {exc}") from exc
+
+    def ensure_budget(self, repo):
+        """Wait for the hourly reset when the remaining core calls fall below BUDGET_FLOOR.
+
+        Reads the rate-limit headers of one repository call (``--include``), so the call
+        still names its repository.
+        """
+        rc, out = self.gh.runner(
+            ["gh", "api", f"repos/{repo}", "--method", "GET", "--include"]
+        )
+        remaining = re.search(
+            r"^x-ratelimit-remaining:\s*(\d+)", out or "", re.I | re.M
+        )
+        reset = re.search(r"^x-ratelimit-reset:\s*(\d+)", out or "", re.I | re.M)
+        if rc == 0 and remaining and reset and int(remaining.group(1)) < BUDGET_FLOOR:
+            pause = max(int(reset.group(1)) - self.clock(), 0) + 5
+            self.waited += pause
+            self.sleeper(pause)
+
+    def other_is_public(self, full_name):
+        if full_name not in self._seen:
+            # Only IronbellyOrg repositories are ever queried; any other origin counts as not shown to be public.
+            ours = bool(full_name) and full_name.startswith(visibility_owner() + "/")
+            self._seen[full_name] = (
+                ours and self._classify(full_name) == visibility.PUBLIC
+            )
+        return self._seen[full_name]
+
+    def sanitize_timeline(self, repo, events):
+        """In a public repository, keep a cross reference from another repository only if that one is public."""
+        if self.store.vis[repo] != visibility.PUBLIC:
+            return events
+        out = []
+        for e in events:
+            issue = (e.get("source") or {}).get("issue")
+            if e.get("event") == "cross-referenced" and issue is not None:
+                repository = issue.get("repository") or {}
+                origin = (
+                    repository.get("full_name")
+                    or (issue.get("repository_url") or "").split("/repos/")[-1]
+                )
+                if origin.lower() != repo.lower() and not self.other_is_public(origin):
+                    e = {
+                        "event": e["event"],
+                        "created_at": e.get("created_at"),
+                        "id": e.get("id"),
+                        "source": {
+                            "redacted": "cross reference from a non-public repository"
+                        },
+                    }
+            out.append(e)
+        return out
+
+    def paged(self, repo, path, kind, name, extra=()):
+        items, page = [], 1
+        while True:
+            args = [
+                "gh",
+                "api",
+                path,
+                "--method",
+                "GET",
+                "-f",
+                f"per_page={PER_PAGE}",
+                "-f",
+                f"page={page}",
+                *extra,
+            ]
+            self.store.note_query(repo, kind, args)
+            data = self.call(args)
+            if not isinstance(data, list):
+                raise AcquireError(f"{path}: expected a list")
+            kept = self.shape(repo, kind, data)
+            self.store.put(repo, kind, f"{name}-p{page:03d}", kept)
+            items.extend(kept)
+            if len(data) < PER_PAGE:
+                return items
+            page += 1
+            if page > MAX_PAGES:
+                raise TruncatedEnumeration(f"{path}: more than {MAX_PAGES} pages")
+
+    def shape(self, repo, kind, data):
+        if kind == "timeline":
+            return self.sanitize_timeline(repo, data)
+        if kind in REDUCED:
+            return [REDUCED[kind][0](item) for item in data]
+        return data
+
+    def graphql(self, repo, kind, name, query):
+        args = ["gh", "api", "graphql", "-f", f"query={query}"]
+        self.store.note_query(repo, kind, args)
+        data = self.call(args)
+        if data.get("errors"):
+            raise AcquireError(
+                f"GraphQL errors for {name}: {str(data['errors'])[:200]}"
+            )
+        self.store.put(repo, kind, name, data)
+        return data
+
+    def acquire_repository(self, repo):
+        owner, name = repo.split("/")
+        self.repo = repo
+        self.store.reset(repo)
+        closed_all = self.paged(
+            repo, f"repos/{repo}/issues", "issues", "issues", ("-f", "state=closed")
+        )
+        issues = [i for i in closed_all if "pull_request" not in i]
+        claimed, claim_comments = {}, {}
+        for issue in issues:
+            n = issue["number"]
+            comments = []
+            if issue.get("comments", 0):
+                comments = self.paged(
+                    repo,
+                    f"repos/{repo}/issues/{n}/comments",
+                    "comments",
+                    f"comments-{n}",
+                )
+            if len(comments) != issue.get("comments", 0):
+                raise TruncatedEnumeration(
+                    f"{repo}#{n}: {len(comments)} comments acquired, {issue.get('comments')} declared"
+                )
+            hits = [c for c in comments if MARKER in (c.get("body") or "")]
+            if hits:
+                claimed[n] = [c["id"] for c in hits]
+                claim_comments[n] = hits
+        pulls = self.paged(
+            repo, f"repos/{repo}/pulls", "pulls", "pulls-list", ("-f", "state=closed")
+        )
+        merged = {p["number"]: p for p in pulls if p.get("merged_at")}
+        timeline_prs = {}
+        for n in sorted(claimed):
+            events = self.paged(
+                repo, f"repos/{repo}/issues/{n}/timeline", "timeline", f"timeline-{n}"
+            )
+            timeline_prs[n] = {
+                e["source"]["issue"]["number"]
+                for e in events
+                if e.get("event") == "cross-referenced"
+                and "pull_request" in e.get("source", {}).get("issue", {})
+                and e["source"]["issue"].get("repository", {}).get("full_name", repo)
+                == repo
+            }
+        candidates = link_candidates(repo, sorted(claimed), merged, timeline_prs)
+        details = {pr: self.acquire_pull_request(repo, pr) for pr in sorted(merged)}
+        for n in sorted(claim_comments):
+            for comment in claim_comments[n]:
+                self.acquire_edits(repo, owner, name, comment)
+        index = {
+            "repository": repo,
+            "closed_issues": sorted(i["number"] for i in issues),
+            "claimed_issues": {
+                str(n): sorted(ids) for n, ids in sorted(claimed.items())
+            },
+            "candidates": {str(n): prs for n, prs in sorted(candidates.items())},
+            "merged_pull_requests_listed": len(merged),
+            "reduced_fields": {k: v[1] for k, v in REDUCED.items()},
+            "pull_requests": {str(n): d for n, d in sorted(details.items())},
+        }
+        self.store.put(repo, "index", "index", index)
+        derived = self.store.items.setdefault(repo, {})
+        derived["closed_issues"] = len(issues)
+        derived["claimed_issues"] = len(claimed)
+        derived["claim_comments"] = sum(len(v) for v in claim_comments.values())
+        derived["merged_pull_requests"] = len(merged)
+        derived["pull_requests_expanded"] = len(details)
+        derived["files_truncated"] = sum(
+            1 for d in details.values() if d["files_truncated"]
+        )
+        return index
+
+    def acquire_pull_request(self, repo, number):
+        detail_args = ["gh", "api", f"repos/{repo}/pulls/{number}", "--method", "GET"]
+        self.store.note_query(repo, "pull_detail", detail_args)
+        detail = self.call(detail_args)
+        self.store.put(repo, "pull_detail", f"pull-{number}", _pr_fields(detail))
+        files = self.paged(
+            repo, f"repos/{repo}/pulls/{number}/files", "pull_files", f"files-{number}"
+        )
+        commits = self.paged(
+            repo,
+            f"repos/{repo}/pulls/{number}/commits",
+            "pull_commits",
+            f"commits-{number}",
+        )
+        if len(commits) < detail.get("commits", 0):
+            raise TruncatedEnumeration(
+                f"{repo}#{number}: {len(commits)} commits acquired, {detail.get('commits')} declared"
+            )
+        declared = detail.get("changed_files", 0)
+        truncated = len(files) < declared or declared >= FILES_CAP
+        return {
+            "changed_files": declared,
+            "paths_acquired": len(files),
+            "files_truncated": truncated,
+            "commits_acquired": len(commits),
+        }
+
+    def acquire_edits(self, repo, owner, name, comment):
+        pages, after = 0, ""
+        while True:
+            cursor = f', after: "{after}"' if after else ""
+            query = (
+                f'query {{ repository(owner: "{owner}", name: "{name}") {{ nameWithOwner }} '
+                f'node(id: "{comment["node_id"]}") {{ ... on IssueComment {{ databaseId '
+                f"userContentEdits(first: 100{cursor}) {{ nodes {{ createdAt editedAt deletedAt diff }} "
+                f"pageInfo {{ hasNextPage endCursor }} }} }} }} }}"
+            )
+            data = self.graphql(
+                repo, "claim_edits", f"edits-{comment['id']}-p{pages + 1:03d}", query
+            )
+            pages += 1
+            if not (data.get("data") or {}).get("node"):
+                raise AcquireError(
+                    f"claim comment {comment['id']} not found by node id"
+                )
+            info = data["data"]["node"]["userContentEdits"]["pageInfo"]
+            if not info["hasNextPage"]:
+                return pages
+            after = info["endCursor"]
+
+
+def link_candidates(repo, claimed_numbers, merged, timeline_prs):
+    """Merged pull requests that may link to each claimed issue (timeline, branch, keyword)."""
+    found = {n: set(timeline_prs.get(n, ())) & set(merged) for n in claimed_numbers}
+    wanted = set(claimed_numbers)
+    for number, pr in merged.items():
+        m = _BRANCH.search((pr.get("head") or {}).get("ref") or "")
+        if m and int(m.group(1)) in wanted:
+            found[int(m.group(1))].add(number)
+        for target_repo, issue in _KEYWORD.findall(pr.get("body") or ""):
+            if (not target_repo or target_repo.lower() == repo.lower()) and int(
+                issue
+            ) in wanted:
+                found[int(issue)].add(number)
+    return {n: sorted(prs) for n, prs in found.items()}
+
+
+def load_pages(folder, kind, prefix=""):
+    """Read stored pages of one kind back (hash checked); lists are concatenated.
+
+    ``prefix`` matches the start of the page name; a prefix ending in ``.json`` names one exact page.
+    """
+    out = []
+    pattern = prefix if prefix.endswith(".json") else f"{prefix}*.json"
+    for path in sorted((Path(folder) / kind).glob(pattern)):
+        raw = path.read_bytes()
+        expected = path.with_name(path.name + ".sha256").read_text().strip()
+        if hashlib.sha256(raw).hexdigest() != expected:
+            raise AcquireError(f"hash mismatch: {path}")
+        data = json.loads(raw)
+        out.extend(data) if isinstance(data, list) else out.append(data)
+    return out
+
+
+def run(
+    runner=_run_gh,
+    sleeper=time.sleep,
+    root=visibility.ROOT,
+    bound=None,
+    survey_path=None,
+    clock=time.time,
+):
+    root = Path(root)
+    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
+    survey = json.loads(survey_path.read_text(encoding="utf-8"))
+    gh = Gh(runner, sleeper, retry_bound(root) if bound is None else bound)
+    vis = {repo: visibility.classify(repo, runner) for repo in survey["in_scope"]}
+    store = Store(root, vis)
+    acq = Acquirer(
+        gh,
+        store,
+        classify=lambda r: visibility.classify(r, runner),
+        sleeper=sleeper,
+        clock=clock,
+    )
+    for repo in survey["in_scope"]:
+        acq.acquire_repository(repo)
+    summary = {
+        "schema_version": "1",
+        "note": "files = stored page files per kind; items = entries in them (issues includes pull requests)",
+        "repositories": [
+            {
+                "repository": repo,
+                "visibility": vis[repo],
+                "files": dict(sorted(store.files.get(repo, {}).items())),
+                "items": dict(sorted(store.items.get(repo, {}).items())),
+            }
+            for repo in survey["in_scope"]
+        ],
+    }
+    visibility.write_record(
+        visibility.PUBLIC,
+        root / "dataset" / "pending" / "acquire-summary.json",
+        page_text(_counts_only(summary)),
+        root,
+    )
+    for kind_vis, folder, label in (
+        (visibility.PUBLIC, "dataset", "queries.json"),
+        (visibility.NON_PUBLIC, "local", "queries-local.json"),
+    ):
+        q = {r: k for r, k in store.queries.items() if vis[r] == kind_vis}
+        visibility.write_record(
+            kind_vis, root / folder / "pending" / label, page_text(q), root
+        )
+    return summary
+
+
+def _counts_only(summary):
+    """The committed summary holds names and counts, never per-record values."""
+    for entry in summary["repositories"]:
+        if not all(
+            isinstance(v, int)
+            for part in ("files", "items")
+            for v in entry[part].values()
+        ):
+            raise AcquireError("summary may hold counts only")
+    return summary
+
+
+if __name__ == "__main__":
+    result = run()
+    for entry in result["repositories"]:
+        print(
+            entry["repository"],
+            entry["visibility"],
+            "files per kind:",
+            entry["files"],
+            "items:",
+            entry["items"],
+        )
diff --git a/src/superclaude/cli/estimate/adapters.py b/src/superclaude/cli/estimate/adapters.py
new file mode 100644
index 000000000..b6063840d
--- /dev/null
+++ b/src/superclaude/cli/estimate/adapters.py
@@ -0,0 +1,106 @@
+"""Interval records and a registry of time-source adapters.
+
+Every adapter turns one kind of source (session transcripts today; Orca worker records, watcher audit records
+later) into the same interval record, so the aggregation code never changes when a source is added:
+
+    interval = {source, issue_key, start, end, session_id, agent_kind,
+                prev_type, next_type, prev_session_id, next_session_id}
+
+``issue_key`` is ``<owner>/<repo>#<number>`` in lower case, the same as a dataset ``record_key``. ``start`` and
+``end`` are the ISO timestamps of the two events that bound the interval; ``prev_type`` and ``next_type`` are the
+``type`` values of those two events and ``prev_session_id`` / ``next_session_id`` their session identifiers.
+"""
+
+from __future__ import annotations
+
+from datetime import datetime
+
+FIELDS = (
+    "source",
+    "issue_key",
+    "start",
+    "end",
+    "session_id",
+    "agent_kind",
+    "prev_type",
+    "next_type",
+    "prev_session_id",
+    "next_session_id",
+)
+
+ADAPTERS = {}  # name -> callable(context) returning a list of interval dicts
+
+
+class AdapterError(Exception):
+    """An adapter returned a malformed interval."""
+
+
+def register(name, fn):
+    """Add an adapter; a later call with the same name replaces it."""
+    ADAPTERS[name] = fn
+    return fn
+
+
+def unregister(name):
+    ADAPTERS.pop(name, None)
+
+
+def seconds(text):
+    return datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()
+
+
+def make_interval(
+    source,
+    issue_key,
+    start,
+    end,
+    session_id,
+    agent_kind,
+    prev_type,
+    next_type,
+    prev_session_id=None,
+    next_session_id=None,
+):
+    return {
+        "source": source,
+        "issue_key": issue_key,
+        "start": start,
+        "end": end,
+        "session_id": session_id,
+        "agent_kind": agent_kind,
+        "prev_type": prev_type,
+        "next_type": next_type,
+        "prev_session_id": prev_session_id
+        if prev_session_id is not None
+        else session_id,
+        "next_session_id": next_session_id
+        if next_session_id is not None
+        else session_id,
+    }
+
+
+def check(interval):
+    missing = [f for f in FIELDS if f not in interval]
+    if missing:
+        raise AdapterError(f"interval lacks {missing}: {interval!r}")
+    if seconds(interval["end"]) < seconds(interval["start"]):
+        raise AdapterError(f"interval ends before it starts: {interval!r}")
+    return interval
+
+
+def collect(context, names=None):
+    """Run every registered adapter (or the named ones) and return all intervals, sorted and checked."""
+    out = []
+    for name in names if names is not None else sorted(ADAPTERS):
+        out.extend(check(i) for i in ADAPTERS[name](context))
+    out.sort(
+        key=lambda i: (
+            i["issue_key"],
+            seconds(i["start"]),
+            seconds(i["end"]),
+            i["source"],
+            str(i["session_id"]),
+            i["agent_kind"],
+        )
+    )
+    return out
diff --git a/src/superclaude/cli/estimate/survey.py b/src/superclaude/cli/estimate/survey.py
new file mode 100644
index 000000000..123f9b68d
--- /dev/null
+++ b/src/superclaude/cli/estimate/survey.py
@@ -0,0 +1,287 @@
+"""Survey the IronbellyOrg repositories for claim data (read only).
+
+Writes ``dataset/pending/survey.json`` (counts for every repository, lists only
+for public ones) and ``local/pending/survey-local.json`` (lists and read time of
+non-public repositories). Run from the repository root:
+``uv run python .dev/estimation/tools/survey.py``.
+
+The claim search is ``gh search issues sc:issue:claim --match comments --repo <r>``
+(the unquoted form; a quoted ``"sc:issue:claim"`` is rejected by the CLI).
+Task 4 scans the comments themselves for the marker; the search is the survey.
+"""
+
+from __future__ import annotations
+
+import json
+import subprocess
+import time
+from datetime import datetime, timezone
+from pathlib import Path
+
+from superclaude.cli.estimate import visibility
+
+OWNER = "IronbellyOrg"
+KNOWN_POSITIVE = ("IronbellyOrg/IronClaude", 721)
+MARKER = "sc:issue:claim"
+SEARCH_CAP = 1000
+SEARCH_PAUSE_SECONDS = 2.5  # the search API allows 30 requests a minute
+
+
+class SurveyError(Exception):
+    """Base class of named survey stops."""
+
+
+class RecallCheckFailed(SurveyError):
+    """The known claim of issue 721 was not found; a zero count cannot be trusted."""
+
+
+class NoInScopeRepositories(SurveyError):
+    """No repository holds a claim comment."""
+
+
+def _run_gh(args):
+    try:
+        proc = subprocess.run(args, capture_output=True, text=True, timeout=120)
+    except (OSError, subprocess.SubprocessError) as exc:
+        return 1, str(exc)
+    return proc.returncode, proc.stdout if proc.returncode == 0 else (
+        proc.stderr or proc.stdout
+    )
+
+
+def _now():
+    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def retry_bound(root=visibility.ROOT):
+    policy = json.loads((Path(root) / "policy.json").read_text(encoding="utf-8"))
+    return int(policy["acquisition_retry_bound"]["illustration"])
+
+
+class Gh:
+    """Bounded-retry wrapper around a runner; every failure is an exception here."""
+
+    def __init__(self, runner, sleeper, bound):
+        self.runner, self.sleeper, self.bound = runner, sleeper, max(1, bound)
+
+    def json(self, args, pause=0.0):
+        last = ""
+        for attempt in range(self.bound):
+            if pause:
+                self.sleeper(pause)
+            rc, out = self.runner(args)
+            if rc == 0:
+                try:
+                    return json.loads(out)
+                except ValueError:
+                    last = "invalid JSON"
+            else:
+                last = (out or "").strip()[:200] or f"exit {rc}"
+            if attempt + 1 < self.bound:
+                self.sleeper(2**attempt)
+        raise SurveyError(last)
+
+
+def list_repositories(gh):
+    data = gh.json(
+        ["gh", "repo", "list", OWNER, "--limit", "200", "--json", "nameWithOwner"]
+    )
+    return sorted(r["nameWithOwner"] for r in data)
+
+
+def search_claims(gh, repo):
+    """Return (claimed items [{number,state}], cap_reached) for one repository.
+
+    The CLI returns at most SEARCH_CAP results and does not report the real total, so
+    when the cap is reached the count is a lower bound (flagged by cap_reached).
+    """
+    items = gh.json(
+        [
+            "gh",
+            "search",
+            "issues",
+            MARKER,
+            "--match",
+            "comments",
+            "--repo",
+            repo,
+            "--json",
+            "number,state",
+            "--limit",
+            str(SEARCH_CAP),
+        ],
+        pause=SEARCH_PAUSE_SECONDS,
+    )
+    return [{"number": i["number"], "state": i["state"]} for i in items], len(
+        items
+    ) >= SEARCH_CAP
+
+
+def closed_issue_counts(gh, repo):
+    """Return (closed_numbers, typed_count) from the GraphQL closed-issue connection."""
+    owner, name = repo.split("/")
+    numbers, typed, after = [], 0, None
+    while True:
+        cursor = f', after: "{after}"' if after else ""
+        query = (
+            f'query {{ repository(owner: "{owner}", name: "{name}") {{ issues(states: CLOSED, '
+            f"first: 100{cursor}) {{ nodes {{ number issueType {{ name }} }} "
+            f"pageInfo {{ hasNextPage endCursor }} }} }} }}"
+        )
+        data = gh.json(["gh", "api", "graphql", "-f", f"query={query}"])
+        conn = data["data"]["repository"]["issues"]
+        for node in conn["nodes"]:
+            numbers.append(node["number"])
+            typed += 1 if node.get("issueType") else 0
+        if not conn["pageInfo"]["hasNextPage"]:
+            return numbers, typed
+        after = conn["pageInfo"]["endCursor"]
+
+
+def field_values(gh, repo, number):
+    return gh.json(
+        [
+            "gh",
+            "api",
+            f"repos/{repo}/issues/{number}/issue-field-values",
+            "--method",
+            "GET",
+        ]
+    )
+
+
+def has_complexity(values):
+    return any(v.get("issue_field_name") == "Complexity" for v in values)
+
+
+def check_complexity_endpoint(gh):
+    """VERIFIED when the issue-field-values endpoint answers a GET with a list."""
+    try:
+        values = field_values(gh, KNOWN_POSITIVE[0], KNOWN_POSITIVE[1])
+    except SurveyError:
+        return "UNVERIFIED"
+    return "VERIFIED" if isinstance(values, list) else "UNVERIFIED"
+
+
+def recall_check(gh):
+    items, _ = search_claims(gh, KNOWN_POSITIVE[0])
+    return (
+        "found" if any(i["number"] == KNOWN_POSITIVE[1] for i in items) else "not_found"
+    )
+
+
+def survey_repository(gh, repo, visibility_value, endpoint_ok, now):
+    entry = {"repository": repo, "visibility": visibility_value}
+    try:
+        items, cap = search_claims(gh, repo)
+        numbers, typed = closed_issue_counts(gh, repo)
+        closed_claims = sorted(i["number"] for i in items if i["state"] == "closed")
+        filled = None
+        if items and endpoint_ok:
+            filled = sum(
+                1 for n in numbers if has_complexity(field_values(gh, repo, n))
+            )
+    except SurveyError as exc:
+        entry["error"] = str(exc)
+        return entry, [], now()
+    entry.update(
+        {
+            "claim_issues": len(items),
+            "claim_issues_closed": len(closed_claims),
+            "closed_issues": len(numbers),
+            "typed_closed_issues": typed,
+            "complexity_field_filled": filled,
+            "cap_reached": cap,
+        }
+    )
+    return entry, closed_claims, now()
+
+
+def run(runner=_run_gh, sleeper=time.sleep, now=_now, root=visibility.ROOT, bound=None):
+    root = Path(root)
+    gh = Gh(runner, sleeper, retry_bound(root) if bound is None else bound)
+    endpoint = check_complexity_endpoint(
+        gh
+    )  # first act: does the field endpoint answer a GET?
+    try:
+        recall = recall_check(gh)
+    except SurveyError as exc:
+        raise RecallCheckFailed(f"recall check could not run: {exc}") from exc
+    if recall != "found":
+        raise RecallCheckFailed(
+            f"the search did not find the known claim of issue {KNOWN_POSITIVE[1]} in "
+            f"{KNOWN_POSITIVE[0]}; zero hits cannot be read as no claims"
+        )
+    repos = list_repositories(gh)
+    local_lists, stamps = [], {"public": None, "non_public": None}
+    entries = []
+    for repo in repos:
+        vis = visibility.classify(repo, runner)
+        entry, closed_claims, stamp = survey_repository(
+            gh, repo, vis, endpoint == "VERIFIED", now
+        )
+        stamps[vis] = stamp
+        if vis == visibility.PUBLIC and "error" not in entry:
+            entry["claim_issue_numbers"] = closed_claims
+        if vis != visibility.PUBLIC and "error" not in entry and entry["claim_issues"]:
+            local_lists.append(
+                {"repository": repo, "claim_issue_numbers": closed_claims}
+            )
+        entries.append(entry)
+    ok = [e for e in entries if "error" not in e]
+    in_scope = [e["repository"] for e in ok if e["claim_issues"] > 0]
+    if not in_scope:
+        raise NoInScopeRepositories("no repository holds a claim comment")
+    doc = {
+        "schema_version": "1",
+        "owner": OWNER,
+        "recall_check": recall,
+        "complexity_endpoint": endpoint,
+        "claim_marker": MARKER,
+        "search_form": "gh search issues sc:issue:claim --match comments --repo <owner>/<repo> --json number,state --limit 1000",
+        "in_scope": in_scope,
+        "out_of_scope": [
+            {"repository": e["repository"], "claim_issues": 0}
+            for e in ok
+            if e["claim_issues"] == 0
+        ],
+        "unreadable": [
+            {"repository": e["repository"], "error": e["error"]}
+            for e in entries
+            if "error" in e
+        ],
+        "repositories": entries,
+    }
+    if stamps[visibility.PUBLIC]:
+        doc["read_time"] = stamps[visibility.PUBLIC]
+    visibility.write_record(
+        visibility.PUBLIC,
+        root / "dataset" / "pending" / "survey.json",
+        _dump(doc),
+        root,
+    )
+    local = {
+        "schema_version": "1",
+        "read_time": stamps[visibility.NON_PUBLIC],
+        "repositories": local_lists,
+    }
+    visibility.write_record(
+        visibility.NON_PUBLIC,
+        root / "local" / "pending" / "survey-local.json",
+        _dump(local),
+        root,
+    )
+    return doc
+
+
+def _dump(obj):
+    return json.dumps(obj, indent=2, sort_keys=True) + "\n"
+
+
+if __name__ == "__main__":
+    result = run()
+    print(
+        f"in scope: {len(result['in_scope'])}, out of scope: {len(result['out_of_scope'])}, "
+        f"unreadable: {len(result['unreadable'])}, recall check: {result['recall_check']}, "
+        f"complexity endpoint: {result['complexity_endpoint']}"
+    )
diff --git a/src/superclaude/cli/estimate/visibility.py b/src/superclaude/cli/estimate/visibility.py
new file mode 100644
index 000000000..a61bf989a
--- /dev/null
+++ b/src/superclaude/cli/estimate/visibility.py
@@ -0,0 +1,137 @@
+"""Visibility gate and output router for the estimation evidence tools.
+
+The gate asks GitHub (read only) whether a repository is public. Anything
+other than a clear "public, not archived" answer counts as non_public, so a
+failure never leaks private data into a committed path.
+
+The router decides where a per-record file may be written:
+
+- public repository: ``.dev/estimation/dataset/pending/`` (committed) or
+  anywhere under ``.dev/estimation/local/``;
+- non-public repository: anywhere under ``.dev/estimation/local/`` only.
+
+Anything else raises ``RouteError``. ``finalize`` moves the pending folders
+into folders named by the snapshot identifier.
+"""
+
+from __future__ import annotations
+
+import json
+import re
+import shutil
+import subprocess
+from pathlib import Path
+
+ROOT = Path(".dev/estimation")
+PUBLIC = "public"
+NON_PUBLIC = "non_public"
+_SNAPSHOT_ID = re.compile(r"^[A-Za-z0-9_-]{1,64}$")
+
+
+class RouteError(Exception):
+    """A write or finalize that the router refuses."""
+
+
+def _run_gh(args):
+    """Run a gh command; return (returncode, stdout). Never raises on failure."""
+    try:
+        proc = subprocess.run(args, capture_output=True, text=True, timeout=60)
+    except (OSError, subprocess.SubprocessError):
+        return 1, ""
+    return proc.returncode, proc.stdout
+
+
+def classify(owner_repo, runner=_run_gh):
+    """Return ``public`` only for a public, non-archived repository."""
+    owner, _, repo = owner_repo.partition("/")
+    if not owner or not repo or "/" in repo:
+        return NON_PUBLIC
+    try:
+        rc, out = runner(["gh", "api", f"repos/{owner}/{repo}", "--method", "GET"])
+        data = json.loads(out)
+    except (ValueError, OSError, TypeError):
+        return NON_PUBLIC
+    if rc != 0 or not isinstance(data, dict):
+        return NON_PUBLIC
+    if data.get("visibility") == "public" and data.get("archived") is False:
+        return PUBLIC
+    return NON_PUBLIC
+
+
+def pending_root(visibility, root=ROOT):
+    root = Path(root)
+    if visibility == PUBLIC:
+        return root / "dataset" / "pending"
+    return root / "local" / "pending"
+
+
+def _inside(path, folder):
+    path, folder = Path(path).resolve(), Path(folder).resolve()
+    return path == folder or folder in path.parents
+
+
+def check_write(visibility, path, root=ROOT):
+    """Raise RouteError unless a per-record file may be written at ``path``."""
+    root = Path(root)
+    in_local = _inside(path, root / "local")
+    if visibility == PUBLIC:
+        if in_local or _inside(path, pending_root(PUBLIC, root)):
+            return Path(path)
+        raise RouteError(
+            f"public per-record write outside dataset/pending/ and local/: {path}"
+        )
+    if in_local:
+        return Path(path)
+    raise RouteError(f"non-public per-record write outside local/: {path}")
+
+
+def write_record(visibility, path, text, root=ROOT):
+    """Write one per-record file after the router has checked the path."""
+    target = check_write(visibility, path, root)
+    target.parent.mkdir(parents=True, exist_ok=True)
+    target.write_text(text, encoding="utf-8")
+    return target
+
+
+def write_aggregate_counts(owner_repo, counts, root=ROOT):
+    """Write the committed counts-only file of a non-public repository.
+
+    Every value must be a plain integer, so no per-record data can ride along.
+    """
+    if not counts or any(
+        not isinstance(k, str) or isinstance(v, bool) or not isinstance(v, int)
+        for k, v in counts.items()
+    ):
+        raise RouteError("aggregate counts must be a non-empty mapping of str to int")
+    name = owner_repo.replace("/", "__")
+    target = Path(root) / "dataset" / "pending" / "aggregate" / f"{name}.json"
+    target.parent.mkdir(parents=True, exist_ok=True)
+    body = json.dumps(
+        {"repository": owner_repo, "counts": dict(sorted(counts.items()))}, indent=2
+    )
+    target.write_text(body + "\n", encoding="utf-8")
+    return target
+
+
+def finalize(snapshot_id, root=ROOT):
+    """Move both pending roots into folders named ``snapshot_id``.
+
+    Refuses to overwrite an existing identifier folder (on either side) and
+    checks both sides before moving anything.
+    """
+    if not _SNAPSHOT_ID.match(snapshot_id or ""):
+        raise RouteError(f"invalid snapshot id: {snapshot_id!r}")
+    root = Path(root)
+    pairs = [
+        (root / "dataset" / "pending", root / "dataset" / snapshot_id),
+        (root / "local" / "pending", root / "local" / snapshot_id),
+    ]
+    for _, dst in pairs:
+        if dst.exists():
+            raise RouteError(f"snapshot folder already exists: {dst}")
+    moved = [(src, dst) for src, dst in pairs if src.exists()]
+    if not moved:
+        raise RouteError("nothing to finalize: no pending folder exists")
+    for src, dst in moved:
+        shutil.move(str(src), str(dst))
+    return [dst for _, dst in moved]
diff --git a/tests/estimate/__init__.py b/tests/estimate/__init__.py
new file mode 100644
index 000000000..e69de29bb
diff --git a/.dev/estimation/tools/conftest.py b/tests/estimate/conftest.py
similarity index 77%
rename from .dev/estimation/tools/conftest.py
rename to tests/estimate/conftest.py
index 532a7509c..0ce06797c 100644
--- a/.dev/estimation/tools/conftest.py
+++ b/tests/estimate/conftest.py
@@ -4,15 +4,22 @@
 ``check_gh_args`` the moment it is made (read only, repository named, no write
 subcommand), then answered from the recorded routes.
 """
+
 import json
 import re
 
 OWNER = "IronbellyOrg"
-_GRAPHQL_REPO = re.compile(r'repository\(\s*owner:\s*"IronbellyOrg"\s*,\s*name:\s*"[^"]+"\s*\)')
+_GRAPHQL_REPO = re.compile(
+    r'repository\(\s*owner:\s*"IronbellyOrg"\s*,\s*name:\s*"[^"]+"\s*\)'
+)
 
 
 def _flag_value(args, flag):
-    return args[args.index(flag) + 1] if flag in args and args.index(flag) + 1 < len(args) else None
+    return (
+        args[args.index(flag) + 1]
+        if flag in args and args.index(flag) + 1 < len(args)
+        else None
+    )
 
 
 def check_gh_args(args):
@@ -30,10 +37,14 @@ def check_gh_args(args):
         _check_api(a)
     elif verb == ("search", "issues"):
         repo = _flag_value(a, "--repo")
-        assert repo and repo.startswith(OWNER + "/"), f"gh search issues needs --repo: {a}"
+        assert repo and repo.startswith(OWNER + "/"), (
+            f"gh search issues needs --repo: {a}"
+        )
     elif a[1] in ("pr", "issue") and a[2] in ("view", "list"):
         repo = _flag_value(a, "--repo")
-        assert repo and repo.startswith(OWNER + "/"), f"gh {a[1]} {a[2]} needs --repo: {a}"
+        assert repo and repo.startswith(OWNER + "/"), (
+            f"gh {a[1]} {a[2]} needs --repo: {a}"
+        )
     else:
         raise AssertionError(f"gh call not on the read-only allowlist: {a}")
 
@@ -42,13 +53,17 @@ def _check_api(a):
     path = a[2]
     assert "-X" not in a and "--input" not in a, f"write-capable gh api flag: {a}"
     if path == "graphql":
-        query = next((x[len("query="):] for x in a if x.startswith("query=")), "")
-        assert _GRAPHQL_REPO.search(query), f"GraphQL text must name owner and repository: {a}"
+        query = next((x[len("query=") :] for x in a if x.startswith("query=")), "")
+        assert _GRAPHQL_REPO.search(query), (
+            f"GraphQL text must name owner and repository: {a}"
+        )
         return
     assert _flag_value(a, "--method") == "GET", f"gh api needs --method GET: {a}"
     if path.startswith("repos/"):
         parts = path.split("/")
-        assert len(parts) >= 3 and parts[1] == OWNER and parts[2], f"repository not named: {a}"
+        assert len(parts) >= 3 and parts[1] == OWNER and parts[2], (
+            f"repository not named: {a}"
+        )
     else:
         raise AssertionError(f"gh api path not allowed: {a}")
 
diff --git a/.dev/estimation/tools/test_acquire.py b/tests/estimate/test_acquire.py
similarity index 51%
rename from .dev/estimation/tools/test_acquire.py
rename to tests/estimate/test_acquire.py
index d596ad2af..b762c1946 100644
--- a/.dev/estimation/tools/test_acquire.py
+++ b/tests/estimate/test_acquire.py
@@ -7,59 +7,161 @@ from pathlib import Path
 
 import pytest
 
-from tools import acquire, visibility
-from tools.conftest import GhHarness
+from superclaude.cli.estimate import acquire, visibility
+from tests.estimate.conftest import GhHarness
 
-POLICY = Path(__file__).resolve().parents[1] / "policy.json"
-PUB, PRIV, OTHER_PUBLIC = "IronbellyOrg/IronClaude", "IronbellyOrg/secret", "IronbellyOrg/pubother"
+REPO_ROOT = Path(__file__).resolve().parents[2]
+POLICY = REPO_ROOT / ".dev" / "estimation" / "policy.json"
+PUB, PRIV, OTHER_PUBLIC = (
+    "IronbellyOrg/IronClaude",
+    "IronbellyOrg/secret",
+    "IronbellyOrg/pubother",
+)
 
 
 def comment(cid, body="hello"):
-    return {"id": cid, "node_id": f"IC_{cid}", "body": body, "created_at": "2026-01-01T00:00:00Z",
-            "updated_at": "2026-01-01T00:00:00Z"}
+    return {
+        "id": cid,
+        "node_id": f"IC_{cid}",
+        "body": body,
+        "created_at": "2026-01-01T00:00:00Z",
+        "updated_at": "2026-01-01T00:00:00Z",
+    }
 
 
 def make_repo(vis="public"):
     return {
         "vis": vis,
-        "issues": [{"number": 1, "comments": 2}, {"number": 2, "comments": 0},
-                   {"number": 50, "comments": 0, "pull_request": {}}],
-        "comments": {1: [comment(11), comment(12, "<!-- sc:issue:claim -->  \nclaim")], 2: []},
-        "timeline": {1: [
-            {"event": "cross-referenced",
-             "source": {"issue": {"number": 60, "pull_request": {}, "repository": {"full_name": PUB}}}},
-            {"event": "cross-referenced",  # same number in another repository: ignored
-             "source": {"issue": {"number": 64, "pull_request": {}, "repository": {"full_name": "other/repo"}}}},
-            {"event": "cross-referenced",  # an issue, not a pull request: ignored
-             "source": {"issue": {"number": 2, "repository": {"full_name": PUB}}}},
-            {"event": "cross-referenced",  # from a non-public repository: must be redacted in a public timeline
-             "created_at": "c1", "id": 7,
-             "source": {"issue": {"number": 9, "title": "PRIVATE-TITLE", "body": "PRIVATE-BODY", "pull_request": {},
-                                  "repository": {"full_name": PRIV}}}},
-            {"event": "cross-referenced",  # from another public repository: kept
-             "source": {"issue": {"number": 3, "title": "PUBLIC-TITLE", "repository": {"full_name": OTHER_PUBLIC}}}},
-            {"event": "cross-referenced",  # no repository name at all: redacted (cannot be shown to be public)
-             "source": {"issue": {"number": 4, "title": "UNKNOWN-ORIGIN"}}}]},
+        "issues": [
+            {"number": 1, "comments": 2},
+            {"number": 2, "comments": 0},
+            {"number": 50, "comments": 0, "pull_request": {}},
+        ],
+        "comments": {
+            1: [comment(11), comment(12, "<!-- sc:issue:claim -->  \nclaim")],
+            2: [],
+        },
+        "timeline": {
+            1: [
+                {
+                    "event": "cross-referenced",
+                    "source": {
+                        "issue": {
+                            "number": 60,
+                            "pull_request": {},
+                            "repository": {"full_name": PUB},
+                        }
+                    },
+                },
+                {
+                    "event": "cross-referenced",  # same number in another repository: ignored
+                    "source": {
+                        "issue": {
+                            "number": 64,
+                            "pull_request": {},
+                            "repository": {"full_name": "other/repo"},
+                        }
+                    },
+                },
+                {
+                    "event": "cross-referenced",  # an issue, not a pull request: ignored
+                    "source": {
+                        "issue": {"number": 2, "repository": {"full_name": PUB}}
+                    },
+                },
+                {
+                    "event": "cross-referenced",  # from a non-public repository: must be redacted in a public timeline
+                    "created_at": "c1",
+                    "id": 7,
+                    "source": {
+                        "issue": {
+                            "number": 9,
+                            "title": "PRIVATE-TITLE",
+                            "body": "PRIVATE-BODY",
+                            "pull_request": {},
+                            "repository": {"full_name": PRIV},
+                        }
+                    },
+                },
+                {
+                    "event": "cross-referenced",  # from another public repository: kept
+                    "source": {
+                        "issue": {
+                            "number": 3,
+                            "title": "PUBLIC-TITLE",
+                            "repository": {"full_name": OTHER_PUBLIC},
+                        }
+                    },
+                },
+                {
+                    "event": "cross-referenced",  # no repository name at all: redacted (cannot be shown to be public)
+                    "source": {"issue": {"number": 4, "title": "UNKNOWN-ORIGIN"}},
+                },
+            ]
+        },
         "pulls": [
-            {"number": 60, "merged_at": "t", "head": {"ref": "feature/x"}, "body": "no link"},
-            {"number": 61, "merged_at": "t", "head": {"ref": "me/issue-1-thing"}, "body": ""},
-            {"number": 62, "merged_at": "t", "head": {"ref": "other"}, "body": "Closes #1 and fixes #2"},
-            {"number": 63, "merged_at": None, "head": {"ref": "issue-1"}, "body": "Closes #1"},
-            {"number": 64, "merged_at": "t", "head": {"ref": "issue-10"}, "body": "Closes other/repo#1"},
+            {
+                "number": 60,
+                "merged_at": "t",
+                "head": {"ref": "feature/x"},
+                "body": "no link",
+            },
+            {
+                "number": 61,
+                "merged_at": "t",
+                "head": {"ref": "me/issue-1-thing"},
+                "body": "",
+            },
+            {
+                "number": 62,
+                "merged_at": "t",
+                "head": {"ref": "other"},
+                "body": "Closes #1 and fixes #2",
+            },
+            {
+                "number": 63,
+                "merged_at": None,
+                "head": {"ref": "issue-1"},
+                "body": "Closes #1",
+            },
+            {
+                "number": 64,
+                "merged_at": "t",
+                "head": {"ref": "issue-10"},
+                "body": "Closes other/repo#1",
+            },
         ],
-        "pr": {60: {"changed_files": 250, "commits": 1, "number": 60, "user": {"login": "someone"},
-                    "_links": {"x": 1}, "head": {"ref": "feature/x", "repo": {"id": 1}}},
-               61: {"changed_files": 3000, "commits": 2}, 62: {"changed_files": 5, "commits": 1},
-               64: {"changed_files": 1, "commits": 1}},
-        "files": {60: 250, 61: 100, 62: 3, 64: 1},  # PR 62 declares 5 but only 3 paths come back
-        "edits": {"IC_12": [{"createdAt": "a", "editedAt": "b", "deletedAt": None, "diff": "d"}]},
+        "pr": {
+            60: {
+                "changed_files": 250,
+                "commits": 1,
+                "number": 60,
+                "user": {"login": "someone"},
+                "_links": {"x": 1},
+                "head": {"ref": "feature/x", "repo": {"id": 1}},
+            },
+            61: {"changed_files": 3000, "commits": 2},
+            62: {"changed_files": 5, "commits": 1},
+            64: {"changed_files": 1, "commits": 1},
+        },
+        "files": {
+            60: 250,
+            61: 100,
+            62: 3,
+            64: 1,
+        },  # PR 62 declares 5 but only 3 paths come back
+        "edits": {
+            "IC_12": [
+                {"createdAt": "a", "editedAt": "b", "deletedAt": None, "diff": "d"}
+            ]
+        },
     }
 
 
 def page(items, args):
     per = int(next(x[9:] for x in args if x.startswith("per_page=")))
     n = int(next(x[5:] for x in args if x.startswith("page=")))
-    return items[(n - 1) * per: n * per]
+    return items[(n - 1) * per : n * per]
 
 
 def fake_github(world, fail=None):
@@ -68,11 +170,17 @@ def fake_github(world, fail=None):
         gh.add(lambda a: fail in " ".join(a), 1, "HTTP 502")
 
     def meta(a):
-        name = a[2][len("repos/"):]
+        name = a[2][len("repos/") :]
         if "--include" in a:  # rate-limit headers, then the body
-            return f"HTTP/2.0 200 OK\nx-ratelimit-remaining: {world.get('_remaining', 4000)}\n" \
-                   f"x-ratelimit-reset: {world.get('_reset', 1000)}\n\n{{}}"
-        vis = world[name]["vis"] if name in world else {OTHER_PUBLIC: "public"}.get(name, "private")
+            return (
+                f"HTTP/2.0 200 OK\nx-ratelimit-remaining: {world.get('_remaining', 4000)}\n"
+                f"x-ratelimit-reset: {world.get('_reset', 1000)}\n\n{{}}"
+            )
+        vis = (
+            world[name]["vis"]
+            if name in world
+            else {OTHER_PUBLIC: "public"}.get(name, "private")
+        )
         return {"visibility": vis, "archived": False}
 
     def ctx(a):
@@ -97,33 +205,76 @@ def fake_github(world, fail=None):
 
     def pr_detail(a):
         r, rest = ctx(a)
-        return {"title": "T", "body": "B", "user": {"login": "someone"}, **r["pr"][int(rest.split("/")[1])]}
+        return {
+            "title": "T",
+            "body": "B",
+            "user": {"login": "someone"},
+            **r["pr"][int(rest.split("/")[1])],
+        }
 
     def pr_files(a):
         r, rest = ctx(a)
         n = int(rest.split("/")[1])
-        return page([{"filename": f"f{i}.py", "status": "modified", "patch": "@@ -1 +1 @@ SECRET-DIFF",
-                      "blob_url": "https://x/blob", "raw_url": "https://x/raw", "contents_url": "https://x/c"}
-                     for i in range(r["files"][n])], a)
+        return page(
+            [
+                {
+                    "filename": f"f{i}.py",
+                    "status": "modified",
+                    "patch": "@@ -1 +1 @@ SECRET-DIFF",
+                    "blob_url": "https://x/blob",
+                    "raw_url": "https://x/raw",
+                    "contents_url": "https://x/c",
+                }
+                for i in range(r["files"][n])
+            ],
+            a,
+        )
 
     def pr_commits(a):
         r, rest = ctx(a)
         n = int(rest.split("/")[1])
-        return page([{"sha": f"c{i}", "parents": [{"sha": "p", "url": "u"}], "author": {"login": "a"},
-                      "commit": {"message": "SECRET-MESSAGE", "author": {"name": "N", "email": "e@x", "date": "d1"},
-                                 "committer": {"name": "N", "date": "d2"}}}
-                     for i in range(r["pr"][n]["commits"])], a)
+        return page(
+            [
+                {
+                    "sha": f"c{i}",
+                    "parents": [{"sha": "p", "url": "u"}],
+                    "author": {"login": "a"},
+                    "commit": {
+                        "message": "SECRET-MESSAGE",
+                        "author": {"name": "N", "email": "e@x", "date": "d1"},
+                        "committer": {"name": "N", "date": "d2"},
+                    },
+                }
+                for i in range(r["pr"][n]["commits"])
+            ],
+            a,
+        )
 
     def graphql(a):
         q = next(x[6:] for x in a if x.startswith("query="))
         node = re.search(r'node\(id: "([^"]+)"', q).group(1)
-        repo = "{}/{}".format(*re.search(r'owner: "([^"]+)", name: "([^"]+)"', q).groups())
+        repo = "{}/{}".format(
+            *re.search(r'owner: "([^"]+)", name: "([^"]+)"', q).groups()
+        )
         nodes = world[repo]["edits"][node]
-        return {"data": {"repository": {"nameWithOwner": repo}, "node": {"databaseId": 1,
-                "userContentEdits": {"nodes": nodes, "pageInfo": {"hasNextPage": False, "endCursor": None}}}}}
+        return {
+            "data": {
+                "repository": {"nameWithOwner": repo},
+                "node": {
+                    "databaseId": 1,
+                    "userContentEdits": {
+                        "nodes": nodes,
+                        "pageInfo": {"hasNextPage": False, "endCursor": None},
+                    },
+                },
+            }
+        }
 
     def rest(pattern, fn):
-        gh.add(lambda a: bool(re.fullmatch(pattern, a[2] if len(a) > 2 else "")), payload=fn)
+        gh.add(
+            lambda a: bool(re.fullmatch(pattern, a[2] if len(a) > 2 else "")),
+            payload=fn,
+        )
 
     rest(r"repos/[^/]+/[^/]+", meta)
     rest(r"repos/[^/]+/[^/]+/issues", issues)
@@ -143,14 +294,18 @@ def setup(tmp_path, repos):
     shutil.copy(POLICY, root / "policy.json")
     survey = root / "dataset" / "pending" / "survey.json"
     survey.parent.mkdir(parents=True)
-    survey.write_text(json.dumps({"in_scope": [r for r in repos if not r.startswith("_")]}))
+    survey.write_text(
+        json.dumps({"in_scope": [r for r in repos if not r.startswith("_")]})
+    )
     return root
 
 
 def go(world, tmp_path, **kw):
     root = setup(tmp_path, world)
     gh = fake_github(world, kw.pop("fail", None))
-    summary = acquire.run(runner=gh, sleeper=lambda s: None, root=root, bound=kw.pop("bound", 3))
+    summary = acquire.run(
+        runner=gh, sleeper=lambda s: None, root=root, bound=kw.pop("bound", 3)
+    )
     return summary, root, gh
 
 
@@ -174,24 +329,46 @@ def test_pull_request_with_250_files_yields_all_250_paths(tmp_path):
     files = acquire.load_pages(raw(root, PUB), "pull_files", "files-60-")
     assert len(files) == 250
     index = acquire.load_pages(raw(root, PUB), "index")[0]
-    assert index["pull_requests"]["60"] == {"changed_files": 250, "paths_acquired": 250, "files_truncated": False,
-                                            "commits_acquired": 1}
+    assert index["pull_requests"]["60"] == {
+        "changed_files": 250,
+        "paths_acquired": 250,
+        "files_truncated": False,
+        "commits_acquired": 1,
+    }
 
 
 def test_unused_fields_are_not_stored_but_paths_counts_and_commit_times_are(tmp_path):
     _, root, _ = go({PUB: make_repo()}, tmp_path)
     folder = raw(root, PUB)
     files = acquire.load_pages(folder, "pull_files", "files-62-")
-    assert [f["filename"] for f in files] == ["f0.py", "f1.py", "f2.py"] and files[0]["status"] == "modified"
-    assert all(not ({"patch", "blob_url", "raw_url", "contents_url"} & set(f)) for f in files)
+    assert [f["filename"] for f in files] == ["f0.py", "f1.py", "f2.py"] and files[0][
+        "status"
+    ] == "modified"
+    assert all(
+        not ({"patch", "blob_url", "raw_url", "contents_url"} & set(f)) for f in files
+    )
     commit = acquire.load_pages(folder, "pull_commits", "commits-60-")[0]
-    assert commit == {"sha": "c0", "parents": [{"sha": "p"}],
-                      "commit": {"author": {"date": "d1"}, "committer": {"date": "d2"}}}
+    assert commit == {
+        "sha": "c0",
+        "parents": [{"sha": "p"}],
+        "commit": {"author": {"date": "d1"}, "committer": {"date": "d2"}},
+    }
     detail = acquire.load_pages(folder, "pull_detail", "pull-60")[0]
-    assert detail["changed_files"] == 250 and detail["head"] == {"ref": "feature/x"} and "user" not in detail
-    stored = "".join(p.read_text() for kind in ("pull_files", "pull_commits", "pull_detail")
-                     for p in (folder / kind).glob("*.json"))
-    assert "SECRET-DIFF" not in stored and "SECRET-MESSAGE" not in stored and "e@x" not in stored
+    assert (
+        detail["changed_files"] == 250
+        and detail["head"] == {"ref": "feature/x"}
+        and "user" not in detail
+    )
+    stored = "".join(
+        p.read_text()
+        for kind in ("pull_files", "pull_commits", "pull_detail")
+        for p in (folder / kind).glob("*.json")
+    )
+    assert (
+        "SECRET-DIFF" not in stored
+        and "SECRET-MESSAGE" not in stored
+        and "e@x" not in stored
+    )
     reduced = acquire.load_pages(folder, "index")[0]["reduced_fields"]
     assert set(reduced) == {"pulls", "pull_detail", "pull_files", "pull_commits"}
 
@@ -199,8 +376,10 @@ def test_unused_fields_are_not_stored_but_paths_counts_and_commit_times_are(tmp_
 def test_files_truncated_flag_on_cap_and_on_short_path_count(tmp_path):
     summary, root, _ = go({PUB: make_repo()}, tmp_path)
     index = acquire.load_pages(raw(root, PUB), "index")[0]
-    assert index["pull_requests"]["61"]["files_truncated"] is True   # changed_files is 3000
-    assert index["pull_requests"]["62"]["files_truncated"] is True   # 3 of 5 paths
+    assert (
+        index["pull_requests"]["61"]["files_truncated"] is True
+    )  # changed_files is 3000
+    assert index["pull_requests"]["62"]["files_truncated"] is True  # 3 of 5 paths
     assert index["pull_requests"]["62"]["paths_acquired"] == 3
     assert summary["repositories"][0]["items"]["files_truncated"] == 2
 
@@ -208,7 +387,12 @@ def test_files_truncated_flag_on_cap_and_on_short_path_count(tmp_path):
 def test_every_merged_pull_request_is_expanded_not_only_linked_ones(tmp_path):
     summary, root, _ = go({PUB: make_repo()}, tmp_path)
     index = acquire.load_pages(raw(root, PUB), "index")[0]
-    assert sorted(index["pull_requests"], key=int) == ["60", "61", "62", "64"]  # 63 is not merged
+    assert sorted(index["pull_requests"], key=int) == [
+        "60",
+        "61",
+        "62",
+        "64",
+    ]  # 63 is not merged
     for n in (60, 61, 62, 64):
         assert acquire.load_pages(raw(root, PUB), "pull_commits", f"commits-{n}-")
         assert acquire.load_pages(raw(root, PUB), "pull_files", f"files-{n}-")
@@ -222,7 +406,9 @@ def test_summary_counts_files_per_kind_as_stored(tmp_path):
     for kind, count in entry["files"].items():
         on_disk = [p for p in (raw(root, PUB) / kind).glob("*.json")]
         assert count == len(on_disk), kind
-    assert entry["items"]["issues"] == 3 and entry["items"]["closed_issues"] == 2  # issues counts the pull request entry
+    assert (
+        entry["items"]["issues"] == 3 and entry["items"]["closed_issues"] == 2
+    )  # issues counts the pull request entry
 
 
 def test_link_candidates_by_timeline_branch_and_keyword(tmp_path):
@@ -248,7 +434,9 @@ def test_retry_bound_is_read_from_policy_and_enforced(tmp_path):
     (root / "policy.json").write_text(json.dumps(policy))
     gh = fake_github({PUB: make_repo()}, fail="/comments")
     with pytest.raises(acquire.RetriesExhausted):
-        acquire.run(runner=gh, sleeper=lambda s: None, root=root)  # bound comes from the file
+        acquire.run(
+            runner=gh, sleeper=lambda s: None, root=root
+        )  # bound comes from the file
     attempts = [c for c in gh.calls if c[2].endswith("/comments")]
     assert len(attempts) == 2
 
@@ -262,7 +450,10 @@ def test_stored_pages_hash_newline_whitespace_and_size(tmp_path):
         assert data.endswith(b"\n") and not data.endswith(b"\n\n")
         assert all(not line.endswith((b" ", b"\t")) for line in data.split(b"\n"))
         assert len(data) < 1000 * 1024
-        assert p.with_name(p.name + ".sha256").read_text() == hashlib.sha256(data).hexdigest() + "\n"
+        assert (
+            p.with_name(p.name + ".sha256").read_text()
+            == hashlib.sha256(data).hexdigest() + "\n"
+        )
     # the trailing spaces of the claim comment body are inside a JSON string, not at a line end
     assert "claim" in (raw(root, PUB) / "comments" / "comments-1-p001.json").read_text()
 
@@ -270,12 +461,17 @@ def test_stored_pages_hash_newline_whitespace_and_size(tmp_path):
 def test_oversize_page_is_split_and_reassembled(tmp_path, monkeypatch):
     monkeypatch.setattr(acquire, "RAW_LIMIT", 3000)
     world = {PUB: make_repo()}
-    world[PUB]["comments"][1] = [comment(11, "x" * 1800), comment(12, "<!-- sc:issue:claim --> " + "y" * 1800)]
+    world[PUB]["comments"][1] = [
+        comment(11, "x" * 1800),
+        comment(12, "<!-- sc:issue:claim --> " + "y" * 1800),
+    ]
     _, root, _ = go(world, tmp_path)
     parts = sorted((raw(root, PUB) / "comments").glob("comments-1-p001*.json"))
     assert len(parts) >= 2 and all("-s" in p.name for p in parts)
     assert all(len(p.read_bytes()) <= 3000 for p in parts)
-    assert [c["id"] for c in acquire.load_pages(raw(root, PUB), "comments", "comments-1-")] == [11, 12]
+    assert [
+        c["id"] for c in acquire.load_pages(raw(root, PUB), "comments", "comments-1-")
+    ] == [11, 12]
 
 
 def test_single_item_over_the_limit_is_an_error(monkeypatch):
@@ -298,11 +494,20 @@ def test_non_public_repository_goes_local_and_summary_holds_counts_only(tmp_path
     assert raw(root, PRIV, "non_public").exists() and not raw(root, PRIV).exists()
     assert raw(root, PUB).exists()
     text = (root / "dataset" / "pending" / "acquire-summary.json").read_text()
-    assert all(isinstance(v, int) for e in summary["repositories"] for part in ("files", "items") for v in e[part].values())
+    assert all(
+        isinstance(v, int)
+        for e in summary["repositories"]
+        for part in ("files", "items")
+        for v in e[part].values()
+    )
     assert "hello" not in text and "sc:issue:claim" not in text  # no comment text
-    committed_queries = json.loads((root / "dataset" / "pending" / "queries.json").read_text())
+    committed_queries = json.loads(
+        (root / "dataset" / "pending" / "queries.json").read_text()
+    )
     assert list(committed_queries) == [PUB]
-    assert PRIV in json.loads((root / "local" / "pending" / "queries-local.json").read_text())
+    assert PRIV in json.loads(
+        (root / "local" / "pending" / "queries-local.json").read_text()
+    )
 
 
 def test_claim_edit_history_is_stored_for_claim_comments_only(tmp_path):
@@ -314,15 +519,31 @@ def test_claim_edit_history_is_stored_for_claim_comments_only(tmp_path):
 def test_query_text_is_recorded_per_kind(tmp_path):
     _, root, _ = go({PUB: make_repo()}, tmp_path)
     q = json.loads((root / "dataset" / "pending" / "queries.json").read_text())[PUB]
-    assert {"issues", "comments", "pulls", "timeline", "pull_detail", "pull_files", "pull_commits", "claim_edits"} <= set(q)
-    assert "gh api repos/<repo>/issues/<n>/comments --method GET -f per_page=100 -f page=<p>" in q["comments"]
+    assert {
+        "issues",
+        "comments",
+        "pulls",
+        "timeline",
+        "pull_detail",
+        "pull_files",
+        "pull_commits",
+        "claim_edits",
+    } <= set(q)
+    assert (
+        "gh api repos/<repo>/issues/<n>/comments --method GET -f per_page=100 -f page=<p>"
+        in q["comments"]
+    )
     assert 'node(id: "<id>")' in q["claim_edits"][0]
 
 
 def test_no_call_writes_to_github(tmp_path):
     _, _, gh = go({PUB: make_repo()}, tmp_path)
     assert gh.calls
-    assert all(c[0] == "gh" and (c[2] == "graphql" or "GET" in c) for c in gh.calls if c[1] == "api")
+    assert all(
+        c[0] == "gh" and (c[2] == "graphql" or "GET" in c)
+        for c in gh.calls
+        if c[1] == "api"
+    )
 
 
 def test_visibility_router_is_used_for_every_write(tmp_path):
@@ -332,11 +553,19 @@ def test_visibility_router_is_used_for_every_write(tmp_path):
     assert visibility.pending_root("non_public", root).joinpath("raw").exists()
 
 
-def test_public_timeline_redacts_cross_references_from_non_public_repositories(tmp_path):
+def test_public_timeline_redacts_cross_references_from_non_public_repositories(
+    tmp_path,
+):
     world = {PUB: make_repo(), PRIV: make_repo("private")}
     _, root, _ = go(world, tmp_path)
-    committed = "".join(p.read_text() for p in (raw(root, PUB) / "timeline").glob("*.json"))
-    assert "PRIVATE-TITLE" not in committed and "PRIVATE-BODY" not in committed and "UNKNOWN-ORIGIN" not in committed
+    committed = "".join(
+        p.read_text() for p in (raw(root, PUB) / "timeline").glob("*.json")
+    )
+    assert (
+        "PRIVATE-TITLE" not in committed
+        and "PRIVATE-BODY" not in committed
+        and "UNKNOWN-ORIGIN" not in committed
+    )
     assert PRIV not in committed
     assert "PUBLIC-TITLE" in committed  # a public repository's cross reference is kept
     events = acquire.load_pages(raw(root, PUB), "timeline", "timeline-1-")
@@ -345,15 +574,21 @@ def test_public_timeline_redacts_cross_references_from_non_public_repositories(t
     assert len(redacted) == 3
     assert next(e for e in redacted if e["id"] == 7)["created_at"] == "c1"
     # the same events stay whole in the non-public repository's own local copy (it is not committed)
-    local = "".join(p.read_text() for p in (raw(root, PRIV, "non_public") / "timeline").glob("*.json"))
+    local = "".join(
+        p.read_text()
+        for p in (raw(root, PRIV, "non_public") / "timeline").glob("*.json")
+    )
     assert "PRIVATE-TITLE" in local
     assert "PRIVATE-TITLE" not in "".join(
-        p.read_text() for p in (root / "dataset").rglob("*") if p.is_file())
+        p.read_text() for p in (root / "dataset").rglob("*") if p.is_file()
+    )
 
 
 def test_linking_still_uses_same_repository_references_after_redaction(tmp_path):
     _, root, _ = go({PUB: make_repo(), PRIV: make_repo("private")}, tmp_path)
-    assert acquire.load_pages(raw(root, PUB), "index")[0]["candidates"] == {"1": [60, 61, 62]}
+    assert acquire.load_pages(raw(root, PUB), "index")[0]["candidates"] == {
+        "1": [60, 61, 62]
+    }
 
 
 def test_waits_for_the_hourly_reset_when_few_calls_remain(tmp_path, monkeypatch):
@@ -365,7 +600,9 @@ def test_waits_for_the_hourly_reset_when_few_calls_remain(tmp_path, monkeypatch)
     acquire.run(runner=gh, sleeper=waits.append, root=root, bound=3, clock=lambda: 1000)
     assert 505 in waits  # reset 1500 - now 1000, plus 5 seconds
     includes = [c for c in gh.calls if "--include" in c]
-    assert includes and all(c[2] == f"repos/{PUB}" for c in includes)  # the budget check names its repository
+    assert includes and all(
+        c[2] == f"repos/{PUB}" for c in includes
+    )  # the budget check names its repository
 
 
 def test_does_not_wait_when_plenty_remain(tmp_path, monkeypatch):
@@ -373,7 +610,13 @@ def test_does_not_wait_when_plenty_remain(tmp_path, monkeypatch):
     waits = []
     world = {PUB: make_repo(), "_remaining": 4000, "_reset": 1500}
     root = setup(tmp_path, world)
-    acquire.run(runner=fake_github(world), sleeper=waits.append, root=root, bound=3, clock=lambda: 1000)
+    acquire.run(
+        runner=fake_github(world),
+        sleeper=waits.append,
+        root=root,
+        bound=3,
+        clock=lambda: 1000,
+    )
     assert not [w for w in waits if w >= 5]
 
 
@@ -381,8 +624,12 @@ def test_rerun_clears_stale_pages_of_the_repository(tmp_path):
     _, root, _ = go({PUB: make_repo()}, tmp_path)
     stale = raw(root, PUB) / "comments" / "comments-1-p001-s01.json"
     stale.write_text("[]\n")
-    stale.with_name(stale.name + ".sha256").write_text(hashlib.sha256(b"[]\n").hexdigest() + "\n")
+    stale.with_name(stale.name + ".sha256").write_text(
+        hashlib.sha256(b"[]\n").hexdigest() + "\n"
+    )
     world = {PUB: make_repo()}
     acquire.run(runner=fake_github(world), sleeper=lambda s: None, root=root, bound=3)
     assert not stale.exists()
-    assert [c["id"] for c in acquire.load_pages(raw(root, PUB), "comments", "comments-1-")] == [11, 12]
+    assert [
+        c["id"] for c in acquire.load_pages(raw(root, PUB), "comments", "comments-1-")
+    ] == [11, 12]
diff --git a/tests/estimate/test_gh_calls.py b/tests/estimate/test_gh_calls.py
new file mode 100644
index 000000000..2c13f0e7c
--- /dev/null
+++ b/tests/estimate/test_gh_calls.py
@@ -0,0 +1,169 @@
+"""One test over every tool: each gh call is read only, names its repository, and writes nothing.
+
+Every module of the package ``superclaude.cli.estimate`` that runs ``gh`` needs a
+driver below. The driver runs the module through a recorded-response harness whose
+``check_gh_args`` validates the argument list of each call at run time. A new tool
+that calls gh and has no driver fails ``test_every_gh_tool_has_a_driver`` by name.
+An empty scan fails ``test_the_scan_covers_at_least_one_source_file``.
+"""
+
+import re
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.estimate import visibility
+from tests.estimate.conftest import GhHarness, check_gh_args
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+TOOLS = REPO_ROOT / "src" / "superclaude" / "cli" / "estimate"
+SKIP = {"__init__.py", "conftest.py"}
+
+
+def tool_files():
+    return sorted(
+        p
+        for p in TOOLS.glob("*.py")
+        if p.name not in SKIP and not p.name.startswith("test_")
+    )
+
+
+def drive_visibility(_):
+    gh = GhHarness().add(
+        "repos/IronbellyOrg/x", payload={"visibility": "public", "archived": False}
+    )
+    visibility.classify("IronbellyOrg/x", gh)
+    return gh
+
+
+def drive_survey(_):
+    from tests.estimate.test_survey import drive_survey as drive
+
+    return drive()
+
+
+def drive_acquire(_):
+    from tests.estimate.test_acquire import drive_acquire as drive
+
+    return drive()
+
+
+# Later tasks add their module here.
+DRIVERS = {
+    "visibility": drive_visibility,
+    "survey": drive_survey,
+    "acquire": drive_acquire,
+}
+
+
+def uses_gh(path):
+    return bool(re.search(r'"gh"', path.read_text(encoding="utf-8")))
+
+
+GOOD = [
+    ["gh", "repo", "list", "IronbellyOrg", "--limit", "200", "--json", "nameWithOwner"],
+    ["gh", "api", "repos/IronbellyOrg/IronClaude", "--method", "GET"],
+    [
+        "gh",
+        "api",
+        "repos/IronbellyOrg/IronClaude/pulls/1/files",
+        "--method",
+        "GET",
+        "-f",
+        "page=2",
+    ],
+    [
+        "gh",
+        "api",
+        "graphql",
+        "-f",
+        'query=query { repository(owner: "IronbellyOrg", name: "IronClaude") { id } }',
+    ],
+    [
+        "gh",
+        "search",
+        "issues",
+        "sc:issue:claim",
+        "--match",
+        "comments",
+        "--repo",
+        "IronbellyOrg/IronClaude",
+    ],
+    ["gh", "pr", "view", "5", "--repo", "IronbellyOrg/IronClaude", "--json", "files"],
+]
+
+BAD = [
+    ["gh", "issue", "comment", "1", "--repo", "IronbellyOrg/IronClaude", "--body", "x"],
+    ["gh", "issue", "edit", "1", "--repo", "IronbellyOrg/IronClaude"],
+    ["gh", "pr", "create", "--repo", "IronbellyOrg/IronClaude"],
+    ["gh", "pr", "view", "5", "--json", "files"],
+    ["gh", "api", "repos/IronbellyOrg/IronClaude"],
+    ["gh", "api", "repos/IronbellyOrg/IronClaude", "-X", "POST"],
+    [
+        "gh",
+        "api",
+        "repos/IronbellyOrg/IronClaude/issues/1/comments",
+        "--method",
+        "POST",
+    ],
+    ["gh", "api", "repos/SuperClaude-Org/SuperClaude_Framework", "--method", "GET"],
+    ["gh", "api", "graphql", "-f", "query=mutation { addComment { id } }"],
+    ["gh", "api", "graphql", "-f", "query=query { viewer { login } }"],
+    [
+        "gh",
+        "api",
+        "search/issues",
+        "--method",
+        "GET",
+        "-f",
+        "q=claim repo:IronbellyOrg/IronClaude",
+    ],
+    ["gh", "search", "issues", "sc:issue:claim", "--match", "comments"],
+    ["gh", "repo", "list", "SuperClaude-Org"],
+    ["gh", "label", "create", "x"],
+    ["git", "push"],
+]
+
+
+@pytest.mark.parametrize("args", GOOD)
+def test_validator_accepts_read_only_calls(args):
+    check_gh_args(args)
+
+
+@pytest.mark.parametrize("args", BAD)
+def test_validator_rejects_writes_and_unnamed_repositories(args):
+    with pytest.raises(AssertionError):
+        check_gh_args(args)
+
+
+def test_the_scan_covers_at_least_one_source_file():
+    assert tool_files(), f"no source file found to scan under {TOOLS}"
+    assert {"survey", "acquire", "visibility"} <= {p.stem for p in tool_files()}
+
+
+def test_every_gh_tool_has_a_driver():
+    assert tool_files(), f"no source file found to scan under {TOOLS}"
+    missing = [p.stem for p in tool_files() if uses_gh(p) and p.stem not in DRIVERS]
+    assert not missing, (
+        f"tools that call gh without a driver in test_gh_calls.py: {missing}"
+    )
+
+
+def test_no_tool_names_a_write_subcommand_or_a_mutation():
+    assert tool_files(), f"no source file found to scan under {TOOLS}"
+    pattern = re.compile(
+        r'"(issue|pr)"\s*,\s*"(comment|edit|create|close|reopen|merge|review)"|mutation',
+        re.I,
+    )
+    bad = [
+        p.name for p in tool_files() if pattern.search(p.read_text(encoding="utf-8"))
+    ]
+    assert not bad, f"write subcommand or mutation in: {bad}"
+
+
+@pytest.mark.parametrize("name", sorted(DRIVERS))
+def test_every_gh_call_of_each_tool_is_validated_at_run_time(name):
+    # The harness raises AssertionError on the first call that breaks a rule.
+    gh = DRIVERS[name](None)
+    assert gh.calls, f"{name} made no gh call through the harness"
+    assert any(c[0] == "gh" for c in gh.calls)
diff --git a/tests/estimate/test_raw_manifest.py b/tests/estimate/test_raw_manifest.py
new file mode 100644
index 000000000..5d05f08e6
--- /dev/null
+++ b/tests/estimate/test_raw_manifest.py
@@ -0,0 +1,56 @@
+"""The committed manifest of the raw pages, which are kept only on the host that read them.
+
+``dataset/4af79006e845/raw/`` is ignored by git; ``raw-manifest.json`` lists every file
+under it with its size and sha256. Regenerate the manifest with
+``uv run python tests/estimate/test_raw_manifest.py``.
+"""
+
+import hashlib
+import json
+from pathlib import Path
+
+import pytest
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SNAPSHOT = REPO_ROOT / ".dev" / "estimation" / "dataset" / "4af79006e845"
+RAW = SNAPSHOT / "raw"
+MANIFEST = SNAPSHOT / "raw-manifest.json"
+
+
+def build_manifest(raw):
+    """The manifest text of a raw folder: sorted keys, 2-space indent, final newline."""
+    files = [
+        {
+            "path": p.relative_to(raw).as_posix(),
+            "size": p.stat().st_size,
+            "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
+        }
+        for p in raw.rglob("*")
+        if p.is_file()
+    ]
+    files.sort(key=lambda entry: entry["path"])
+    return json.dumps({"files": files}, indent=2, sort_keys=True) + "\n"
+
+
+def test_the_manifest_is_deterministic_and_sorted_by_path():
+    text = MANIFEST.read_text(encoding="utf-8")
+    files = json.loads(text)["files"]
+    assert files, "the manifest lists no file"
+    paths = [entry["path"] for entry in files]
+    assert paths == sorted(paths) and len(set(paths)) == len(paths)
+    assert all(set(entry) == {"path", "size", "sha256"} for entry in files)
+    assert json.dumps(json.loads(text), indent=2, sort_keys=True) + "\n" == text
+
+
+@pytest.mark.skipif(not RAW.is_dir(), reason="the stored raw data is not present")
+def test_the_manifest_lists_exactly_the_raw_files_with_their_sizes_and_hashes():
+    listed = {e["path"]: e for e in json.loads(MANIFEST.read_text("utf-8"))["files"]}
+    present = {e["path"]: e for e in json.loads(build_manifest(RAW))["files"]}
+    assert sorted(set(listed) - set(present)) == [], "listed but not present"
+    assert sorted(set(present) - set(listed)) == [], "present but not listed"
+    assert [p for p in present if listed[p] != present[p]] == [], "size or hash differs"
+    assert MANIFEST.read_text(encoding="utf-8") == build_manifest(RAW)
+
+
+if __name__ == "__main__":
+    MANIFEST.write_text(build_manifest(RAW), encoding="utf-8")
diff --git a/.dev/estimation/tools/test_survey.py b/tests/estimate/test_survey.py
similarity index 61%
rename from .dev/estimation/tools/test_survey.py
rename to tests/estimate/test_survey.py
index 8865e4fcf..e6cc3efa3 100644
--- a/.dev/estimation/tools/test_survey.py
+++ b/tests/estimate/test_survey.py
@@ -5,21 +5,38 @@ from pathlib import Path
 
 import pytest
 
-from tools import survey
-from tools.conftest import GhHarness
+from superclaude.cli.estimate import survey
+from tests.estimate.conftest import GhHarness
 
-POLICY = Path(__file__).resolve().parents[1] / "policy.json"
+REPO_ROOT = Path(__file__).resolve().parents[2]
+POLICY = REPO_ROOT / ".dev" / "estimation" / "policy.json"
 IC = "IronbellyOrg/IronClaude"
 
 
 def make_world(extra=None):
     """A small recorded GitHub: one public repo with claims, one private, one public without claims."""
     world = {
-        IC: {"vis": "public", "claims": [(721, "closed"), (722, "open"), (700, "closed")],
-             "closed": {721: True, 700: False, 5: True}, "typed": {721, 5}, "fields": {721: True, 700: False, 5: True}},
-        "IronbellyOrg/priv": {"vis": "private", "claims": [(9, "closed")], "closed": {9: True},
-                              "typed": {9}, "fields": {9: True}},
-        "IronbellyOrg/empty": {"vis": "public", "claims": [], "closed": {1: False}, "typed": set(), "fields": {}},
+        IC: {
+            "vis": "public",
+            "claims": [(721, "closed"), (722, "open"), (700, "closed")],
+            "closed": {721: True, 700: False, 5: True},
+            "typed": {721, 5},
+            "fields": {721: True, 700: False, 5: True},
+        },
+        "IronbellyOrg/priv": {
+            "vis": "private",
+            "claims": [(9, "closed")],
+            "closed": {9: True},
+            "typed": {9},
+            "fields": {9: True},
+        },
+        "IronbellyOrg/empty": {
+            "vis": "public",
+            "claims": [],
+            "closed": {1: False},
+            "typed": set(),
+            "fields": {},
+        },
     }
     world.update(extra or {})
     return world
@@ -32,7 +49,7 @@ def build_harness(world, fail=(), fields_fail=False):
         return [{"nameWithOwner": r} for r in world]
 
     def repo_meta(args):
-        repo = args[2][len("repos/"):]
+        repo = args[2][len("repos/") :]
         return {"visibility": world[repo]["vis"], "archived": False}
 
     def search(args):
@@ -42,23 +59,52 @@ def build_harness(world, fail=(), fields_fail=False):
 
     def graphql(args):
         q = next(x[6:] for x in args if x.startswith("query="))
-        repo = "{}/{}".format(*re.search(r'owner: "([^"]+)", name: "([^"]+)"', q).groups())
+        repo = "{}/{}".format(
+            *re.search(r'owner: "([^"]+)", name: "([^"]+)"', q).groups()
+        )
         after = re.search(r'after: "(\d+)"', q)
         start = int(after.group(1)) if after else 0
         nums = list(world[repo]["closed"])
-        chunk = nums[start:start + 100]
-        nodes = [{"number": n, "issueType": {"name": "Task"} if n in world[repo]["typed"] else None} for n in chunk]
+        chunk = nums[start : start + 100]
+        nodes = [
+            {
+                "number": n,
+                "issueType": {"name": "Task"} if n in world[repo]["typed"] else None,
+            }
+            for n in chunk
+        ]
         more = start + 100 < len(nums)
-        return {"data": {"repository": {"issues": {"nodes": nodes,
-                "pageInfo": {"hasNextPage": more, "endCursor": str(start + 100)}}}}}
+        return {
+            "data": {
+                "repository": {
+                    "issues": {
+                        "nodes": nodes,
+                        "pageInfo": {
+                            "hasNextPage": more,
+                            "endCursor": str(start + 100),
+                        },
+                    }
+                }
+            }
+        }
 
     def fields(args):
         m = re.match(r"repos/([^/]+/[^/]+)/issues/(\d+)/issue-field-values", args[2])
         repo, n = m.group(1), int(m.group(2))
-        return [{"issue_field_name": "Complexity"}] if world[repo]["fields"].get(n) else [{"issue_field_name": "Priority"}]
+        return (
+            [{"issue_field_name": "Complexity"}]
+            if world[repo]["fields"].get(n)
+            else [{"issue_field_name": "Priority"}]
+        )
 
     for repo in fail:
-        gh.add(lambda a, r=repo: a[1:3] == ["search", "issues"] and a[a.index("--repo") + 1] == r, 1, "HTTP 502")
+        gh.add(
+            lambda a, r=repo: (
+                a[1:3] == ["search", "issues"] and a[a.index("--repo") + 1] == r
+            ),
+            1,
+            "HTTP 502",
+        )
     if fields_fail:
         gh.add("issue-field-values", 1, "HTTP 404")
     gh.add("repo list", payload=repo_list)
@@ -73,16 +119,24 @@ def run_survey(world, tmp_path, **kw):
     root = tmp_path / "estimation"
     root.mkdir(exist_ok=True)
     shutil.copy(POLICY, root / "policy.json")
-    gh = build_harness(world, **{k: v for k, v in kw.items() if k in ("fail", "fields_fail")})
+    gh = build_harness(
+        world, **{k: v for k, v in kw.items() if k in ("fail", "fields_fail")}
+    )
     sleeps = []
-    doc = survey.run(runner=gh, sleeper=sleeps.append, now=lambda: "2026-11-30T12:00:00Z", root=root,
-                     bound=kw.get("bound"))
+    doc = survey.run(
+        runner=gh,
+        sleeper=sleeps.append,
+        now=lambda: "2026-11-30T12:00:00Z",
+        root=root,
+        bound=kw.get("bound"),
+    )
     return doc, root, gh, sleeps
 
 
 def drive_survey():
     """Used by test_gh_calls: run the whole survey through a validating harness and return it."""
     import tempfile
+
     world = make_world()
     gh = build_harness(world)
     with tempfile.TemporaryDirectory() as tmp:
@@ -100,17 +154,29 @@ def test_counts_scope_and_privacy_split(tmp_path):
     doc, root, gh, _ = run_survey(make_world(), tmp_path)
     assert doc["recall_check"] == "found" and doc["complexity_endpoint"] == "VERIFIED"
     assert doc["in_scope"] == [IC, "IronbellyOrg/priv"]
-    assert doc["out_of_scope"] == [{"repository": "IronbellyOrg/empty", "claim_issues": 0}]
+    assert doc["out_of_scope"] == [
+        {"repository": "IronbellyOrg/empty", "claim_issues": 0}
+    ]
     ic = entry(doc, IC)
-    assert (ic["claim_issues"], ic["claim_issues_closed"], ic["closed_issues"], ic["typed_closed_issues"]) == (3, 2, 3, 2)
+    assert (
+        ic["claim_issues"],
+        ic["claim_issues_closed"],
+        ic["closed_issues"],
+        ic["typed_closed_issues"],
+    ) == (3, 2, 3, 2)
     assert ic["complexity_field_filled"] == 2 and ic["cap_reached"] is False
     assert ic["claim_issue_numbers"] == [700, 721]  # closed claimed issues only (N-3)
     priv = entry(doc, "IronbellyOrg/priv")
     assert "claim_issue_numbers" not in priv and priv["claim_issues_closed"] == 1
     committed = (root / "dataset" / "pending" / "survey.json").read_text()
-    assert '"read_time": "2026-11-30T12:00:00Z"' in committed and committed.count("read_time") == 1
+    assert (
+        '"read_time": "2026-11-30T12:00:00Z"' in committed
+        and committed.count("read_time") == 1
+    )
     local = json.loads((root / "local" / "pending" / "survey-local.json").read_text())
-    assert local["repositories"] == [{"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}]
+    assert local["repositories"] == [
+        {"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}
+    ]
     assert local["read_time"] == "2026-11-30T12:00:00Z"
     assert committed.endswith("}\n")
 
@@ -119,8 +185,15 @@ def test_every_repository_is_listed_with_all_fields(tmp_path):
     doc, *_ = run_survey(make_world(), tmp_path)
     assert [e["repository"] for e in doc["repositories"]] == sorted(make_world())
     for e in doc["repositories"]:
-        for key in ("claim_issues", "claim_issues_closed", "closed_issues", "typed_closed_issues",
-                    "complexity_field_filled", "cap_reached", "visibility"):
+        for key in (
+            "claim_issues",
+            "claim_issues_closed",
+            "closed_issues",
+            "typed_closed_issues",
+            "complexity_field_filled",
+            "cap_reached",
+            "visibility",
+        ):
             assert key in e
 
 
@@ -132,8 +205,20 @@ def test_repository_without_claims_is_out_of_scope_with_zero(tmp_path):
 
 
 def test_search_cap_is_flagged(tmp_path):
-    big = [(721, "closed")] + [(n, "closed") for n in range(1, 1500)]  # the CLI returns only the first 1000
-    world = make_world({IC: {"vis": "public", "claims": big, "closed": {1: False}, "typed": set(), "fields": {}}})
+    big = [(721, "closed")] + [
+        (n, "closed") for n in range(1, 1500)
+    ]  # the CLI returns only the first 1000
+    world = make_world(
+        {
+            IC: {
+                "vis": "public",
+                "claims": big,
+                "closed": {1: False},
+                "typed": set(),
+                "fields": {},
+            }
+        }
+    )
     doc, _, gh, sleeps = run_survey(world, tmp_path)
     e = entry(doc, IC)
     assert e["cap_reached"] is True and e["claim_issues"] == 1000
@@ -142,12 +227,20 @@ def test_search_cap_is_flagged(tmp_path):
 
 
 def test_unreadable_repository_is_listed_with_its_error(tmp_path):
-    doc, _, gh, sleeps = run_survey(make_world(), tmp_path, fail=["IronbellyOrg/priv"], bound=3)
+    doc, _, gh, sleeps = run_survey(
+        make_world(), tmp_path, fail=["IronbellyOrg/priv"], bound=3
+    )
     e = entry(doc, "IronbellyOrg/priv")
     assert "HTTP 502" in e["error"] and "claim_issues" not in e
-    assert doc["unreadable"] == [{"repository": "IronbellyOrg/priv", "error": e["error"]}]
+    assert doc["unreadable"] == [
+        {"repository": "IronbellyOrg/priv", "error": e["error"]}
+    ]
     assert "IronbellyOrg/priv" not in doc["in_scope"]
-    attempts = [c for c in gh.calls if c[1:3] == ["search", "issues"] and "IronbellyOrg/priv" in c]
+    attempts = [
+        c
+        for c in gh.calls
+        if c[1:3] == ["search", "issues"] and "IronbellyOrg/priv" in c
+    ]
     assert len(attempts) == 3  # the retry bound
 
 
@@ -174,7 +267,10 @@ def test_recall_check_failure_to_run_is_the_same_named_error(tmp_path):
 
 
 def test_no_in_scope_repository_stops(tmp_path):
-    world = {"IronbellyOrg/empty": make_world()["IronbellyOrg/empty"], IC: make_world()[IC]}
+    world = {
+        "IronbellyOrg/empty": make_world()["IronbellyOrg/empty"],
+        IC: make_world()[IC],
+    }
     gh_world = dict(world)
     # recall passes (IronClaude has 721) but the repository list leaves IronClaude out
     gh = build_harness(gh_world)
diff --git a/.dev/estimation/tools/test_visibility.py b/tests/estimate/test_visibility.py
similarity index 82%
rename from .dev/estimation/tools/test_visibility.py
rename to tests/estimate/test_visibility.py
index d59bafcb0..97f820c84 100644
--- a/.dev/estimation/tools/test_visibility.py
+++ b/tests/estimate/test_visibility.py
@@ -2,7 +2,7 @@ import json
 
 import pytest
 
-from tools import visibility as v
+from superclaude.cli.estimate import visibility as v
 
 
 def runner_for(rc, payload):
@@ -19,7 +19,9 @@ def runner_for(rc, payload):
 def test_public_repo_is_public_and_call_is_read_only():
     run = runner_for(0, {"visibility": "public", "archived": False})
     assert v.classify("IronbellyOrg/IronClaude", run) == v.PUBLIC
-    assert run.calls == [["gh", "api", "repos/IronbellyOrg/IronClaude", "--method", "GET"]]
+    assert run.calls == [
+        ["gh", "api", "repos/IronbellyOrg/IronClaude", "--method", "GET"]
+    ]
 
 
 @pytest.mark.parametrize(
@@ -71,8 +73,12 @@ def test_non_public_record_goes_to_local_pending(tmp_path):
 
 
 def test_non_public_record_to_committed_path_raises(tmp_path):
-    for bad in (tmp_path / "dataset" / "pending" / "a.json", tmp_path / "dataset" / "x" / "a.json",
-                tmp_path / "evidence" / "a.md", tmp_path / "local_not" / "a.json"):
+    for bad in (
+        tmp_path / "dataset" / "pending" / "a.json",
+        tmp_path / "dataset" / "x" / "a.json",
+        tmp_path / "evidence" / "a.md",
+        tmp_path / "local_not" / "a.json",
+    ):
         with pytest.raises(v.RouteError):
             v.write_record(v.NON_PUBLIC, bad, "x", tmp_path)
         assert not bad.exists()
@@ -87,23 +93,40 @@ def test_public_record_outside_pending_raises(tmp_path):
 
 def test_path_traversal_out_of_local_raises(tmp_path):
     with pytest.raises(v.RouteError):
-        v.write_record(v.NON_PUBLIC, tmp_path / "local" / ".." / "dataset" / "pending" / "a", "x", tmp_path)
+        v.write_record(
+            v.NON_PUBLIC,
+            tmp_path / "local" / ".." / "dataset" / "pending" / "a",
+            "x",
+            tmp_path,
+        )
 
 
 def test_per_record_write_under_local_is_allowed_beyond_pending(tmp_path):
     # P-1: Task 11 writes local/evidence/registry-per-claim-local.md
     p = tmp_path / "local" / "evidence" / "registry-per-claim-local.md"
     v.write_record(v.NON_PUBLIC, p, "rows\n", tmp_path)
-    v.write_record(v.PUBLIC, tmp_path / "local" / "evidence" / "x.md", "rows\n", tmp_path)
+    v.write_record(
+        v.PUBLIC, tmp_path / "local" / "evidence" / "x.md", "rows\n", tmp_path
+    )
     assert p.exists()
 
 
 def test_aggregate_counts_only(tmp_path):
-    p = v.write_aggregate_counts("IronbellyOrg/priv", {"claims": 3, "closed": 10}, tmp_path)
-    assert p == tmp_path / "dataset" / "pending" / "aggregate" / "IronbellyOrg__priv.json"
+    p = v.write_aggregate_counts(
+        "IronbellyOrg/priv", {"claims": 3, "closed": 10}, tmp_path
+    )
+    assert (
+        p == tmp_path / "dataset" / "pending" / "aggregate" / "IronbellyOrg__priv.json"
+    )
     assert json.loads(p.read_text())["counts"] == {"claims": 3, "closed": 10}
     assert p.read_text().endswith("}\n")
-    for bad in ({}, {"claims": "3"}, {"claims": 1.5}, {"claims": True}, {"claims": [1]}):
+    for bad in (
+        {},
+        {"claims": "3"},
+        {"claims": 1.5},
+        {"claims": True},
+        {"claims": [1]},
+    ):
         with pytest.raises(v.RouteError):
             v.write_aggregate_counts("IronbellyOrg/priv", bad, tmp_path)
 

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
Not inlined: .dev/estimation/dataset/4af79006e845/raw-manifest.json is a generated file of 5714 entries (read it from the file). The package evidence logs for this task are the files ./artifacts/t1-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (the log t1-ignore.log now ends with an A2 section). The fix after the first review is not a tracked-file change: the empty directory .dev/estimation/shadow was created (git trees cannot hold an empty directory, so the diff and delta diff do not show it); check it on disk with git check-ignore -v.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC4 at=.dev/estimation/.gitignore:2 anchor="`git check-ignore -v` names `.dev/estimation/.gitignore` for `.dev/estimation/local`, `.dev/estimation/shadow`" chk=amiss:y,false:n,harm:n,constraint:n family=ignore-shadow-dir fix=make the path exist as a directory (mkdir .dev/estimation/shadow) so the directory rule matches first=start origin=new: the shadow/ rule matches only a directory and .dev/estimation/shadow does not exist, so the literal check-ignore command returns rc=1.

Saved-probe re-check hit locations (may be empty): 1:local/
2:shadow/
3:dataset/*/raw/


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
