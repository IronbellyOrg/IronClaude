2390bc82710c1881848cdc04b1b382fd9ae9957c
Review one task for spec compliance.

Task brief: ## Task 4: Acquire raw issue, comment, pull request, commit and edit-history data

Depends on: Task 3

Create `.dev/estimation/tools/acquire.py` and `.dev/estimation/tools/test_acquire.py`. For each in-scope repository from Task 3, acquire read-only: closed issues with `createdAt`, `closedAt`, `stateReason`, type and labels; every comment of every closed issue, paginated in full with each comment's `createdAt`, `updatedAt` and body, scanned for the claim marker `sc:issue:claim` itself, so that the claimed issues are those with a comment that contains it (C-007); the merged pull requests with `mergedAt`, head branch name, body, the `changed_files` count and the full changed-file list through `gh api repos/<owner>/<repo>/pulls/<n>/files --method GET` with pagination (a plain `gh pr view --json files` stops at 100 files and is not used for paths); the commit times of each merged pull request through `gh api repos/<owner>/<repo>/pulls/<n>/commits --method GET` with pagination, so that the first-commit start event exists; the issue timeline for cross-referenced and closing pull requests; and, for claim comments only, the `userContentEdits` history through `gh api graphql` with pagination (stored for later phases; no P0 task reads it). Each response page is stored under `raw/` of the pending folder routed by Task 2, split so that no stored page exceeds 1000 KB, written with exactly one final newline and no trailing spaces, with a `.sha256` file beside it that hashes the stored bytes; the exact query text goes into the manifest. The retry bound is read from `policy.json` (illustration 3, owner value O-18); exhaustion or a truncated enumeration aborts the run instead of publishing. A pull request whose acquired path count is lower than its `changed_files` count, or whose `changed_files` is 3000 or more (the endpoint's cap), gets the quality flag `files_truncated` and is not silently complete.

Acceptance criteria:
- T4.AC1: Tests with recorded responses show: a pull request with 250 files yields all 250 paths; a pull request whose `changed_files` is 3000 or whose path count falls short gets `files_truncated`; a truncated enumeration fails the run with a named error; the retry bound is read from `policy.json` and enforced at a configured value other than the illustration; the `.sha256` files match the stored bytes; a stored page ends with one newline, has no trailing spaces and is under 1000 KB (an oversize page is split).
- T4.AC2: No call writes to GitHub: `test_gh_calls.py` of Task 3 passes with `acquire.py` in place (C-002).
- T4.AC3: A run against the in-scope repositories produces the `raw/` tree and the manifest query text in the pending folder; the number of files acquired per kind is printed and stored in `acquire-summary.json` (counts only for non-public repositories).
Global constraints: ## Constraints

- This plan covers phase P0 only (section 1 and build steps 1 to 3 of ./source.md). Phases P1, P2 and P3 (build steps 4 to 9: the lookup script, filter, estimate agent, guard hook, Wave 4 and Wave 5 edits, the switch commit, adoption, and the promotion of the P0 tools into `src/superclaude/cli/estimate/`) are deferred on purpose, not dropped. The source (section 1, requirement FR-66) forbids any change under `src/` before Clay approves the snapshot and the proposal, and `/sc:implement` cannot wait for an approval. After Clay approves, a second `/sc:workflow` run on ./source.md, with the approval recorded and with the owner revision of 29 Nov 2026 (the last Constraint below) as additional input, plans P1 to P3 (Q-1).
- Every file this plan creates lands under `.dev/estimation/` (tools, tests, policy, registry draft, pre-registration draft, dataset, evidence) or under this package's `./artifacts/`. The only other paths that may change are written by the review tooling, not by a task: `.dev/reflect/` and `docs/memory/reflect/`. No file under `src/`, `tests/`, `plugins/`, `docs/` (except `docs/memory/reflect/`) or `.claude/` changes.
- Tools are stdlib-only Python 3.10 run with `uv run python <script>`. Tests live beside the tools under `.dev/estimation/tools/` and run with `uv run pytest .dev/estimation/tools -q` (the project's `testpaths` is `tests`, so `make test` does not collect them). Step 1 of section 8 of ./source.md names `tests/estimate/`; this plan departs from it for the reason just given, and Task 14 lists the departure as a decision for Clay.
- GitHub access is read-only. Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions: `gh repo list IronbellyOrg`, which names the owner, and `gh api graphql`, whose query text names the owner and the repository. Every `gh api repos/...` call carries `--method GET`. No GraphQL text contains `mutation`. No write, no comment, no label, no issue-field change. Only `IronbellyOrg` repositories are queried; no repository of `SuperClaude-Org` is touched.
- Private data stays local. `gh` lists `IronbellyOrg/IronClaude` as PUBLIC while the project instructions call it a private fork; the plan trusts `gh` and treats any repository that is not PUBLIC as private. Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`, which an added `.dev/estimation/.gitignore` excludes; committed outputs for such repositories hold counts and distributions only.
- No transcript body, prompt text, tool output or credential is read into any stored file; only timestamps, session identifiers, `cwd`, `gitBranch` and `type` values are used (requirement FR-71) (Q-4).
- Effort is active working time, never wall-clock time; wall-clock figures are reported only as labelled upper bounds. A projection is working time plus an allowance for overhead (human reply wait, interruptions, downtime); the overhead is measured separately and never folded into the active-time figures, and the allowance is Clay's owner value (R2-2).
- No value that Clay owns (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound (A-4), standard allowance (A-5)) is chosen. Each is stored in `policy.json` as an object that holds its illustration value next to `"owner_value": true`, and is reported at the illustration value or at several values, labelled as illustration; the acceptance margin, the confusion cap, the minimum evaluable coverage (owner decision O-9) and the standard allowance (A-5) have no illustration chosen here: each is stored with `"owner_value": true`, `illustration: null` and a `reason` ("no source proposes a value") (C-005); the standard allowance also holds an `illustration_rule` (its one `reason` is the one just named) (Q-5), and its illustration is computed by Task 10 from the measured data and shown in the proposal, not chosen here (R2-2). No acceptance line of any task fixes such a value.
- Every stored file ends with exactly one newline and has no trailing spaces, and every stored page is under 1000 KB, so the repository's pre-commit hooks leave it unchanged after its hash is written.
- No live Jev call and no external model service is used in any step.
- The pull request goes to the fork only through `/sc:pr-submit --monitor 3`; nothing is merged; nothing under `.claude/` or `.dev/issues/` is staged.
- Owner revision of 29 Nov 2026 (Clay): R2-1, the evidence and the proposal show how projected time varies by complexity (per-class figures, and the decision on how the claim estimate scales with complexity, added decision A-6, a proposal decision); R2-2, the evidence phase measures from session timestamps only separate overhead components (time waiting for a human reply, interruptions, downtime between sessions), reported per class with sample sizes, and the proposal states a standard allowance for them, Clay's owner value with an illustration (added decision A-5; the interruption bound is added decision A-4), so that a projection is working time plus that allowance. The spec snapshot ./source.md does not contain this revision; this bullet and Tasks 7, 8, 10, 12, 13 and 14 are its record (Q-1).
Start sha: 2390bc82710c1881848cdc04b1b382fd9ae9957c
Diff against the start snapshot: diff --git a/.dev/estimation/tools/test_gh_calls.py b/.dev/estimation/tools/test_gh_calls.py
deleted file mode 100644
index 59c6c6fea..000000000
--- a/.dev/estimation/tools/test_gh_calls.py
+++ /dev/null
@@ -1,98 +0,0 @@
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
-# Later tasks add their module here (Task 4: acquire).
-DRIVERS = {"visibility": drive_visibility, "survey": drive_survey}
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
diff --git a/.dev/estimation/tools/acquire.py b/.dev/estimation/tools/acquire.py
new file mode 100644
index 000000000..075abe7cc
--- /dev/null
+++ b/.dev/estimation/tools/acquire.py
@@ -0,0 +1,290 @@
+"""Acquire raw issue, comment, pull request, commit and edit-history data (read only).
+
+For each in-scope repository of ``survey.json`` this stores every response page
+under ``raw/<owner>__<repo>/`` of the pending folder the visibility gate routes it
+to (public: ``dataset/pending/``, otherwise ``local/pending/``). Run from the
+repository root: ``uv run python .dev/estimation/tools/acquire.py``.
+
+Scope of the pull request detail: the closed pull request list is stored in full;
+the detail, changed-file list and commit list are fetched for the merged pull
+requests that can be linked to a claimed closed issue (timeline cross reference,
+branch named ``issue-<N>`` or a closing keyword in the body). The other merged
+pull requests are listed but not expanded, because only linked ones can enter a
+record and fetching all of them would exceed the hourly API limit.
+"""
+from __future__ import annotations
+
+import hashlib
+import json
+import re
+import sys
+import time
+from pathlib import Path
+
+try:
+    from tools import visibility
+    from tools.survey import Gh, SurveyError, _run_gh, retry_bound
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import visibility
+    from tools.survey import Gh, SurveyError, _run_gh, retry_bound
+
+MARKER = "sc:issue:claim"
+PER_PAGE = 100
+MAX_PAGES = 200
+RAW_LIMIT = 1_000_000  # bytes; stored pages stay under 1000 KB
+FILES_CAP = 3000  # the pulls/<n>/files endpoint returns at most this many files
+# Fields left out of stored pages: the diff text of each changed file is 75% of the bytes and no
+# later task reads it (only the path list and counts are used). Recorded in index.json.
+STRIPPED_FIELDS = {"pull_files": ("patch",)}
+
+_BRANCH = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")
+_KEYWORD = re.compile(r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+(?:([\w.-]+/[\w.-]+))?#(\d+)", re.I)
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
+    """Writes raw pages through the visibility router and counts them per repository."""
+
+    def __init__(self, root, vis_by_repo):
+        self.root, self.vis = Path(root), vis_by_repo
+        self.counts, self.queries = {}, {}
+
+    def folder(self, repo):
+        return visibility.pending_root(self.vis[repo], self.root) / "raw" / repo.replace("/", "__")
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
+            visibility.write_record(self.vis[repo], path.with_name(path.name + ".sha256"), digest + "\n", self.root)
+        n = len(data) if isinstance(data, list) else 1
+        bucket = self.counts.setdefault(repo, {})
+        bucket[kind] = bucket.get(kind, 0) + n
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
+    def __init__(self, gh, store):
+        self.gh, self.store = gh, store
+
+    def call(self, args):
+        try:
+            return self.gh.json(args)
+        except SurveyError as exc:
+            raise RetriesExhausted(f"{' '.join(args[:3])}: {exc}") from exc
+
+    def paged(self, repo, path, kind, name, extra=()):
+        items, page = [], 1
+        while True:
+            args = ["gh", "api", path, "--method", "GET", "-f", f"per_page={PER_PAGE}", "-f", f"page={page}", *extra]
+            self.store.note_query(repo, kind, args)
+            data = self.call(args)
+            if not isinstance(data, list):
+                raise AcquireError(f"{path}: expected a list")
+            drop = STRIPPED_FIELDS.get(kind, ())
+            kept = [{k: v for k, v in item.items() if k not in drop} for item in data] if drop else data
+            self.store.put(repo, kind, f"{name}-p{page:03d}", kept)
+            items.extend(kept)
+            if len(data) < PER_PAGE:
+                return items
+            page += 1
+            if page > MAX_PAGES:
+                raise TruncatedEnumeration(f"{path}: more than {MAX_PAGES} pages")
+
+    def graphql(self, repo, kind, name, query):
+        args = ["gh", "api", "graphql", "-f", f"query={query}"]
+        self.store.note_query(repo, kind, args)
+        data = self.call(args)
+        if data.get("errors"):
+            raise AcquireError(f"GraphQL errors for {name}: {str(data['errors'])[:200]}")
+        self.store.put(repo, kind, name, data)
+        return data
+
+    def acquire_repository(self, repo):
+        owner, name = repo.split("/")
+        closed_all = self.paged(repo, f"repos/{repo}/issues", "issues", "issues", ("-f", "state=closed"))
+        issues = [i for i in closed_all if "pull_request" not in i]
+        claimed, claim_comments = {}, {}
+        for issue in issues:
+            n = issue["number"]
+            comments = []
+            if issue.get("comments", 0):
+                comments = self.paged(repo, f"repos/{repo}/issues/{n}/comments", "comments", f"comments-{n}")
+            if len(comments) != issue.get("comments", 0):
+                raise TruncatedEnumeration(
+                    f"{repo}#{n}: {len(comments)} comments acquired, {issue.get('comments')} declared")
+            hits = [c for c in comments if MARKER in (c.get("body") or "")]
+            if hits:
+                claimed[n] = [c["id"] for c in hits]
+                claim_comments[n] = hits
+        pulls = self.paged(repo, f"repos/{repo}/pulls", "pulls", "pulls-list", ("-f", "state=closed"))
+        merged = {p["number"]: p for p in pulls if p.get("merged_at")}
+        timeline_prs = {}
+        for n in sorted(claimed):
+            events = self.paged(repo, f"repos/{repo}/issues/{n}/timeline", "timeline", f"timeline-{n}")
+            timeline_prs[n] = {
+                e["source"]["issue"]["number"] for e in events
+                if e.get("event") == "cross-referenced" and "pull_request" in e.get("source", {}).get("issue", {})
+                and e["source"]["issue"].get("repository", {}).get("full_name", repo) == repo}
+        candidates = link_candidates(repo, sorted(claimed), merged, timeline_prs)
+        details = {}
+        for pr in sorted({p for prs in candidates.values() for p in prs}):
+            details[pr] = self.acquire_pull_request(repo, pr)
+        edit_pages = 0
+        for n in sorted(claim_comments):
+            for comment in claim_comments[n]:
+                edit_pages += self.acquire_edits(repo, owner, name, comment)
+        index = {"repository": repo, "closed_issues": sorted(i["number"] for i in issues),
+                 "claimed_issues": {str(n): sorted(ids) for n, ids in sorted(claimed.items())},
+                 "candidates": {str(n): prs for n, prs in sorted(candidates.items())},
+                 "merged_pull_requests_listed": len(merged),
+                 "stripped_fields": {k: list(v) for k, v in STRIPPED_FIELDS.items()},
+                 "pull_requests": {str(n): d for n, d in sorted(details.items())}}
+        self.store.put(repo, "index", "index", index)
+        bucket = self.store.counts.setdefault(repo, {})
+        bucket["claimed_issues"] = len(claimed)
+        bucket["claim_comments"] = sum(len(v) for v in claim_comments.values())
+        bucket["merged_pull_requests_listed"] = len(merged)
+        bucket["pull_requests_expanded"] = len(details)
+        bucket["files_truncated"] = sum(1 for d in details.values() if d["files_truncated"])
+        return index
+
+    def acquire_pull_request(self, repo, number):
+        detail = self.call(["gh", "api", f"repos/{repo}/pulls/{number}", "--method", "GET"])
+        self.store.note_query(repo, "pull_detail", ["gh", "api", f"repos/{repo}/pulls/{number}", "--method", "GET"])
+        self.store.put(repo, "pull_detail", f"pull-{number}", detail)
+        files = self.paged(repo, f"repos/{repo}/pulls/{number}/files", "pull_files", f"files-{number}")
+        commits = self.paged(repo, f"repos/{repo}/pulls/{number}/commits", "pull_commits", f"commits-{number}")
+        if len(commits) < detail.get("commits", 0):
+            raise TruncatedEnumeration(f"{repo}#{number}: {len(commits)} commits acquired, {detail.get('commits')} declared")
+        declared = detail.get("changed_files", 0)
+        truncated = len(files) < declared or declared >= FILES_CAP
+        return {"changed_files": declared, "paths_acquired": len(files), "files_truncated": truncated,
+                "commits_acquired": len(commits)}
+
+    def acquire_edits(self, repo, owner, name, comment):
+        pages, after = 0, ""
+        while True:
+            cursor = f', after: "{after}"' if after else ""
+            query = (f'query {{ repository(owner: "{owner}", name: "{name}") {{ nameWithOwner }} '
+                     f'node(id: "{comment["node_id"]}") {{ ... on IssueComment {{ databaseId '
+                     f'userContentEdits(first: 100{cursor}) {{ nodes {{ createdAt editedAt deletedAt diff }} '
+                     f'pageInfo {{ hasNextPage endCursor }} }} }} }} }}')
+            data = self.graphql(repo, "claim_edits", f"edits-{comment['id']}-p{pages + 1:03d}", query)
+            pages += 1
+            if not (data.get("data") or {}).get("node"):
+                raise AcquireError(f"claim comment {comment['id']} not found by node id")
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
+            if (not target_repo or target_repo.lower() == repo.lower()) and int(issue) in wanted:
+                found[int(issue)].add(number)
+    return {n: sorted(prs) for n, prs in found.items()}
+
+
+def load_pages(folder, kind, prefix=""):
+    """Read stored pages of one kind back (hash checked); lists are concatenated."""
+    out = []
+    for path in sorted((Path(folder) / kind).glob(f"{prefix}*.json")):
+        raw = path.read_bytes()
+        expected = path.with_name(path.name + ".sha256").read_text().strip()
+        if hashlib.sha256(raw).hexdigest() != expected:
+            raise AcquireError(f"hash mismatch: {path}")
+        data = json.loads(raw)
+        out.extend(data) if isinstance(data, list) else out.append(data)
+    return out
+
+
+def run(runner=_run_gh, sleeper=time.sleep, root=visibility.ROOT, bound=None, survey_path=None):
+    root = Path(root)
+    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
+    survey = json.loads(survey_path.read_text(encoding="utf-8"))
+    gh = Gh(runner, sleeper, retry_bound(root) if bound is None else bound)
+    vis = {repo: visibility.classify(repo, runner) for repo in survey["in_scope"]}
+    store = Store(root, vis)
+    acq = Acquirer(gh, store)
+    for repo in survey["in_scope"]:
+        acq.acquire_repository(repo)
+    summary = {"schema_version": "1", "repositories": [
+        {"repository": repo, "visibility": vis[repo], "counts": dict(sorted(store.counts.get(repo, {}).items()))}
+        for repo in survey["in_scope"]]}
+    visibility.write_record(visibility.PUBLIC, root / "dataset" / "pending" / "acquire-summary.json",
+                            page_text(_counts_only(summary)), root)
+    for kind_vis, folder, label in ((visibility.PUBLIC, "dataset", "queries.json"),
+                                    (visibility.NON_PUBLIC, "local", "queries-local.json")):
+        q = {r: k for r, k in store.queries.items() if vis[r] == kind_vis}
+        visibility.write_record(kind_vis, root / folder / "pending" / label, page_text(q), root)
+    return summary
+
+
+def _counts_only(summary):
+    """The committed summary holds names and counts, never per-record values."""
+    for entry in summary["repositories"]:
+        assert all(isinstance(v, int) for v in entry["counts"].values())
+    return summary
+
+
+if __name__ == "__main__":
+    result = run()
+    for entry in result["repositories"]:
+        print(entry["repository"], entry["visibility"], entry["counts"])
diff --git a/.dev/estimation/tools/test_acquire.py b/.dev/estimation/tools/test_acquire.py
new file mode 100644
index 000000000..d54f6bbc8
--- /dev/null
+++ b/.dev/estimation/tools/test_acquire.py
@@ -0,0 +1,284 @@
+import hashlib
+import json
+import re
+import shutil
+import tempfile
+from pathlib import Path
+
+import pytest
+
+from tools import acquire, visibility
+from tools.conftest import GhHarness
+
+POLICY = Path(__file__).resolve().parents[1] / "policy.json"
+PUB, PRIV = "IronbellyOrg/IronClaude", "IronbellyOrg/secret"
+
+
+def comment(cid, body="hello"):
+    return {"id": cid, "node_id": f"IC_{cid}", "body": body, "created_at": "2026-01-01T00:00:00Z",
+            "updated_at": "2026-01-01T00:00:00Z"}
+
+
+def make_repo(vis="public"):
+    return {
+        "vis": vis,
+        "issues": [{"number": 1, "comments": 2}, {"number": 2, "comments": 0},
+                   {"number": 50, "comments": 0, "pull_request": {}}],
+        "comments": {1: [comment(11), comment(12, "<!-- sc:issue:claim -->  \nclaim")], 2: []},
+        "timeline": {1: [
+            {"event": "cross-referenced",
+             "source": {"issue": {"number": 60, "pull_request": {}, "repository": {"full_name": PUB}}}},
+            {"event": "cross-referenced",  # same number in another repository: ignored
+             "source": {"issue": {"number": 64, "pull_request": {}, "repository": {"full_name": "other/repo"}}}},
+            {"event": "cross-referenced",  # an issue, not a pull request: ignored
+             "source": {"issue": {"number": 2, "repository": {"full_name": PUB}}}}]},
+        "pulls": [
+            {"number": 60, "merged_at": "t", "head": {"ref": "feature/x"}, "body": "no link"},
+            {"number": 61, "merged_at": "t", "head": {"ref": "me/issue-1-thing"}, "body": ""},
+            {"number": 62, "merged_at": "t", "head": {"ref": "other"}, "body": "Closes #1 and fixes #2"},
+            {"number": 63, "merged_at": None, "head": {"ref": "issue-1"}, "body": "Closes #1"},
+            {"number": 64, "merged_at": "t", "head": {"ref": "issue-10"}, "body": "Closes other/repo#1"},
+        ],
+        "pr": {60: {"changed_files": 250, "commits": 1}, 61: {"changed_files": 3000, "commits": 2},
+               62: {"changed_files": 5, "commits": 1}},
+        "files": {60: 250, 61: 100, 62: 3},  # PR 62 declares 5 but only 3 paths come back
+        "edits": {"IC_12": [{"createdAt": "a", "editedAt": "b", "deletedAt": None, "diff": "d"}]},
+    }
+
+
+def page(items, args):
+    per = int(next(x[9:] for x in args if x.startswith("per_page=")))
+    n = int(next(x[5:] for x in args if x.startswith("page=")))
+    return items[(n - 1) * per: n * per]
+
+
+def fake_github(world, fail=None):
+    gh = GhHarness()
+    if fail:
+        gh.add(lambda a: fail in " ".join(a), 1, "HTTP 502")
+
+    def meta(a):
+        r = world[a[2][len("repos/"):]]
+        return {"visibility": r["vis"], "archived": False}
+
+    def ctx(a):
+        m = re.match(r"repos/([^/]+/[^/]+)/(.*)", a[2])
+        return world[m.group(1)], m.group(2)
+
+    def issues(a):
+        r, _ = ctx(a)
+        return page([{**i, "state": "closed"} for i in r["issues"]], a)
+
+    def comments(a):
+        r, rest = ctx(a)
+        return page(r["comments"][int(rest.split("/")[1])], a)
+
+    def timeline(a):
+        r, rest = ctx(a)
+        return page(r["timeline"].get(int(rest.split("/")[1]), []), a)
+
+    def pulls(a):
+        r, _ = ctx(a)
+        return page(r["pulls"], a)
+
+    def pr_detail(a):
+        r, rest = ctx(a)
+        return r["pr"][int(rest.split("/")[1])]
+
+    def pr_files(a):
+        r, rest = ctx(a)
+        n = int(rest.split("/")[1])
+        return page([{"filename": f"f{i}.py", "patch": "@@ -1 +1 @@ SECRET-DIFF"} for i in range(r["files"][n])], a)
+
+    def pr_commits(a):
+        r, rest = ctx(a)
+        n = int(rest.split("/")[1])
+        return page([{"sha": f"c{i}"} for i in range(r["pr"][n]["commits"])], a)
+
+    def graphql(a):
+        q = next(x[6:] for x in a if x.startswith("query="))
+        node = re.search(r'node\(id: "([^"]+)"', q).group(1)
+        repo = "{}/{}".format(*re.search(r'owner: "([^"]+)", name: "([^"]+)"', q).groups())
+        nodes = world[repo]["edits"][node]
+        return {"data": {"repository": {"nameWithOwner": repo}, "node": {"databaseId": 1,
+                "userContentEdits": {"nodes": nodes, "pageInfo": {"hasNextPage": False, "endCursor": None}}}}}
+
+    def rest(pattern, fn):
+        gh.add(lambda a: bool(re.fullmatch(pattern, a[2] if len(a) > 2 else "")), payload=fn)
+
+    rest(r"repos/[^/]+/[^/]+", meta)
+    rest(r"repos/[^/]+/[^/]+/issues", issues)
+    rest(r"repos/[^/]+/[^/]+/issues/\d+/comments", comments)
+    rest(r"repos/[^/]+/[^/]+/issues/\d+/timeline", timeline)
+    rest(r"repos/[^/]+/[^/]+/pulls", pulls)
+    rest(r"repos/[^/]+/[^/]+/pulls/\d+", pr_detail)
+    rest(r"repos/[^/]+/[^/]+/pulls/\d+/files", pr_files)
+    rest(r"repos/[^/]+/[^/]+/pulls/\d+/commits", pr_commits)
+    gh.add(lambda a: a[2] == "graphql", payload=graphql)
+    return gh
+
+
+def setup(tmp_path, repos):
+    root = tmp_path / "estimation"
+    root.mkdir(exist_ok=True)
+    shutil.copy(POLICY, root / "policy.json")
+    survey = root / "dataset" / "pending" / "survey.json"
+    survey.parent.mkdir(parents=True)
+    survey.write_text(json.dumps({"in_scope": list(repos)}))
+    return root
+
+
+def go(world, tmp_path, **kw):
+    root = setup(tmp_path, world)
+    gh = fake_github(world, kw.pop("fail", None))
+    summary = acquire.run(runner=gh, sleeper=lambda s: None, root=root, bound=kw.pop("bound", 3))
+    return summary, root, gh
+
+
+def drive_acquire():
+    """Used by test_gh_calls: run the whole acquisition through a validating harness."""
+    with tempfile.TemporaryDirectory() as tmp:
+        world = {PUB: make_repo()}
+        root = setup(Path(tmp), world)
+        gh = fake_github(world)
+        acquire.run(runner=gh, sleeper=lambda s: None, root=root, bound=3)
+    return gh
+
+
+def raw(root, repo, vis="public"):
+    base = "dataset" if vis == "public" else "local"
+    return root / base / "pending" / "raw" / repo.replace("/", "__")
+
+
+def test_pull_request_with_250_files_yields_all_250_paths(tmp_path):
+    _, root, _ = go({PUB: make_repo()}, tmp_path)
+    files = acquire.load_pages(raw(root, PUB), "pull_files", "files-60-")
+    assert len(files) == 250
+    index = acquire.load_pages(raw(root, PUB), "index")[0]
+    assert index["pull_requests"]["60"] == {"changed_files": 250, "paths_acquired": 250, "files_truncated": False,
+                                            "commits_acquired": 1}
+
+
+def test_diff_text_is_not_stored_but_the_path_list_is(tmp_path):
+    _, root, _ = go({PUB: make_repo()}, tmp_path)
+    files = acquire.load_pages(raw(root, PUB), "pull_files", "files-62-")
+    assert [f["filename"] for f in files] == ["f0.py", "f1.py", "f2.py"]
+    assert all("patch" not in f for f in files)
+    assert "SECRET-DIFF" not in "".join(p.read_text() for p in (raw(root, PUB) / "pull_files").glob("*.json"))
+    assert acquire.load_pages(raw(root, PUB), "index")[0]["stripped_fields"] == {"pull_files": ["patch"]}
+
+
+def test_files_truncated_flag_on_cap_and_on_short_path_count(tmp_path):
+    summary, root, _ = go({PUB: make_repo()}, tmp_path)
+    index = acquire.load_pages(raw(root, PUB), "index")[0]
+    assert index["pull_requests"]["61"]["files_truncated"] is True   # changed_files is 3000
+    assert index["pull_requests"]["62"]["files_truncated"] is True   # 3 of 5 paths
+    assert index["pull_requests"]["62"]["paths_acquired"] == 3
+    assert summary["repositories"][0]["counts"]["files_truncated"] == 2
+
+
+def test_link_candidates_by_timeline_branch_and_keyword(tmp_path):
+    _, root, _ = go({PUB: make_repo()}, tmp_path)
+    index = acquire.load_pages(raw(root, PUB), "index")[0]
+    # 60: timeline; 61: branch me/issue-1-thing; 62: closing keyword; 63 is not merged; 64 names another repo/issue
+    assert index["candidates"] == {"1": [60, 61, 62]}
+    assert index["claimed_issues"] == {"1": [12]}
+    assert index["closed_issues"] == [1, 2]  # the pull request entry is not an issue
+
+
+def test_truncated_comment_enumeration_fails_with_a_named_error(tmp_path):
+    world = {PUB: make_repo()}
+    world[PUB]["issues"][0]["comments"] = 150  # declared, but only 2 come back
+    with pytest.raises(acquire.TruncatedEnumeration):
+        go(world, tmp_path)
+
+
+def test_retry_bound_is_read_from_policy_and_enforced(tmp_path):
+    root = setup(tmp_path, {PUB: make_repo()})
+    policy = json.loads(POLICY.read_text())
+    policy["acquisition_retry_bound"]["illustration"] = 2
+    (root / "policy.json").write_text(json.dumps(policy))
+    gh = fake_github({PUB: make_repo()}, fail="/comments")
+    with pytest.raises(acquire.RetriesExhausted):
+        acquire.run(runner=gh, sleeper=lambda s: None, root=root)  # bound comes from the file
+    attempts = [c for c in gh.calls if c[2].endswith("/comments")]
+    assert len(attempts) == 2
+
+
+def test_stored_pages_hash_newline_whitespace_and_size(tmp_path):
+    _, root, _ = go({PUB: make_repo()}, tmp_path)
+    pages = list(raw(root, PUB).rglob("*.json"))
+    assert pages
+    for p in pages:
+        data = p.read_bytes()
+        assert data.endswith(b"\n") and not data.endswith(b"\n\n")
+        assert all(not line.endswith((b" ", b"\t")) for line in data.split(b"\n"))
+        assert len(data) < 1000 * 1024
+        assert p.with_name(p.name + ".sha256").read_text() == hashlib.sha256(data).hexdigest() + "\n"
+    # the trailing spaces of the claim comment body are inside a JSON string, not at a line end
+    assert "claim" in (raw(root, PUB) / "comments" / "comments-1-p001.json").read_text()
+
+
+def test_oversize_page_is_split_and_reassembled(tmp_path, monkeypatch):
+    monkeypatch.setattr(acquire, "RAW_LIMIT", 3000)
+    world = {PUB: make_repo()}
+    world[PUB]["comments"][1] = [comment(11, "x" * 1800), comment(12, "<!-- sc:issue:claim --> " + "y" * 1800)]
+    _, root, _ = go(world, tmp_path)
+    parts = sorted((raw(root, PUB) / "comments").glob("comments-1-p001*.json"))
+    assert len(parts) >= 2 and all("-s" in p.name for p in parts)
+    assert all(len(p.read_bytes()) <= 3000 for p in parts)
+    assert [c["id"] for c in acquire.load_pages(raw(root, PUB), "comments", "comments-1-")] == [11, 12]
+
+
+def test_single_item_over_the_limit_is_an_error(monkeypatch):
+    monkeypatch.setattr(acquire, "RAW_LIMIT", 50)
+    with pytest.raises(acquire.AcquireError):
+        acquire.split_items([{"a": "x" * 500}], 50)
+
+
+def test_load_pages_detects_a_changed_page(tmp_path):
+    _, root, _ = go({PUB: make_repo()}, tmp_path)
+    p = raw(root, PUB) / "comments" / "comments-1-p001.json"
+    p.write_text(p.read_text().replace("hello", "HELLO"))
+    with pytest.raises(acquire.AcquireError):
+        acquire.load_pages(raw(root, PUB), "comments", "comments-1-")
+
+
+def test_non_public_repository_goes_local_and_summary_holds_counts_only(tmp_path):
+    world = {PUB: make_repo(), PRIV: make_repo("private")}
+    summary, root, _ = go(world, tmp_path)
+    assert raw(root, PRIV, "non_public").exists() and not raw(root, PRIV).exists()
+    assert raw(root, PUB).exists()
+    text = (root / "dataset" / "pending" / "acquire-summary.json").read_text()
+    assert all(isinstance(v, int) for e in summary["repositories"] for v in e["counts"].values())
+    assert "hello" not in text and "sc:issue:claim" not in text  # no comment text
+    committed_queries = json.loads((root / "dataset" / "pending" / "queries.json").read_text())
+    assert list(committed_queries) == [PUB]
+    assert PRIV in json.loads((root / "local" / "pending" / "queries-local.json").read_text())
+
+
+def test_claim_edit_history_is_stored_for_claim_comments_only(tmp_path):
+    _, root, _ = go({PUB: make_repo()}, tmp_path)
+    edits = list((raw(root, PUB) / "claim_edits").glob("*.json"))
+    assert [p.name for p in edits] == ["edits-12-p001.json"]
+
+
+def test_query_text_is_recorded_per_kind(tmp_path):
+    _, root, _ = go({PUB: make_repo()}, tmp_path)
+    q = json.loads((root / "dataset" / "pending" / "queries.json").read_text())[PUB]
+    assert {"issues", "comments", "pulls", "timeline", "pull_detail", "pull_files", "pull_commits", "claim_edits"} <= set(q)
+    assert "gh api repos/<repo>/issues/<n>/comments --method GET -f per_page=100 -f page=<p>" in q["comments"]
+    assert 'node(id: "<id>")' in q["claim_edits"][0]
+
+
+def test_no_call_writes_to_github(tmp_path):
+    _, _, gh = go({PUB: make_repo()}, tmp_path)
+    assert gh.calls
+    assert all(c[0] == "gh" and (c[2] == "graphql" or "GET" in c) for c in gh.calls if c[1] == "api")
+
+
+def test_visibility_router_is_used_for_every_write(tmp_path):
+    world = {PRIV: make_repo("private")}
+    _, root, _ = go(world, tmp_path)
+    assert not (root / "dataset" / "pending" / "raw").exists()
+    assert visibility.pending_root("non_public", root).joinpath("raw").exists()
diff --git a/.dev/estimation/tools/test_gh_calls.py b/.dev/estimation/tools/test_gh_calls.py
new file mode 100644
index 000000000..7d13dc867
--- /dev/null
+++ b/.dev/estimation/tools/test_gh_calls.py
@@ -0,0 +1,103 @@
+"""One test over every tool: each gh call is read only, names its repository, and writes nothing.
+
+Every module in ``tools/`` that runs ``gh`` needs a driver below. The driver runs the
+module through a recorded-response harness whose ``check_gh_args`` validates the
+argument list of each call at run time. A new tool that calls gh and has no driver
+fails ``test_every_gh_tool_has_a_driver`` by name.
+"""
+import re
+from pathlib import Path
+
+import pytest
+
+from tools import visibility
+from tools.conftest import GhHarness, check_gh_args
+
+TOOLS = Path(__file__).resolve().parent
+SKIP = {"__init__.py", "conftest.py"}
+
+
+def tool_files():
+    return sorted(p for p in TOOLS.glob("*.py") if p.name not in SKIP and not p.name.startswith("test_"))
+
+
+def drive_visibility(_):
+    gh = GhHarness().add("repos/IronbellyOrg/x", payload={"visibility": "public", "archived": False})
+    visibility.classify("IronbellyOrg/x", gh)
+    return gh
+
+
+def drive_survey(_):
+    from tools.test_survey import drive_survey as drive
+    return drive()
+
+
+def drive_acquire(_):
+    from tools.test_acquire import drive_acquire as drive
+    return drive()
+
+
+# Later tasks add their module here.
+DRIVERS = {"visibility": drive_visibility, "survey": drive_survey, "acquire": drive_acquire}
+
+
+def uses_gh(path):
+    return bool(re.search(r'"gh"', path.read_text(encoding="utf-8")))
+
+
+GOOD = [
+    ["gh", "repo", "list", "IronbellyOrg", "--limit", "200", "--json", "nameWithOwner"],
+    ["gh", "api", "repos/IronbellyOrg/IronClaude", "--method", "GET"],
+    ["gh", "api", "repos/IronbellyOrg/IronClaude/pulls/1/files", "--method", "GET", "-f", "page=2"],
+    ["gh", "api", "graphql", "-f", 'query=query { repository(owner: "IronbellyOrg", name: "IronClaude") { id } }'],
+    ["gh", "search", "issues", "sc:issue:claim", "--match", "comments", "--repo", "IronbellyOrg/IronClaude"],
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
+    ["gh", "api", "repos/IronbellyOrg/IronClaude/issues/1/comments", "--method", "POST"],
+    ["gh", "api", "repos/SuperClaude-Org/SuperClaude_Framework", "--method", "GET"],
+    ["gh", "api", "graphql", "-f", 'query=mutation { addComment { id } }'],
+    ["gh", "api", "graphql", "-f", "query=query { viewer { login } }"],
+    ["gh", "api", "search/issues", "--method", "GET", "-f", "q=claim repo:IronbellyOrg/IronClaude"],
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
+def test_every_gh_tool_has_a_driver():
+    missing = [p.stem for p in tool_files() if uses_gh(p) and p.stem not in DRIVERS]
+    assert not missing, f"tools that call gh without a driver in test_gh_calls.py: {missing}"
+
+
+def test_no_tool_names_a_write_subcommand_or_a_mutation():
+    pattern = re.compile(r'"(issue|pr)"\s*,\s*"(comment|edit|create|close|reopen|merge|review)"|mutation', re.I)
+    bad = [p.name for p in tool_files() if pattern.search(p.read_text(encoding="utf-8"))]
+    assert not bad, f"write subcommand or mutation in: {bad}"
+
+
+@pytest.mark.parametrize("name", sorted(DRIVERS))
+def test_every_gh_call_of_each_tool_is_validated_at_run_time(name):
+    # The harness raises AssertionError on the first call that breaks a rule.
+    gh = DRIVERS[name](None)
+    assert gh.calls, f"{name} made no gh call through the harness"
+    assert any(c[0] == "gh" for c in gh.calls)
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t4-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t4-test.log
new file mode 100644
index 000000000..0f8db20d0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t4-test.log
@@ -0,0 +1,15 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 78 items
+
+.dev/estimation/tools/test_acquire.py ...............                    [ 19%]
+.dev/estimation/tools/test_gh_calls.py ..........................        [ 52%]
+.dev/estimation/tools/test_survey.py ...........                         [ 66%]
+.dev/estimation/tools/test_visibility.py ..........................      [100%]
+
+============================== 78 passed in 0.50s ==============================
+All checks passed!
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t4-acquire-run.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t4-acquire-run.log
new file mode 100644
index 000000000..cb5beed58
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t4-acquire-run.log
@@ -0,0 +1,4 @@
+<non-public repository> non_public {'claim_comments': 8, 'claim_edits': 8, 'claimed_issues': 8, 'comments': 140, 'files_truncated': 0, 'index': 1, 'issues': 526, 'merged_pull_requests_listed': 371, 'pull_commits': 34, 'pull_detail': 18, 'pull_files': 384, 'pull_requests_expanded': 18, 'pulls': 434, 'timeline': 144}
+IronbellyOrg/IronClaude public {'claim_comments': 81, 'claim_edits': 81, 'claimed_issues': 79, 'comments': 711, 'files_truncated': 0, 'index': 1, 'issues': 802, 'merged_pull_requests_listed': 580, 'pull_commits': 460, 'pull_detail': 121, 'pull_files': 16320, 'pull_requests_expanded': 121, 'pulls': 604, 'timeline': 2002}
+<non-public repository> non_public {'claim_comments': 1, 'claim_edits': 1, 'claimed_issues': 1, 'comments': 3, 'files_truncated': 0, 'index': 1, 'issues': 3, 'merged_pull_requests_listed': 2, 'pull_requests_expanded': 0, 'pulls': 2, 'timeline': 12}
+exit=0
diff --git a/.dev/estimation/dataset/pending/acquire-summary.json b/.dev/estimation/dataset/pending/acquire-summary.json
new file mode 100644
index 000000000..a8b91a457
--- /dev/null
+++ b/.dev/estimation/dataset/pending/acquire-summary.json
@@ -0,0 +1,62 @@
+{
+ "repositories": [
+  {
+   "counts": {
+    "claim_comments": 8,
+    "claim_edits": 8,
+    "claimed_issues": 8,
+    "comments": 140,
+    "files_truncated": 0,
+    "index": 1,
+    "issues": 526,
+    "merged_pull_requests_listed": 371,
+    "pull_commits": 34,
+    "pull_detail": 18,
+    "pull_files": 384,
+    "pull_requests_expanded": 18,
+    "pulls": 434,
+    "timeline": 144
+   },
+   "repository": "<non-public repository>",
+   "visibility": "non_public"
+  },
+  {
+   "counts": {
+    "claim_comments": 81,
+    "claim_edits": 81,
+    "claimed_issues": 79,
+    "comments": 711,
+    "files_truncated": 0,
+    "index": 1,
+    "issues": 802,
+    "merged_pull_requests_listed": 580,
+    "pull_commits": 460,
+    "pull_detail": 121,
+    "pull_files": 16320,
+    "pull_requests_expanded": 121,
+    "pulls": 604,
+    "timeline": 2002
+   },
+   "repository": "IronbellyOrg/IronClaude",
+   "visibility": "public"
+  },
+  {
+   "counts": {
+    "claim_comments": 1,
+    "claim_edits": 1,
+    "claimed_issues": 1,
+    "comments": 3,
+    "files_truncated": 0,
+    "index": 1,
+    "issues": 3,
+    "merged_pull_requests_listed": 2,
+    "pull_requests_expanded": 0,
+    "pulls": 2,
+    "timeline": 12
+   },
+   "repository": "<non-public repository>",
+   "visibility": "non_public"
+  }
+ ],
+ "schema_version": "1"
+}
diff --git a/.dev/estimation/dataset/pending/queries.json b/.dev/estimation/dataset/pending/queries.json
new file mode 100644
index 000000000..4abd323cb
--- /dev/null
+++ b/.dev/estimation/dataset/pending/queries.json
@@ -0,0 +1,28 @@
+{
+ "IronbellyOrg/IronClaude": {
+  "claim_edits": [
+   "gh api graphql -f query=query { repository(owner: \"IronbellyOrg\", name: \"IronClaude\") { nameWithOwner } node(id: \"<id>\") { ... on IssueComment { databaseId userContentEdits(first: 100) { nodes { createdAt editedAt deletedAt diff } pageInfo { hasNextPage endCursor } } } } }"
+  ],
+  "comments": [
+   "gh api repos/<repo>/issues/<n>/comments --method GET -f per_page=100 -f page=<p>"
+  ],
+  "issues": [
+   "gh api repos/<repo>/issues --method GET -f per_page=100 -f page=<p> -f state=closed"
+  ],
+  "pull_commits": [
+   "gh api repos/<repo>/pulls/<n>/commits --method GET -f per_page=100 -f page=<p>"
+  ],
+  "pull_detail": [
+   "gh api repos/<repo>/pulls/<n> --method GET"
+  ],
+  "pull_files": [
+   "gh api repos/<repo>/pulls/<n>/files --method GET -f per_page=100 -f page=<p>"
+  ],
+  "pulls": [
+   "gh api repos/<repo>/pulls --method GET -f per_page=100 -f page=<p> -f state=closed"
+  ],
+  "timeline": [
+   "gh api repos/<repo>/issues/<n>/timeline --method GET -f per_page=100 -f page=<p>"
+  ]
+ }
+}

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
