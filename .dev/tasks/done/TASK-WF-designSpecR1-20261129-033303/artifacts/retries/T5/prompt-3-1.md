3431429f07be6e6c91eeb3971ca1dfa8471b555b
Review one task for spec compliance.

Task brief: ## Task 5: Build dataset records with start candidates, end and link channels

Depends on: Task 4

Create `.dev/estimation/tools/records.py` and `.dev/estimation/tools/test_records.py`. From the raw data it builds one record per closed issue in the field order of section 3.1 of ./source.md: schema version, record key, repository, number, URL, completion reason, issue type, the create-time Complexity field and the claim-time complexity, the claim-time effort estimate parsed from the claim comment's `Effort estimate` and `Complexity` lines with its source (and the summary file under `.dev/issues/<N>/issue-summary.md` of this checkout when it exists, as a cross-check only), claim comment `createdAt` and `updatedAt`, the claimant kind, the provisional start event with `start_kind` (claim comment or first commit of a linked pull request; Task 8 resolves the final start once transcript intervals exist), the merged pull requests with their link channel and changed paths, `closed_at`, the end event with `end_kind`, `elapsed_hours` from the provisional start, `subsystems` (null here; Task 11 fills it), quality flags and sources with content hashes. Rules: the earliest listed event is the start and the list order only names the event on a tie; a start before the claim comment carries the flag `pre-claim`; a claim comment whose `updatedAt` differs from `createdAt` is flagged; an issue with no linked merged pull request goes to the close-only population; an ambiguous link gives a null authoritative end; a record whose claim estimate exceeds its claim-to-close wall clock is flagged `estimate-exceeds-wallclock`; records that break the single-agent, pre-claim or re-claim assumptions are flagged, not dropped. Every exclusion and rejection gets exactly one reason from the policy list and a line in `rejects.jsonl` with its locator. A population guard fails the run with a named error when included plus excluded records are zero, or when, for any in-scope repository, a number of the list `claim_issue_numbers` is not among the claimed issues acquired by Task 4 (compared per repository by issue number; the list is read from `survey.json` for a public repository and from `survey-local.json` for a non-public one, both in the input folder of the build, which is `pending/` (dataset side) and `local/pending/` (local side) for the first build and `<dataset or local>/<first snapshot identifier>/` for the Task 11 rebuild, and a missing list of an in-scope repository stops the run with a named error) (N-2) (M-2); an acquired claimed issue that is not in the list is reported, not an error (C-007, N-3).

Acceptance criteria:
- T5.AC1: Tests cover: earliest-event start and tie naming; the `pre-claim`, `start=first-commit` and `updatedAt` flags; the three link channels; a close-only issue; an ambiguous link; the wall-clock flag; a claim comment with no parseable hours (rejected with a reason, never silently dropped); the population guard on an empty population, on a listed number that is not among the acquired claimed issues (fails) even when another claimed issue was acquired that is not listed, and on an acquired issue missing from the list (reported, no error) (C-007, N-3), on a non-public repository whose list is read from `survey-local.json`, and on a missing list (named error) (N-2).
- T5.AC2: Included plus excluded records equal the number of closed issues in the in-scope repositories for the run, and the test asserts the sum.
- T5.AC3: The schema test fails on a missing field, an unknown `schema_version` or a duplicate record key.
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
Start sha: 3431429f07be6e6c91eeb3971ca1dfa8471b555b
Diff against the start snapshot: diff --git a/.dev/estimation/tools/acquire.py b/.dev/estimation/tools/acquire.py
deleted file mode 100644
index 4bdc6e47a..000000000
--- a/.dev/estimation/tools/acquire.py
+++ /dev/null
@@ -1,390 +0,0 @@
-"""Acquire raw issue, comment, pull request, commit and edit-history data (read only).
-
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
-"""
-from __future__ import annotations
-
-import hashlib
-import json
-import re
-import shutil
-import sys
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
-    """Read stored pages of one kind back (hash checked); lists are concatenated."""
-    out = []
-    for path in sorted((Path(folder) / kind).glob(f"{prefix}*.json")):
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
-
-if __name__ == "__main__":
-    result = run()
-    for entry in result["repositories"]:
-        print(entry["repository"], entry["visibility"], "files per kind:", entry["files"], "items:", entry["items"])
diff --git a/.dev/estimation/tools/records.py b/.dev/estimation/tools/records.py
new file mode 100644
index 000000000..7713d1708
--- /dev/null
+++ b/.dev/estimation/tools/records.py
@@ -0,0 +1,358 @@
+"""Build one dataset record per closed issue from the raw pages stored by acquire.py.
+
+``build(...)`` returns the included records, one ledger entry for every issue that is
+excluded or rejected (exactly one reason from policy.json each), and a report. It reads
+only stored pages (hash checked) and, as a cross-check, the claim summary files of this
+checkout. It writes nothing; build_dataset.py (Task 6) serialises the result.
+
+Link channels of a merged pull request to a closed issue (recomputed from the raw pages):
+
+- ``closing_keyword``: the pull request body says close/fix/resolve plus ``#<issue>``.
+- ``branch``: the head branch name holds ``issue-<issue>``.
+- ``closing_reference``: the pull request is a timeline cross reference of the issue and was
+  merged within 60 seconds before the issue was closed (GitHub closes an issue at the merge
+  of a pull request that carries a closing reference). UNVERIFIED: GitHub's own link record
+  is not in the REST timeline, so this is an inference from the two times.
+"""
+from __future__ import annotations
+
+import hashlib
+import json
+import re
+import sys
+from datetime import datetime
+from decimal import Decimal
+from pathlib import Path
+
+try:
+    from tools import acquire
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import acquire
+
+SCHEMA_VERSION = "1"
+FIELDS = (
+    "schema_version", "record_key", "repo", "issue_number", "issue_url", "completion_reason", "issue_type",
+    "create_time_complexity", "claim_complexity", "claim_estimate_hours", "claim_estimate_source",
+    "claim_created_at", "claim_updated_at", "claimant_kind", "start_at", "start_kind", "merged_prs",
+    "closed_at", "end_at", "end_kind", "elapsed_hours", "active_hours_by_threshold", "active_coverage",
+    "event_span_hours", "human_wait_hours_by_threshold", "interruption_hours_by_threshold",
+    "downtime_hours_by_threshold", "other_idle_hours_by_threshold", "subsystems", "quality_flags", "sources",
+)
+START_ORDER = ("claim_comment", "first_commit_of_linked_pull_request", "first_attributed_transcript_event",
+               "watcher_and_worker_events_where_a_source_exists")
+CLOSING_REFERENCE_WINDOW_SECONDS = 60
+CREATE_FIELD_WINDOW_SECONDS = 60  # issue field events name no field; gaps at creation seen in the data: 1 to 12 s
+
+_EFFORT = re.compile(r"^\s*[-*]\s*\*\*Effort estimate:\*\*\s*(.+?)\s*$", re.M | re.I)
+_COMPLEXITY = re.compile(r"^\s*[-*]\s*\*\*Complexity:\*\*\s*([A-Za-z-]+)", re.M | re.I)
+_HOURS = re.compile(r"(\d+(?:\.\d+)?)(?:\s*(?:-|to)\s*(\d+(?:\.\d+)?))?\s*hours?\b", re.I)
+_SUMMARY_EFFORT = re.compile(r"Effort estimate:\**\s*(\d+(?:\.\d+)?)\s*hours?", re.I)
+_BRANCH = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")
+_KEYWORD = re.compile(r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+(?:([\w.-]+/[\w.-]+))?#(\d+)", re.I)
+
+
+class RecordsError(Exception):
+    """Base class of named record-building stops."""
+
+
+class PopulationGuardError(RecordsError):
+    """The population cannot be accounted for; no dataset is produced."""
+
+
+class SchemaError(RecordsError):
+    """A record does not match the schema."""
+
+
+def ts(text):
+    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ")
+
+
+def hours_between(a, b):
+    return (Decimal((ts(b) - ts(a)).total_seconds()) / Decimal(3600)).quantize(Decimal("0.000001"))
+
+
+def parse_claim(body):
+    """Return (complexity word or None, hours Decimal or None, range (lo, hi) or None, hours text or None)."""
+    complexity = None
+    m = _COMPLEXITY.search(body)
+    if m:
+        complexity = m.group(1).lower()
+    e = _EFFORT.search(body)
+    if not e:
+        return complexity, None, None, None
+    h = _HOURS.search(e.group(1))
+    if not h:
+        return complexity, None, None, e.group(1)
+    if h.group(2):
+        return complexity, None, (Decimal(h.group(1)), Decimal(h.group(2))), e.group(1)
+    return complexity, Decimal(h.group(1)), None, e.group(1)
+
+
+def link_channels(number, repo, pr, issue_closed_at, timeline_prs):
+    """Channels by which merged pull request ``pr`` links to issue ``number`` (sorted names)."""
+    found = set()
+    for target, issue in _KEYWORD.findall(pr.get("body") or ""):
+        if int(issue) == number and (not target or target.lower() == repo.lower()):
+            found.add("closing_keyword")
+    m = _BRANCH.search((pr.get("head") or {}).get("ref") or "")
+    if m and int(m.group(1)) == number:
+        found.add("branch")
+    if pr["number"] in timeline_prs and issue_closed_at and pr.get("merged_at"):
+        gap = (ts(issue_closed_at) - ts(pr["merged_at"])).total_seconds()
+        if 0 <= gap <= CLOSING_REFERENCE_WINDOW_SECONDS:
+            found.add("closing_reference")
+    return sorted(found)
+
+
+def page_hashes(folder, kind, prefix):
+    """(relative locator, sha256) of each stored page of one kind whose name starts with ``prefix``."""
+    out = []
+    pattern = prefix if prefix.endswith(".json") else f"{prefix}*.json"  # a prefix ending in .json is one exact page
+    for p in sorted((Path(folder) / kind).glob(pattern)):
+        out.append((f"{kind}/{p.name}", p.with_name(p.name + ".sha256").read_text().strip()))
+    return out
+
+
+def reject(entry_list, repo, number, kind, reason, detail, locator, policy):
+    allowed = policy["rejection_reasons" if kind == "rejected" else "exclusion_reasons"]
+    if reason not in allowed:
+        raise RecordsError(f"reason not in policy.json: {reason}")
+    entry_list.append({"record_key": f"{repo}#{number}".lower(), "kind": kind, "reason": reason,
+                       "detail": detail, "locator": locator})
+
+
+def check_survey_list(repo, survey_numbers, claimed):
+    """Population guard against the survey list; returns the acquired claimed issues the list lacks."""
+    if survey_numbers is None:
+        raise PopulationGuardError(f"{repo}: the survey list of claimed issues is missing")
+    missing = sorted(set(survey_numbers) - set(claimed))
+    if missing:
+        raise PopulationGuardError(f"{repo}: listed claimed issues not acquired: {missing}")
+    return sorted(set(claimed) - set(survey_numbers))
+
+
+def read_survey_numbers(repo, repo_visibility, public_survey, local_survey):
+    """The survey's list of closed claimed issues of ``repo``.
+
+    A public repository's list is in survey.json, a non-public one's in survey-local.json (both in the
+    input folder of the build). A missing file or list stops the run with a named error.
+    """
+    if repo_visibility == "public":
+        path, rows = Path(public_survey), "repositories"
+    else:
+        path, rows = Path(local_survey), "repositories"
+    if not path.is_file():
+        raise PopulationGuardError(f"{repo}: survey file missing: {path}")
+    for row in json.loads(path.read_text(encoding="utf-8")).get(rows, []):
+        if row.get("repository") == repo and row.get("claim_issue_numbers") is not None:
+            return list(row["claim_issue_numbers"])
+    raise PopulationGuardError(f"{repo}: no claimed-issue list in {path.name}")
+
+
+def build(repo, folder, survey_numbers, policy, summary_dir=None):
+    """Build records for one repository from its raw folder (the ``raw/<owner>__<repo>`` directory)."""
+    folder = Path(folder)
+    index = acquire.load_pages(folder, "index")[0]
+    closed_numbers = index["closed_issues"]
+    claimed_ids = {int(k): v for k, v in index["claimed_issues"].items()}
+    unlisted = check_survey_list(repo, survey_numbers, claimed_ids)
+    issues = {i["number"]: i for i in acquire.load_pages(folder, "issues") if "pull_request" not in i}
+    merged = {p["number"]: p for p in acquire.load_pages(folder, "pulls") if p.get("merged_at")}
+    records, ledger = [], []
+    for number in closed_numbers:
+        issue = issues[number]
+        locator = f"issues/issues-p*.json#{number}"
+        reason = issue.get("state_reason")
+        if reason in ("not_planned", "duplicate"):
+            reject(ledger, repo, number, "excluded", reason.replace("_", "-"), f"state_reason {reason}", locator, policy)
+            continue
+        if number not in claimed_ids:
+            reject(ledger, repo, number, "excluded", "no-claim-comment", "no comment holds the claim marker",
+                   locator, policy)
+            continue
+        rec = build_record(repo, folder, issue, claimed_ids[number], merged, index, policy, summary_dir, ledger)
+        if rec is not None:
+            records.append(rec)
+    if not records and not ledger:
+        raise PopulationGuardError(f"{repo}: no included and no excluded records")
+    if len(records) + len(ledger) != len(closed_numbers):
+        raise PopulationGuardError(
+            f"{repo}: included {len(records)} + excluded {len(ledger)} != closed issues {len(closed_numbers)}")
+    keys = [r["record_key"] for r in records]
+    if len(keys) != len(set(keys)):
+        raise SchemaError("duplicate record key")
+    report = {"repository": repo, "closed_issues": len(closed_numbers), "included": len(records),
+              "excluded": len(ledger), "claimed_acquired_not_listed": unlisted}
+    return {"records": records, "ledger": ledger, "report": report}
+
+
+def build_record(repo, folder, issue, claim_ids, merged, index, policy, summary_dir, ledger):
+    number = issue["number"]
+    comments = acquire.load_pages(folder, "comments", f"comments-{number}-")
+    claims = sorted((c for c in comments if c["id"] in claim_ids), key=lambda c: (c["created_at"], c["id"]))
+    first = claims[0]
+    complexity, hours, rng, hours_text = parse_claim(first.get("body") or "")
+    flags = []
+    key = f"{repo}#{number}".lower()
+    comment_locator = f"comments/comments-{number}-p*.json#{first['id']}"
+    if hours is None and rng is None:
+        reject(ledger, repo, number, "rejected", "claim-estimate-unparseable",
+               f"no hours in the Effort estimate line: {hours_text!r}", comment_locator, policy)
+        return None
+    if rng is not None:
+        flags.append("estimate-range")
+    if len(claims) > 1:
+        flags.append("re-claim")
+    if first["updated_at"] != first["created_at"]:
+        flags.append("claim-comment-edited")
+    if issue["closed_at"] < issue["created_at"]:
+        reject(ledger, repo, number, "rejected", "impossible-event-order", "closed before created", comment_locator, policy)
+        return None
+    timeline = acquire.load_pages(folder, "timeline", f"timeline-{number}-")
+    timeline_prs = {e["source"]["issue"]["number"] for e in timeline
+                    if e.get("event") == "cross-referenced" and "pull_request" in (e.get("source") or {}).get("issue", {})}
+    assignees = {(e.get("assignee") or {}).get("login") for e in timeline if e.get("event") == "assigned"}
+    if len(assignees - {None}) > 1:
+        flags.append("multiple-assignees")
+    linked = {}
+    for n, pr in merged.items():
+        channels = link_channels(number, repo, pr, issue["closed_at"], timeline_prs)
+        if channels:
+            linked[n] = channels
+    known = set(index["closed_issues"])
+    shared = [n for n in linked if (_other_issue_numbers(merged[n], repo) & known) - {number}]
+    prs, first_commits, sources = [], [], []
+    for n in sorted(linked):
+        detail = acquire.load_pages(folder, "pull_detail", f"pull-{n}.json")[0]
+        files = acquire.load_pages(folder, "pull_files", f"files-{n}-")
+        commits = acquire.load_pages(folder, "pull_commits", f"commits-{n}-")
+        flag = index["pull_requests"][str(n)]["files_truncated"]
+        if flag and "files_truncated" not in flags:
+            flags.append("files_truncated")
+        dates = [c["commit"]["author"]["date"] for c in commits if (c.get("commit") or {}).get("author", {}).get("date")]
+        if dates:
+            first_commits.append(min(dates))
+        prs.append({"number": n, "url": detail.get("html_url"), "merged_at": merged[n]["merged_at"],
+                    "link_channel": linked[n], "changed_paths": sorted(f["filename"] for f in files)})
+        for kind, prefix in (("pull_detail", f"pull-{n}.json"), ("pull_files", f"files-{n}-"), ("pull_commits", f"commits-{n}-")):
+            sources += [{"kind": kind, "locator": loc, "content_hash": h} for loc, h in page_hashes(folder, kind, prefix)]
+    sources.insert(0, {"kind": "claim_comment", "locator": comment_locator,
+                       "content_hash": page_hashes(folder, "comments", f"comments-{number}-")[0][1]})
+    sources.insert(0, {"kind": "issue", "locator": f"issues/issues-p*.json#{number}",
+                       "content_hash": hashlib.sha256(json.dumps(issue, sort_keys=True).encode()).hexdigest()})
+    events = {"claim_comment": first["created_at"]}
+    if first_commits:
+        events["first_commit_of_linked_pull_request"] = min(first_commits)
+    start_kind = min(events, key=lambda k: (events[k], START_ORDER.index(k)))
+    start_at = events[start_kind]
+    if start_at < first["created_at"]:
+        flags.append("pre-claim")
+    if start_kind == "first_commit_of_linked_pull_request":
+        flags.append("start=first-commit")
+    if not prs:
+        flags.append("close-only")
+        end_at, end_kind = issue["closed_at"], "close"
+    elif shared:
+        flags.append("ambiguous-link")
+        end_at, end_kind = None, "ambiguous-link"
+    else:
+        end_at, end_kind = max(p["merged_at"] for p in prs), "last-linked-pr-merge"
+    if end_at is not None and end_at < start_at:
+        reject(ledger, repo, number, "rejected", "negative-duration",
+               f"end {end_at} is before start {start_at}", comment_locator, policy)
+        return None
+    if hours is not None and hours > hours_between(first["created_at"], issue["closed_at"]):
+        flags.append("estimate-exceeds-wallclock")
+    field_complexity, field_flag = create_time_complexity(issue, timeline)
+    if field_flag:
+        flags.append(field_flag)
+    summary = cross_check_summary(summary_dir, number, hours)
+    if summary:
+        sources.append(summary["source"])
+        if summary["differs"]:
+            flags.append("summary-differs")
+    source_text = f"claim-comment:{first['id']}" if rng is None else \
+        f"claim-comment:{first['id']} range {rng[0]}-{rng[1]} hours"
+    rec = {
+        "schema_version": SCHEMA_VERSION, "record_key": key, "repo": repo, "issue_number": number,
+        "issue_url": issue.get("html_url"), "completion_reason": issue.get("state_reason") or "unspecified",
+        "issue_type": (issue.get("type") or {}).get("name"), "create_time_complexity": field_complexity,
+        "claim_complexity": complexity, "claim_estimate_hours": hours, "claim_estimate_source": source_text,
+        "claim_created_at": first["created_at"], "claim_updated_at": first["updated_at"],
+        "claimant_kind": ((first.get("user") or {}).get("type") or "unknown").lower(),
+        "start_at": start_at, "start_kind": start_kind, "merged_prs": prs, "closed_at": issue["closed_at"],
+        "end_at": end_at, "end_kind": end_kind,
+        "elapsed_hours": hours_between(start_at, end_at) if end_at else None,
+        "active_hours_by_threshold": None, "active_coverage": None, "event_span_hours": None,
+        "human_wait_hours_by_threshold": None, "interruption_hours_by_threshold": None,
+        "downtime_hours_by_threshold": None, "other_idle_hours_by_threshold": None, "subsystems": None,
+        "quality_flags": sorted(set(flags)), "sources": sources,
+    }
+    validate_record(rec)
+    return rec
+
+
+def create_time_complexity(issue, timeline):
+    """The Complexity field value as of issue creation, or None when the timeline cannot prove it.
+
+    Returns ``(value or None, flag or None)``. The stored value is the one read at acquisition. It counts as
+    the create-time value only when every current issue field has an ``issue_field_added`` event within
+    CREATE_FIELD_WINDOW_SECONDS of the issue's ``created_at`` and no field event of any kind (changed, removed,
+    added later) exists. The events name no field, so every field must be accounted for.
+    """
+    values = issue.get("issue_field_values") or []
+    stored = next(((v.get("single_select_option") or {}).get("name") for v in values
+                   if v.get("issue_field_name") == "Complexity"), None)
+    if not stored:
+        return None, None
+    events = [e for e in timeline if str(e.get("event", "")).startswith("issue_field_")]
+    created = ts(issue["created_at"])
+    proven = len(events) >= len(values) and all(
+        e["event"] == "issue_field_added" and 0 <= (ts(e["created_at"]) - created).total_seconds()
+        <= CREATE_FIELD_WINDOW_SECONDS for e in events)
+    if proven:
+        return stored.lower(), None
+    return None, "complexity-field-not-proven-at-create"
+
+
+def _other_issue_numbers(pr, repo):
+    """Issue numbers the pull request names by keyword or branch (to detect a pull request shared by issues)."""
+    nums = {int(i) for t, i in _KEYWORD.findall(pr.get("body") or "") if not t or t.lower() == repo.lower()}
+    m = _BRANCH.search((pr.get("head") or {}).get("ref") or "")
+    if m:
+        nums.add(int(m.group(1)))
+    return nums
+
+
+def cross_check_summary(summary_dir, number, hours):
+    """Compare the claim estimate with .dev/issues/<N>/issue-summary.md of this checkout, when it exists."""
+    if summary_dir is None:
+        return None
+    path = Path(summary_dir) / str(number) / "issue-summary.md"
+    if not path.is_file():
+        return None
+    data = path.read_bytes()
+    m = _SUMMARY_EFFORT.search(data.decode("utf-8", "replace"))
+    differs = bool(m) and hours is not None and Decimal(m.group(1)) != hours
+    return {"differs": differs, "source": {"kind": "issue_summary_file", "locator": f".dev/issues/{number}/issue-summary.md",
+                                           "content_hash": hashlib.sha256(data).hexdigest()}}
+
+
+def validate_record(rec):
+    missing = [f for f in FIELDS if f not in rec]
+    extra = [k for k in rec if k not in FIELDS]
+    if missing or extra:
+        raise SchemaError(f"fields differ from the schema: missing {missing}, unknown {extra}")
+    if rec["schema_version"] != SCHEMA_VERSION:
+        raise SchemaError(f"unknown schema_version {rec['schema_version']!r}")
+
+
+def validate_dataset(records):
+    seen = set()
+    for rec in records:
+        validate_record(rec)
+        if rec["record_key"] in seen:
+            raise SchemaError(f"duplicate record key {rec['record_key']}")
+        seen.add(rec["record_key"])
+    return len(seen)
diff --git a/.dev/estimation/tools/test_records.py b/.dev/estimation/tools/test_records.py
new file mode 100644
index 000000000..1d92e3871
--- /dev/null
+++ b/.dev/estimation/tools/test_records.py
@@ -0,0 +1,353 @@
+import json
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+
+from tools import acquire, records
+
+REPO = "IronbellyOrg/IronClaude"
+POLICY = json.loads((Path(__file__).resolve().parents[1] / "policy.json").read_text())
+
+
+def claim_body(hours="8 hours", complexity="medium"):
+    return f"## Claimed\n\n- **Effort estimate:** {hours}\n- **Complexity:** {complexity}\n\n<!-- sc:issue:claim -->"
+
+
+def issue(n, created="2026-01-01T00:00:00Z", closed="2026-01-02T00:00:00Z", reason="completed", comments=1, typ="Feature"):
+    return {"number": n, "html_url": f"https://github.com/{REPO}/issues/{n}", "created_at": created,
+            "closed_at": closed, "state_reason": reason, "comments": comments, "type": {"name": typ}}
+
+
+def claim(cid, at="2026-01-01T10:00:00Z", body=None, updated=None, user="User"):
+    return {"id": cid, "created_at": at, "updated_at": updated or at, "body": body or claim_body(),
+            "user": {"type": user}}
+
+
+def pr(n, merged="2026-01-02T00:00:00Z", ref="x", body=""):
+    return {"number": n, "merged_at": merged, "head": {"ref": ref}, "body": body, "html_url": f"https://x/pull/{n}"}
+
+
+def make_raw(tmp_path, issues, comments=None, pulls=(), commits=None, files=None, timeline=None,
+             closed=None, truncated=()):
+    """Store a synthetic raw folder with acquire.Store (so pages carry their hashes)."""
+    root = tmp_path / "estimation"
+    store = acquire.Store(root, {REPO: "public"})
+    comments, commits, files, timeline = comments or {}, commits or {}, files or {}, timeline or {}
+    store.put(REPO, "issues", "issues-p001", issues)
+    for n, cs in comments.items():
+        store.put(REPO, "comments", f"comments-{n}-p001", cs)
+    store.put(REPO, "pulls", "pulls-list-p001", list(pulls))
+    for n, ev in timeline.items():
+        store.put(REPO, "timeline", f"timeline-{n}-p001", ev)
+    expanded = {}
+    for p in pulls:
+        n = p["number"]
+        store.put(REPO, "pull_detail", f"pull-{n}", {"number": n, "html_url": p["html_url"]})
+        store.put(REPO, "pull_files", f"files-{n}-p001", [{"filename": f} for f in files.get(n, ["a.py"])])
+        store.put(REPO, "pull_commits", f"commits-{n}-p001",
+                  [{"sha": "s", "commit": {"author": {"date": d}, "committer": {"date": d}}}
+                   for d in commits.get(n, ["2026-01-01T12:00:00Z"])])
+        expanded[str(n)] = {"files_truncated": n in truncated}
+    claimed = {str(n): [c["id"] for c in cs if "sc:issue:claim" in c["body"]]
+               for n, cs in comments.items() if any("sc:issue:claim" in c["body"] for c in cs)}
+    index = {"closed_issues": closed or sorted(i["number"] for i in issues), "claimed_issues": claimed,
+             "pull_requests": expanded}
+    store.put(REPO, "index", "index", index)
+    return store.folder(REPO)
+
+
+def run(folder, listed, **kw):
+    return records.build(REPO, folder, listed, POLICY, **kw)
+
+
+def simple(tmp_path, **kw):
+    """Issue 1: claimed 10:00, one merged PR (#10, branch issue-1), merged and closed on 2026-01-02."""
+    return make_raw(tmp_path, [issue(1)], comments={1: [claim(11)]}, pulls=[pr(10, ref="me/issue-1-x")], **kw)
+
+
+def test_start_is_the_earliest_event_and_a_tie_names_the_listed_first(tmp_path):
+    folder = simple(tmp_path, commits={10: ["2026-01-01T10:00:00Z"]})  # first commit == claim time
+    rec = run(folder, [1])["records"][0]
+    assert rec["start_kind"] == "claim_comment" and rec["start_at"] == "2026-01-01T10:00:00Z"
+    assert "pre-claim" not in rec["quality_flags"]
+
+
+def test_pre_claim_and_first_commit_start_flags(tmp_path):
+    folder = simple(tmp_path, commits={10: ["2026-01-01T08:00:00Z", "2026-01-01T09:00:00Z"]})
+    rec = run(folder, [1])["records"][0]
+    assert rec["start_kind"] == "first_commit_of_linked_pull_request" and rec["start_at"] == "2026-01-01T08:00:00Z"
+    assert {"pre-claim", "start=first-commit"} <= set(rec["quality_flags"])
+    assert rec["elapsed_hours"] == Decimal("16.000000")  # 08:00 to 00:00 next day
+    assert rec["claim_created_at"] == "2026-01-01T10:00:00Z"
+
+
+def test_claim_comment_with_a_changed_updated_at_is_flagged(tmp_path):
+    folder = make_raw(tmp_path, [issue(1)], comments={1: [claim(11, updated="2026-01-01T11:00:00Z")]})
+    rec = run(folder, [1])["records"][0]
+    assert "claim-comment-edited" in rec["quality_flags"] and rec["claim_updated_at"] == "2026-01-01T11:00:00Z"
+
+
+def test_three_link_channels(tmp_path):
+    issues = [issue(1), issue(2), issue(3, closed="2026-01-03T00:00:00Z")]
+    comments = {n: [claim(10 + n)] for n in (1, 2, 3)}
+    pulls = [pr(20, ref="issue-1"),                                   # branch
+             pr(21, body="This PR fixes #2 and more"),                # closing keyword
+             pr(22, merged="2026-01-02T23:59:30Z", ref="plain"),      # closing reference: 30 s before the close
+             pr(23, ref="unrelated", body="mentions #3 only")]        # no channel
+    timeline = {3: [{"event": "cross-referenced", "source": {"issue": {"number": 22, "pull_request": {}}}}]}
+    out = run(make_raw(tmp_path, issues, comments, pulls, timeline=timeline), [1, 2, 3])["records"]
+    by = {r["issue_number"]: r["merged_prs"] for r in out}
+    assert [(p["number"], p["link_channel"]) for p in by[1]] == [(20, ["branch"])]
+    assert [(p["number"], p["link_channel"]) for p in by[2]] == [(21, ["closing_keyword"])]
+    assert [(p["number"], p["link_channel"]) for p in by[3]] == [(22, ["closing_reference"])]
+
+
+def test_closing_reference_needs_the_timeline_and_the_close_time(tmp_path):
+    pulls = [pr(22, merged="2026-01-01T20:00:00Z", ref="plain")]  # merged 4 h before the close
+    timeline = {1: [{"event": "cross-referenced", "source": {"issue": {"number": 22, "pull_request": {}}}}]}
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls, timeline=timeline), [1])["records"][0]
+    assert rec["merged_prs"] == [] and "close-only" in rec["quality_flags"]
+
+
+def test_close_only_issue_is_its_own_population(tmp_path):
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}), [1])["records"][0]
+    assert rec["end_kind"] == "close" and rec["end_at"] == rec["closed_at"] and "close-only" in rec["quality_flags"]
+    assert rec["elapsed_hours"] == Decimal("14.000000")
+
+
+def test_end_is_the_last_linked_merge_and_paths_are_kept(tmp_path):
+    pulls = [pr(10, merged="2026-01-01T20:00:00Z", ref="issue-1"), pr(11, merged="2026-01-01T22:00:00Z", ref="issue-1-b")]
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls, files={10: ["b.py", "a.py"]}), [1])["records"][0]
+    assert rec["end_at"] == "2026-01-01T22:00:00Z" and rec["end_kind"] == "last-linked-pr-merge"
+    assert rec["merged_prs"][0]["changed_paths"] == ["a.py", "b.py"]
+    assert rec["elapsed_hours"] == Decimal("12.000000")
+
+
+def test_ambiguous_link_gives_a_null_authoritative_end(tmp_path):
+    issues = [issue(1), issue(2)]
+    pulls = [pr(10, ref="issue-1", body="Closes #1 and closes #2")]  # one pull request closes two issues
+    out = run(make_raw(tmp_path, issues, {1: [claim(11)], 2: [claim(12)]}, pulls), [1, 2])["records"]
+    assert all(r["end_at"] is None and r["end_kind"] == "ambiguous-link" and r["elapsed_hours"] is None for r in out)
+    assert all("ambiguous-link" in r["quality_flags"] for r in out)
+
+
+def test_estimate_longer_than_the_claim_to_close_wall_clock_is_flagged(tmp_path):
+    body = claim_body("40 hours")  # claim 10:00, close next day 00:00 = 14 h
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11, body=body)]}), [1])["records"][0]
+    assert "estimate-exceeds-wallclock" in rec["quality_flags"] and rec["claim_estimate_hours"] == Decimal("40")
+
+
+def test_claim_without_parseable_hours_is_rejected_with_a_reason_not_dropped(tmp_path):
+    comments = {1: [claim(11, body=claim_body("a few days"))]}
+    out = run(make_raw(tmp_path, [issue(1)], comments), [1])
+    assert out["records"] == []
+    assert [(e["kind"], e["reason"], e["record_key"]) for e in out["ledger"]] == \
+        [("rejected", "claim-estimate-unparseable", f"{REPO}#1".lower())]
+    assert "comments/comments-1-p*.json#11" == out["ledger"][0]["locator"]
+
+
+def test_an_estimate_range_is_kept_with_a_flag_and_no_single_hours_value(tmp_path):
+    comments = {1: [claim(11, body=claim_body("3-5 hours (research)"))]}
+    rec = run(make_raw(tmp_path, [issue(1)], comments), [1])["records"][0]
+    assert rec["claim_estimate_hours"] is None and "estimate-range" in rec["quality_flags"]
+    assert rec["claim_estimate_source"].endswith("range 3-5 hours")
+
+
+def test_exclusions_each_get_one_policy_reason_and_the_sum_holds(tmp_path):
+    issues = [issue(1), issue(2, reason="not_planned"), issue(3, reason="duplicate"), issue(4)]
+    comments = {1: [claim(11)], 4: [{"id": 14, "created_at": "2026-01-01T01:00:00Z", "updated_at": "x",
+                                     "body": "plain", "user": {"type": "User"}}]}
+    out = run(make_raw(tmp_path, issues, comments), [1])
+    assert len(out["records"]) + len(out["ledger"]) == 4 == out["report"]["closed_issues"]
+    assert sorted((e["reason"]) for e in out["ledger"]) == ["duplicate", "no-claim-comment", "not-planned"]
+    assert all(e["reason"] in POLICY["exclusion_reasons"] for e in out["ledger"])
+    assert {e["record_key"] for e in out["ledger"]} == {f"{REPO}#{n}".lower() for n in (2, 3, 4)}
+
+
+def test_re_claim_and_multiple_assignees_are_flagged_not_dropped(tmp_path):
+    comments = {1: [claim(11), claim(12, at="2026-01-01T12:00:00Z")]}
+    timeline = {1: [{"event": "assigned", "assignee": {"login": "a"}}, {"event": "assigned", "assignee": {"login": "b"}}]}
+    rec = run(make_raw(tmp_path, [issue(1)], comments, timeline=timeline), [1])["records"][0]
+    assert {"re-claim", "multiple-assignees"} <= set(rec["quality_flags"])
+    assert rec["claim_created_at"] == "2026-01-01T10:00:00Z"  # the first claim comment
+
+
+def test_files_truncated_pull_request_flags_the_record(tmp_path):
+    rec = run(simple(tmp_path, truncated=(10,)), [1])["records"][0]
+    assert "files_truncated" in rec["quality_flags"]
+
+
+def test_summary_file_cross_check(tmp_path):
+    summaries = tmp_path / "issues"
+    (summaries / "1").mkdir(parents=True)
+    (summaries / "1" / "issue-summary.md").write_text("- Effort estimate: 6 hours\n")
+    rec = run(simple(tmp_path), [1], summary_dir=summaries)["records"][0]
+    assert "summary-differs" in rec["quality_flags"]  # the claim comment says 8
+    assert [s["kind"] for s in rec["sources"]][-1] == "issue_summary_file"
+    (summaries / "1" / "issue-summary.md").write_text("- Effort estimate: 8 hours\n")
+    assert "summary-differs" not in run(simple(tmp_path / "again"), [1], summary_dir=summaries)["records"][0]["quality_flags"]
+
+
+def test_every_source_carries_a_content_hash(tmp_path):
+    rec = run(simple(tmp_path), [1])["records"][0]
+    assert rec["sources"] and all(len(s["content_hash"]) == 64 for s in rec["sources"])
+
+
+# ---- population guard ----
+
+def test_guard_fails_on_an_empty_population(tmp_path):
+    with pytest.raises(records.PopulationGuardError):
+        run(make_raw(tmp_path, [], {}, closed=[]), [])
+
+
+def test_guard_fails_on_a_listed_number_that_was_not_acquired_even_if_another_claim_was_acquired_unlisted(tmp_path):
+    folder = make_raw(tmp_path, [issue(1), issue(2)], {1: [claim(11)], 2: [claim(12)]})
+    with pytest.raises(records.PopulationGuardError, match="not acquired"):
+        run(folder, [1, 99])  # 99 is listed but absent; 2 is acquired but unlisted
+
+
+def test_an_acquired_claimed_issue_missing_from_the_list_is_reported_not_an_error(tmp_path):
+    folder = make_raw(tmp_path, [issue(1), issue(2)], {1: [claim(11)], 2: [claim(12)]})
+    out = run(folder, [1])
+    assert out["report"]["claimed_acquired_not_listed"] == [2] and len(out["records"]) == 2
+
+
+def test_missing_list_is_a_named_error(tmp_path):
+    with pytest.raises(records.PopulationGuardError, match="missing"):
+        run(simple(tmp_path), None)
+
+
+def test_list_is_read_from_survey_json_for_public_and_survey_local_json_for_non_public(tmp_path):
+    public = tmp_path / "survey.json"
+    local = tmp_path / "survey-local.json"
+    public.write_text(json.dumps({"repositories": [{"repository": REPO, "claim_issue_numbers": [1, 2]}]}))
+    local.write_text(json.dumps({"repositories": [{"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}]}))
+    assert records.read_survey_numbers(REPO, "public", public, local) == [1, 2]
+    assert records.read_survey_numbers("IronbellyOrg/priv", "non_public", public, local) == [9]
+    with pytest.raises(records.PopulationGuardError, match="no claimed-issue list"):
+        records.read_survey_numbers("IronbellyOrg/other", "non_public", public, local)
+    with pytest.raises(records.PopulationGuardError, match="survey file missing"):
+        records.read_survey_numbers(REPO, "public", tmp_path / "none.json", local)
+
+
+# ---- schema ----
+
+def good(tmp_path):
+    return run(simple(tmp_path), [1])["records"][0]
+
+
+def test_schema_accepts_a_built_record_with_every_field_in_order(tmp_path):
+    rec = good(tmp_path)
+    assert tuple(rec) == records.FIELDS
+    assert records.validate_dataset([rec]) == 1
+
+
+def test_schema_fails_on_a_missing_field(tmp_path):
+    rec = good(tmp_path)
+    del rec["start_kind"]
+    with pytest.raises(records.SchemaError, match="missing"):
+        records.validate_record(rec)
+
+
+def test_schema_fails_on_an_unknown_field_and_an_unknown_version(tmp_path):
+    rec = good(tmp_path)
+    with pytest.raises(records.SchemaError, match="unknown"):
+        records.validate_record({**rec, "extra": 1})
+    with pytest.raises(records.SchemaError, match="schema_version"):
+        records.validate_record({**rec, "schema_version": "2"})
+
+
+def test_schema_fails_on_a_duplicate_record_key(tmp_path):
+    rec = good(tmp_path)
+    with pytest.raises(records.SchemaError, match="duplicate"):
+        records.validate_dataset([rec, dict(rec)])
+
+
+def test_a_reason_outside_policy_is_refused():
+    with pytest.raises(records.RecordsError):
+        records.reject([], REPO, 1, "excluded", "made-up-reason", "x", "y", POLICY)
+
+
+# ---- create-time complexity field (the value counts only when the timeline proves it) ----
+
+FLAG = "complexity-field-not-proven-at-create"
+
+
+def with_field(i, name="Medium", extra_fields=("Priority",)):
+    values = [{"issue_field_name": f, "single_select_option": {"name": "High"}} for f in extra_fields]
+    values.append({"issue_field_name": "Complexity", "single_select_option": {"name": name}})
+    return {**i, "issue_field_values": values}
+
+
+def field_event(kind="issue_field_added", at="2026-01-01T00:00:05Z"):
+    return {"event": kind, "created_at": at}
+
+
+def field_record(tmp_path, events, **kw):
+    folder = make_raw(tmp_path, [with_field(issue(1), **kw)], {1: [claim(11)]}, timeline={1: events})
+    return run(folder, [1])["records"][0]
+
+
+def test_field_values_added_within_a_minute_of_creation_are_the_create_time_value(tmp_path):
+    rec = field_record(tmp_path, [field_event(at="2026-01-01T00:00:02Z"), field_event(at="2026-01-01T00:00:06Z")])
+    assert rec["create_time_complexity"] == "medium" and FLAG not in rec["quality_flags"]
+
+
+def test_a_field_first_set_a_month_later_is_not_a_create_time_value(tmp_path):  # the issue 289 shape
+    rec = field_record(tmp_path, [field_event(at="2026-01-31T00:00:00Z"), field_event(at="2026-01-31T00:00:00Z")])
+    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
+
+
+def test_a_later_change_remove_or_second_add_defeats_the_proof(tmp_path):  # the issue 517 shape
+    at_creation = [field_event(at="2026-01-01T00:00:02Z"), field_event(at="2026-01-01T00:00:03Z")]
+    for later in (field_event("issue_field_changed", "2026-01-05T00:00:00Z"),
+                  field_event("issue_field_removed", "2026-01-05T00:00:00Z"),
+                  field_event("issue_field_added", "2026-01-05T00:00:01Z")):
+        rec = field_record(tmp_path / later["event"] / later["created_at"][-9:-1].replace(":", ""),
+                           at_creation + [later])
+        assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"], later
+
+
+def test_a_change_inside_the_first_minute_is_still_not_an_add(tmp_path):
+    rec = field_record(tmp_path, [field_event(at="2026-01-01T00:00:02Z"), field_event("issue_field_changed")])
+    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
+
+
+def test_fewer_adds_than_current_fields_is_not_proven(tmp_path):  # the issue 326 shape: one field came later
+    rec = field_record(tmp_path, [field_event(at="2026-01-01T00:00:01Z")])
+    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
+
+
+def test_a_value_with_no_field_events_at_all_is_not_proven(tmp_path):
+    rec = field_record(tmp_path, [])
+    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
+
+
+def test_an_event_before_creation_is_not_a_create_time_event(tmp_path):
+    rec = field_record(tmp_path, [field_event(at="2025-12-31T23:59:59Z"), field_event(at="2026-01-01T00:00:02Z")])
+    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
+
+
+def test_no_complexity_field_leaves_it_null_without_a_flag(tmp_path):
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}), [1])["records"][0]
+    assert rec["create_time_complexity"] is None
+    assert not [f for f in rec["quality_flags"] if f.startswith("complexity-field")]
+
+
+STORED = Path(__file__).resolve().parents[1] / "dataset" / "pending" / "raw" / "IronbellyOrg__IronClaude"
+
+
+@pytest.mark.skipif(not (STORED / "index").is_dir(), reason="the stored raw data is not present")
+def test_stored_issue_289_is_not_proven_at_create_and_the_claim_flow_keeps_its_value():
+    issue_289 = next(i for i in acquire.load_pages(STORED, "issues") if i.get("number") == 289)
+    timeline = acquire.load_pages(STORED, "timeline", "timeline-289-")
+    assert records.create_time_complexity(issue_289, timeline) == (None, FLAG)
+
+
+def test_source_pages_of_a_pull_request_are_not_mixed_with_one_that_shares_its_number_prefix(tmp_path):
+    pulls = [pr(9, ref="issue-1"), pr(90, ref="unrelated")]
+    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls), [1])["records"][0]
+    detail = [s["locator"] for s in rec["sources"] if s["kind"] == "pull_detail"]
+    assert detail == ["pull_detail/pull-9.json"]
+    assert [p["number"] for p in rec["merged_prs"]] == [9]
diff --git a/.dev/estimation/tools/acquire.py b/.dev/estimation/tools/acquire.py
new file mode 100644
index 000000000..d4e22054a
--- /dev/null
+++ b/.dev/estimation/tools/acquire.py
@@ -0,0 +1,394 @@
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
+from __future__ import annotations
+
+import hashlib
+import json
+import re
+import shutil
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
+BUDGET_CHECK_EVERY = 100  # calls between rate-limit checks
+BUDGET_FLOOR = 200  # wait for the reset when fewer core calls than this remain
+
+
+def visibility_owner():
+    return "IronbellyOrg"
+
+
+def _pr_fields(p):
+    keep = {k: p.get(k) for k in ("number", "html_url", "title", "state", "merged", "merged_at", "created_at",
+                                  "closed_at", "body", "changed_files", "commits", "additions", "deletions")
+            if k in p}
+    for side in ("head", "base"):
+        if side in p:
+            keep[side] = {"ref": (p[side] or {}).get("ref")}
+    return keep
+
+
+def _commit_fields(c):
+    commit = c.get("commit") or {}
+    return {"sha": c.get("sha"), "parents": [{"sha": x.get("sha")} for x in c.get("parents", [])],
+            "commit": {"author": {"date": (commit.get("author") or {}).get("date")},
+                       "committer": {"date": (commit.get("committer") or {}).get("date")}}}
+
+
+def _file_fields(f):
+    return {k: v for k, v in f.items() if k not in ("patch", "blob_url", "raw_url", "contents_url")}
+
+
+REDUCED = {  # kind -> (function applied to every stored item, plain description for index.json)
+    "pulls": (_pr_fields, "kept number, html_url, title, state, merged, merged_at, created_at, closed_at, body, "
+                          "head.ref, base.ref"),
+    "pull_detail": (_pr_fields, "kept the same fields plus changed_files, commits, additions, deletions"),
+    "pull_files": (_file_fields, "dropped patch, blob_url, raw_url, contents_url"),
+    "pull_commits": (_commit_fields, "kept sha, parents[].sha, commit.author.date, commit.committer.date"),
+}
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
+    """Writes raw pages through the visibility router and counts files and items per repository."""
+
+    def __init__(self, root, vis_by_repo):
+        self.root, self.vis = Path(root), vis_by_repo
+        self.files, self.items, self.queries = {}, {}, {}
+
+    def folder(self, repo):
+        return visibility.pending_root(self.vis[repo], self.root) / "raw" / repo.replace("/", "__")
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
+            visibility.write_record(self.vis[repo], path.with_name(path.name + ".sha256"), digest + "\n", self.root)
+        n = len(data) if isinstance(data, list) else 1
+        self.files.setdefault(repo, {})[kind] = self.files.get(repo, {}).get(kind, 0) + len(chunks)
+        self.items.setdefault(repo, {})[kind] = self.items.get(repo, {}).get(kind, 0) + n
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
+        self._classify, self._seen, self.calls, self.waited, self.repo = classify, {}, 0, 0, None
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
+        rc, out = self.gh.runner(["gh", "api", f"repos/{repo}", "--method", "GET", "--include"])
+        remaining = re.search(r"^x-ratelimit-remaining:\s*(\d+)", out or "", re.I | re.M)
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
+            self._seen[full_name] = ours and self._classify(full_name) == visibility.PUBLIC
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
+                origin = repository.get("full_name") or (issue.get("repository_url") or "").split("/repos/")[-1]
+                if origin.lower() != repo.lower() and not self.other_is_public(origin):
+                    e = {"event": e["event"], "created_at": e.get("created_at"), "id": e.get("id"),
+                         "source": {"redacted": "cross reference from a non-public repository"}}
+            out.append(e)
+        return out
+
+    def paged(self, repo, path, kind, name, extra=()):
+        items, page = [], 1
+        while True:
+            args = ["gh", "api", path, "--method", "GET", "-f", f"per_page={PER_PAGE}", "-f", f"page={page}", *extra]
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
+            raise AcquireError(f"GraphQL errors for {name}: {str(data['errors'])[:200]}")
+        self.store.put(repo, kind, name, data)
+        return data
+
+    def acquire_repository(self, repo):
+        owner, name = repo.split("/")
+        self.repo = repo
+        self.store.reset(repo)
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
+        details = {pr: self.acquire_pull_request(repo, pr) for pr in sorted(merged)}
+        for n in sorted(claim_comments):
+            for comment in claim_comments[n]:
+                self.acquire_edits(repo, owner, name, comment)
+        index = {"repository": repo, "closed_issues": sorted(i["number"] for i in issues),
+                 "claimed_issues": {str(n): sorted(ids) for n, ids in sorted(claimed.items())},
+                 "candidates": {str(n): prs for n, prs in sorted(candidates.items())},
+                 "merged_pull_requests_listed": len(merged),
+                 "reduced_fields": {k: v[1] for k, v in REDUCED.items()},
+                 "pull_requests": {str(n): d for n, d in sorted(details.items())}}
+        self.store.put(repo, "index", "index", index)
+        derived = self.store.items.setdefault(repo, {})
+        derived["closed_issues"] = len(issues)
+        derived["claimed_issues"] = len(claimed)
+        derived["claim_comments"] = sum(len(v) for v in claim_comments.values())
+        derived["merged_pull_requests"] = len(merged)
+        derived["pull_requests_expanded"] = len(details)
+        derived["files_truncated"] = sum(1 for d in details.values() if d["files_truncated"])
+        return index
+
+    def acquire_pull_request(self, repo, number):
+        detail_args = ["gh", "api", f"repos/{repo}/pulls/{number}", "--method", "GET"]
+        self.store.note_query(repo, "pull_detail", detail_args)
+        detail = self.call(detail_args)
+        self.store.put(repo, "pull_detail", f"pull-{number}", _pr_fields(detail))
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
+def run(runner=_run_gh, sleeper=time.sleep, root=visibility.ROOT, bound=None, survey_path=None, clock=time.time):
+    root = Path(root)
+    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
+    survey = json.loads(survey_path.read_text(encoding="utf-8"))
+    gh = Gh(runner, sleeper, retry_bound(root) if bound is None else bound)
+    vis = {repo: visibility.classify(repo, runner) for repo in survey["in_scope"]}
+    store = Store(root, vis)
+    acq = Acquirer(gh, store, classify=lambda r: visibility.classify(r, runner), sleeper=sleeper, clock=clock)
+    for repo in survey["in_scope"]:
+        acq.acquire_repository(repo)
+    summary = {"schema_version": "1",
+               "note": "files = stored page files per kind; items = entries in them (issues includes pull requests)",
+               "repositories": [
+                   {"repository": repo, "visibility": vis[repo],
+                    "files": dict(sorted(store.files.get(repo, {}).items())),
+                    "items": dict(sorted(store.items.get(repo, {}).items()))}
+                   for repo in survey["in_scope"]]}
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
+        if not all(isinstance(v, int) for part in ("files", "items") for v in entry[part].values()):
+            raise AcquireError("summary may hold counts only")
+    return summary
+
+
+if __name__ == "__main__":
+    result = run()
+    for entry in result["repositories"]:
+        print(entry["repository"], entry["visibility"], "files per kind:", entry["files"], "items:", entry["items"])
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-test.log
new file mode 100644
index 000000000..89fbdbece
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-test.log
@@ -0,0 +1,17 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 121 items
+
+.dev/estimation/tools/test_acquire.py ......................             [ 18%]
+.dev/estimation/tools/test_gh_calls.py ..........................        [ 39%]
+.dev/estimation/tools/test_records.py .................................. [ 67%]
+..                                                                       [ 69%]
+.dev/estimation/tools/test_survey.py ...........                         [ 78%]
+.dev/estimation/tools/test_visibility.py ..........................      [100%]
+
+============================= 121 passed in 1.29s ==============================
+All checks passed!
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.txt
new file mode 100644
index 000000000..ca42982d0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.txt
@@ -0,0 +1,8 @@
+IronbellyOrg/IronClaude {'repository': 'IronbellyOrg/IronClaude', 'closed_issues': 198, 'included': 55, 'excluded': 143, 'claimed_acquired_not_listed': []} {'complexity-field-not-proven-at-create': 18, 'estimate-exceeds-wallclock': 29, 'multiple-assignees': 3, 'claim-comment-edited': 1, 'close-only': 5, 'ambiguous-link': 2, 'pre-claim': 3, 'start=first-commit': 3, 're-claim': 1} {('excluded', 'no-claim-comment'): 61, ('excluded', 'not-planned'): 81, ('excluded', 'duplicate'): 1} {'last-linked-pr-merge': 48, 'close': 5, 'ambiguous-link': 2}
+  create_time_complexity proven: 15 unproven (value present but not proven at create): 18
+  review's 7 + #517 now null with flag: [289, 290, 352, 393, 517, 571, 676, 698] missing from the unproven set: []
+  proven issue numbers: [504, 512, 606, 638, 647, 651, 668, 669, 687, 737, 764, 834, 848, 922, 926]
+<non-public repository> {'repository': '<non-public repository>', 'closed_issues': 92, 'included': 7, 'excluded': 85, 'claimed_acquired_not_listed': []} {'estimate-exceeds-wallclock': 1, 'ambiguous-link': 1, 'complexity-field-not-proven-at-create': 1} {('excluded', 'no-claim-comment'): 78, ('excluded', 'not-planned'): 6, ('excluded', 'duplicate'): 1} {'last-linked-pr-merge': 6, 'ambiguous-link': 1}
+  create_time_complexity proven: 1 unproven (value present but not proven at create): 1
+<non-public repository> {'repository': '<non-public repository>', 'closed_issues': 1, 'included': 0, 'excluded': 1, 'claimed_acquired_not_listed': []} {} {('excluded', 'not-planned'): 1} {}
+  create_time_complexity proven: 0 unproven (value present but not proven at create): 0
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.py b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.py
new file mode 100644
index 000000000..b0f6b1a87
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.py
@@ -0,0 +1,24 @@
+import json, sys, collections
+from pathlib import Path
+sys.path.insert(0, ".dev/estimation")
+from tools import records
+policy = json.loads(Path(".dev/estimation/policy.json").read_text())
+E = Path(".dev/estimation")
+FLAG = "complexity-field-not-proven-at-create"
+for repo, folder, listfile in (("IronbellyOrg/IronClaude", E/"dataset/pending/raw/IronbellyOrg__IronClaude", E/"dataset/pending/survey.json"),
+                               ("<non-public repository>", E/"local/pending/raw/<non-public repository>", E/"local/pending/survey-local.json"),
+                               ("<non-public repository>", E/"local/pending/raw/<non-public repository>", E/"local/pending/survey-local.json")):
+    survey = json.loads(listfile.read_text())
+    nums = [r for r in survey["repositories"] if r["repository"] == repo][0].get("claim_issue_numbers")
+    out = records.build(repo, folder, nums, policy, summary_dir=".dev/issues" if repo.endswith("IronClaude") else None)
+    recs = out["records"]
+    flags = collections.Counter(f for r in recs for f in r["quality_flags"])
+    reasons = collections.Counter((e["kind"], e["reason"]) for e in out["ledger"])
+    proven = [r["issue_number"] for r in recs if r["create_time_complexity"] is not None]
+    unproven = [r["issue_number"] for r in recs if FLAG in r["quality_flags"]]
+    print(repo, out["report"], dict(flags), dict(reasons), dict(collections.Counter(r["end_kind"] for r in recs)))
+    print("  create_time_complexity proven:", len(proven), "unproven (value present but not proven at create):", len(unproven))
+    if repo.endswith("IronClaude"):
+        want = {289, 290, 352, 393, 571, 676, 698, 517}
+        print("  review's 7 + #517 now null with flag:", sorted(want & set(unproven)), "missing from the unproven set:", sorted(want - set(unproven) - {r["issue_number"] for r in recs if r["issue_number"] not in {x["issue_number"] for x in recs}}))
+        print("  proven issue numbers:", proven)

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/estimation/tools/acquire.py b/.dev/estimation/tools/acquire.py
deleted file mode 100644
index d4e22054a..000000000
--- a/.dev/estimation/tools/acquire.py
+++ /dev/null
@@ -1,394 +0,0 @@
-"""Acquire raw issue, comment, pull request, commit and edit-history data (read only).
-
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
-"""
-from __future__ import annotations
-
-import hashlib
-import json
-import re
-import shutil
-import sys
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
-
-if __name__ == "__main__":
-    result = run()
-    for entry in result["repositories"]:
-        print(entry["repository"], entry["visibility"], "files per kind:", entry["files"], "items:", entry["items"])
diff --git a/.dev/estimation/tools/records.py b/.dev/estimation/tools/records.py
deleted file mode 100644
index 371f3d6ee..000000000
--- a/.dev/estimation/tools/records.py
+++ /dev/null
@@ -1,348 +0,0 @@
-"""Build one dataset record per closed issue from the raw pages stored by acquire.py.
-
-``build(...)`` returns the included records, one ledger entry for every issue that is
-excluded or rejected (exactly one reason from policy.json each), and a report. It reads
-only stored pages (hash checked) and, as a cross-check, the claim summary files of this
-checkout. It writes nothing; build_dataset.py (Task 6) serialises the result.
-
-Link channels of a merged pull request to a closed issue (recomputed from the raw pages):
-
-- ``closing_keyword``: the pull request body says close/fix/resolve plus ``#<issue>``.
-- ``branch``: the head branch name holds ``issue-<issue>``.
-- ``closing_reference``: the pull request is a timeline cross reference of the issue and was
-  merged within 60 seconds before the issue was closed (GitHub closes an issue at the merge
-  of a pull request that carries a closing reference). UNVERIFIED: GitHub's own link record
-  is not in the REST timeline, so this is an inference from the two times.
-"""
-from __future__ import annotations
-
-import hashlib
-import json
-import re
-import sys
-from datetime import datetime
-from decimal import Decimal
-from pathlib import Path
-
-try:
-    from tools import acquire
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import acquire
-
-SCHEMA_VERSION = "1"
-FIELDS = (
-    "schema_version", "record_key", "repo", "issue_number", "issue_url", "completion_reason", "issue_type",
-    "create_time_complexity", "claim_complexity", "claim_estimate_hours", "claim_estimate_source",
-    "claim_created_at", "claim_updated_at", "claimant_kind", "start_at", "start_kind", "merged_prs",
-    "closed_at", "end_at", "end_kind", "elapsed_hours", "active_hours_by_threshold", "active_coverage",
-    "event_span_hours", "human_wait_hours_by_threshold", "interruption_hours_by_threshold",
-    "downtime_hours_by_threshold", "other_idle_hours_by_threshold", "subsystems", "quality_flags", "sources",
-)
-START_ORDER = ("claim_comment", "first_commit_of_linked_pull_request", "first_attributed_transcript_event",
-               "watcher_and_worker_events_where_a_source_exists")
-CLOSING_REFERENCE_WINDOW_SECONDS = 60
-
-_EFFORT = re.compile(r"^\s*[-*]\s*\*\*Effort estimate:\*\*\s*(.+?)\s*$", re.M | re.I)
-_COMPLEXITY = re.compile(r"^\s*[-*]\s*\*\*Complexity:\*\*\s*([A-Za-z-]+)", re.M | re.I)
-_HOURS = re.compile(r"(\d+(?:\.\d+)?)(?:\s*(?:-|to)\s*(\d+(?:\.\d+)?))?\s*hours?\b", re.I)
-_SUMMARY_EFFORT = re.compile(r"Effort estimate:\**\s*(\d+(?:\.\d+)?)\s*hours?", re.I)
-_BRANCH = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")
-_KEYWORD = re.compile(r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+(?:([\w.-]+/[\w.-]+))?#(\d+)", re.I)
-
-
-class RecordsError(Exception):
-    """Base class of named record-building stops."""
-
-
-class PopulationGuardError(RecordsError):
-    """The population cannot be accounted for; no dataset is produced."""
-
-
-class SchemaError(RecordsError):
-    """A record does not match the schema."""
-
-
-def ts(text):
-    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ")
-
-
-def hours_between(a, b):
-    return (Decimal((ts(b) - ts(a)).total_seconds()) / Decimal(3600)).quantize(Decimal("0.000001"))
-
-
-def parse_claim(body):
-    """Return (complexity word or None, hours Decimal or None, range (lo, hi) or None, hours text or None)."""
-    complexity = None
-    m = _COMPLEXITY.search(body)
-    if m:
-        complexity = m.group(1).lower()
-    e = _EFFORT.search(body)
-    if not e:
-        return complexity, None, None, None
-    h = _HOURS.search(e.group(1))
-    if not h:
-        return complexity, None, None, e.group(1)
-    if h.group(2):
-        return complexity, None, (Decimal(h.group(1)), Decimal(h.group(2))), e.group(1)
-    return complexity, Decimal(h.group(1)), None, e.group(1)
-
-
-def link_channels(number, repo, pr, issue_closed_at, timeline_prs):
-    """Channels by which merged pull request ``pr`` links to issue ``number`` (sorted names)."""
-    found = set()
-    for target, issue in _KEYWORD.findall(pr.get("body") or ""):
-        if int(issue) == number and (not target or target.lower() == repo.lower()):
-            found.add("closing_keyword")
-    m = _BRANCH.search((pr.get("head") or {}).get("ref") or "")
-    if m and int(m.group(1)) == number:
-        found.add("branch")
-    if pr["number"] in timeline_prs and issue_closed_at and pr.get("merged_at"):
-        gap = (ts(issue_closed_at) - ts(pr["merged_at"])).total_seconds()
-        if 0 <= gap <= CLOSING_REFERENCE_WINDOW_SECONDS:
-            found.add("closing_reference")
-    return sorted(found)
-
-
-def page_hashes(folder, kind, prefix):
-    """(relative locator, sha256) of each stored page of one kind whose name starts with ``prefix``."""
-    out = []
-    pattern = prefix if prefix.endswith(".json") else f"{prefix}*.json"  # a prefix ending in .json is one exact page
-    for p in sorted((Path(folder) / kind).glob(pattern)):
-        out.append((f"{kind}/{p.name}", p.with_name(p.name + ".sha256").read_text().strip()))
-    return out
-
-
-def reject(entry_list, repo, number, kind, reason, detail, locator, policy):
-    allowed = policy["rejection_reasons" if kind == "rejected" else "exclusion_reasons"]
-    if reason not in allowed:
-        raise RecordsError(f"reason not in policy.json: {reason}")
-    entry_list.append({"record_key": f"{repo}#{number}".lower(), "kind": kind, "reason": reason,
-                       "detail": detail, "locator": locator})
-
-
-def check_survey_list(repo, survey_numbers, claimed):
-    """Population guard against the survey list; returns the acquired claimed issues the list lacks."""
-    if survey_numbers is None:
-        raise PopulationGuardError(f"{repo}: the survey list of claimed issues is missing")
-    missing = sorted(set(survey_numbers) - set(claimed))
-    if missing:
-        raise PopulationGuardError(f"{repo}: listed claimed issues not acquired: {missing}")
-    return sorted(set(claimed) - set(survey_numbers))
-
-
-def read_survey_numbers(repo, repo_visibility, public_survey, local_survey):
-    """The survey's list of closed claimed issues of ``repo``.
-
-    A public repository's list is in survey.json, a non-public one's in survey-local.json (both in the
-    input folder of the build). A missing file or list stops the run with a named error.
-    """
-    if repo_visibility == "public":
-        path, rows = Path(public_survey), "repositories"
-    else:
-        path, rows = Path(local_survey), "repositories"
-    if not path.is_file():
-        raise PopulationGuardError(f"{repo}: survey file missing: {path}")
-    for row in json.loads(path.read_text(encoding="utf-8")).get(rows, []):
-        if row.get("repository") == repo and row.get("claim_issue_numbers") is not None:
-            return list(row["claim_issue_numbers"])
-    raise PopulationGuardError(f"{repo}: no claimed-issue list in {path.name}")
-
-
-def build(repo, folder, survey_numbers, policy, summary_dir=None):
-    """Build records for one repository from its raw folder (the ``raw/<owner>__<repo>`` directory)."""
-    folder = Path(folder)
-    index = acquire.load_pages(folder, "index")[0]
-    closed_numbers = index["closed_issues"]
-    claimed_ids = {int(k): v for k, v in index["claimed_issues"].items()}
-    unlisted = check_survey_list(repo, survey_numbers, claimed_ids)
-    issues = {i["number"]: i for i in acquire.load_pages(folder, "issues") if "pull_request" not in i}
-    merged = {p["number"]: p for p in acquire.load_pages(folder, "pulls") if p.get("merged_at")}
-    records, ledger = [], []
-    for number in closed_numbers:
-        issue = issues[number]
-        locator = f"issues/issues-p*.json#{number}"
-        reason = issue.get("state_reason")
-        if reason in ("not_planned", "duplicate"):
-            reject(ledger, repo, number, "excluded", reason.replace("_", "-"), f"state_reason {reason}", locator, policy)
-            continue
-        if number not in claimed_ids:
-            reject(ledger, repo, number, "excluded", "no-claim-comment", "no comment holds the claim marker",
-                   locator, policy)
-            continue
-        rec = build_record(repo, folder, issue, claimed_ids[number], merged, index, policy, summary_dir, ledger)
-        if rec is not None:
-            records.append(rec)
-    if not records and not ledger:
-        raise PopulationGuardError(f"{repo}: no included and no excluded records")
-    if len(records) + len(ledger) != len(closed_numbers):
-        raise PopulationGuardError(
-            f"{repo}: included {len(records)} + excluded {len(ledger)} != closed issues {len(closed_numbers)}")
-    keys = [r["record_key"] for r in records]
-    if len(keys) != len(set(keys)):
-        raise SchemaError("duplicate record key")
-    report = {"repository": repo, "closed_issues": len(closed_numbers), "included": len(records),
-              "excluded": len(ledger), "claimed_acquired_not_listed": unlisted}
-    return {"records": records, "ledger": ledger, "report": report}
-
-
-def build_record(repo, folder, issue, claim_ids, merged, index, policy, summary_dir, ledger):
-    number = issue["number"]
-    comments = acquire.load_pages(folder, "comments", f"comments-{number}-")
-    claims = sorted((c for c in comments if c["id"] in claim_ids), key=lambda c: (c["created_at"], c["id"]))
-    first = claims[0]
-    complexity, hours, rng, hours_text = parse_claim(first.get("body") or "")
-    flags = []
-    key = f"{repo}#{number}".lower()
-    comment_locator = f"comments/comments-{number}-p*.json#{first['id']}"
-    if hours is None and rng is None:
-        reject(ledger, repo, number, "rejected", "claim-estimate-unparseable",
-               f"no hours in the Effort estimate line: {hours_text!r}", comment_locator, policy)
-        return None
-    if rng is not None:
-        flags.append("estimate-range")
-    if len(claims) > 1:
-        flags.append("re-claim")
-    if first["updated_at"] != first["created_at"]:
-        flags.append("claim-comment-edited")
-    if issue["closed_at"] < issue["created_at"]:
-        reject(ledger, repo, number, "rejected", "impossible-event-order", "closed before created", comment_locator, policy)
-        return None
-    timeline = acquire.load_pages(folder, "timeline", f"timeline-{number}-")
-    timeline_prs = {e["source"]["issue"]["number"] for e in timeline
-                    if e.get("event") == "cross-referenced" and "pull_request" in (e.get("source") or {}).get("issue", {})}
-    assignees = {(e.get("assignee") or {}).get("login") for e in timeline if e.get("event") == "assigned"}
-    if len(assignees - {None}) > 1:
-        flags.append("multiple-assignees")
-    linked = {}
-    for n, pr in merged.items():
-        channels = link_channels(number, repo, pr, issue["closed_at"], timeline_prs)
-        if channels:
-            linked[n] = channels
-    known = set(index["closed_issues"])
-    shared = [n for n in linked if (_other_issue_numbers(merged[n], repo) & known) - {number}]
-    prs, first_commits, sources = [], [], []
-    for n in sorted(linked):
-        detail = acquire.load_pages(folder, "pull_detail", f"pull-{n}.json")[0]
-        files = acquire.load_pages(folder, "pull_files", f"files-{n}-")
-        commits = acquire.load_pages(folder, "pull_commits", f"commits-{n}-")
-        flag = index["pull_requests"][str(n)]["files_truncated"]
-        if flag and "files_truncated" not in flags:
-            flags.append("files_truncated")
-        dates = [c["commit"]["author"]["date"] for c in commits if (c.get("commit") or {}).get("author", {}).get("date")]
-        if dates:
-            first_commits.append(min(dates))
-        prs.append({"number": n, "url": detail.get("html_url"), "merged_at": merged[n]["merged_at"],
-                    "link_channel": linked[n], "changed_paths": sorted(f["filename"] for f in files)})
-        for kind, prefix in (("pull_detail", f"pull-{n}.json"), ("pull_files", f"files-{n}-"), ("pull_commits", f"commits-{n}-")):
-            sources += [{"kind": kind, "locator": loc, "content_hash": h} for loc, h in page_hashes(folder, kind, prefix)]
-    sources.insert(0, {"kind": "claim_comment", "locator": comment_locator,
-                       "content_hash": page_hashes(folder, "comments", f"comments-{number}-")[0][1]})
-    sources.insert(0, {"kind": "issue", "locator": f"issues/issues-p*.json#{number}",
-                       "content_hash": hashlib.sha256(json.dumps(issue, sort_keys=True).encode()).hexdigest()})
-    events = {"claim_comment": first["created_at"]}
-    if first_commits:
-        events["first_commit_of_linked_pull_request"] = min(first_commits)
-    start_kind = min(events, key=lambda k: (events[k], START_ORDER.index(k)))
-    start_at = events[start_kind]
-    if start_at < first["created_at"]:
-        flags.append("pre-claim")
-    if start_kind == "first_commit_of_linked_pull_request":
-        flags.append("start=first-commit")
-    if not prs:
-        flags.append("close-only")
-        end_at, end_kind = issue["closed_at"], "close"
-    elif shared:
-        flags.append("ambiguous-link")
-        end_at, end_kind = None, "ambiguous-link"
-    else:
-        end_at, end_kind = max(p["merged_at"] for p in prs), "last-linked-pr-merge"
-    if end_at is not None and end_at < start_at:
-        reject(ledger, repo, number, "rejected", "negative-duration",
-               f"end {end_at} is before start {start_at}", comment_locator, policy)
-        return None
-    if hours is not None and hours > hours_between(first["created_at"], issue["closed_at"]):
-        flags.append("estimate-exceeds-wallclock")
-    field_complexity = complexity_field(issue)
-    if field_complexity is not None:
-        flags.append("complexity-field-at-acquisition")  # the field's value when read, not a history
-        if any(e.get("event") == "issue_field_changed" for e in timeline):
-            flags.append("complexity-field-changed")
-    summary = cross_check_summary(summary_dir, number, hours)
-    if summary:
-        sources.append(summary["source"])
-        if summary["differs"]:
-            flags.append("summary-differs")
-    source_text = f"claim-comment:{first['id']}" if rng is None else \
-        f"claim-comment:{first['id']} range {rng[0]}-{rng[1]} hours"
-    rec = {
-        "schema_version": SCHEMA_VERSION, "record_key": key, "repo": repo, "issue_number": number,
-        "issue_url": issue.get("html_url"), "completion_reason": issue.get("state_reason") or "unspecified",
-        "issue_type": (issue.get("type") or {}).get("name"), "create_time_complexity": field_complexity,
-        "claim_complexity": complexity, "claim_estimate_hours": hours, "claim_estimate_source": source_text,
-        "claim_created_at": first["created_at"], "claim_updated_at": first["updated_at"],
-        "claimant_kind": ((first.get("user") or {}).get("type") or "unknown").lower(),
-        "start_at": start_at, "start_kind": start_kind, "merged_prs": prs, "closed_at": issue["closed_at"],
-        "end_at": end_at, "end_kind": end_kind,
-        "elapsed_hours": hours_between(start_at, end_at) if end_at else None,
-        "active_hours_by_threshold": None, "active_coverage": None, "event_span_hours": None,
-        "human_wait_hours_by_threshold": None, "interruption_hours_by_threshold": None,
-        "downtime_hours_by_threshold": None, "other_idle_hours_by_threshold": None, "subsystems": None,
-        "quality_flags": sorted(set(flags)), "sources": sources,
-    }
-    validate_record(rec)
-    return rec
-
-
-def complexity_field(issue):
-    """The Complexity issue field's option name (lower case) as stored with the issue, or None.
-
-    The stored value is the one read at acquisition time; it is the create-time value only when the
-    field was never changed (the record carries ``complexity-field-changed`` when it was).
-    """
-    for value in issue.get("issue_field_values") or []:
-        if value.get("issue_field_name") == "Complexity":
-            return ((value.get("single_select_option") or {}).get("name") or "").lower() or None
-    return None
-
-
-def _other_issue_numbers(pr, repo):
-    """Issue numbers the pull request names by keyword or branch (to detect a pull request shared by issues)."""
-    nums = {int(i) for t, i in _KEYWORD.findall(pr.get("body") or "") if not t or t.lower() == repo.lower()}
-    m = _BRANCH.search((pr.get("head") or {}).get("ref") or "")
-    if m:
-        nums.add(int(m.group(1)))
-    return nums
-
-
-def cross_check_summary(summary_dir, number, hours):
-    """Compare the claim estimate with .dev/issues/<N>/issue-summary.md of this checkout, when it exists."""
-    if summary_dir is None:
-        return None
-    path = Path(summary_dir) / str(number) / "issue-summary.md"
-    if not path.is_file():
-        return None
-    data = path.read_bytes()
-    m = _SUMMARY_EFFORT.search(data.decode("utf-8", "replace"))
-    differs = bool(m) and hours is not None and Decimal(m.group(1)) != hours
-    return {"differs": differs, "source": {"kind": "issue_summary_file", "locator": f".dev/issues/{number}/issue-summary.md",
-                                           "content_hash": hashlib.sha256(data).hexdigest()}}
-
-
-def validate_record(rec):
-    missing = [f for f in FIELDS if f not in rec]
-    extra = [k for k in rec if k not in FIELDS]
-    if missing or extra:
-        raise SchemaError(f"fields differ from the schema: missing {missing}, unknown {extra}")
-    if rec["schema_version"] != SCHEMA_VERSION:
-        raise SchemaError(f"unknown schema_version {rec['schema_version']!r}")
-
-
-def validate_dataset(records):
-    seen = set()
-    for rec in records:
-        validate_record(rec)
-        if rec["record_key"] in seen:
-            raise SchemaError(f"duplicate record key {rec['record_key']}")
-        seen.add(rec["record_key"])
-    return len(seen)
diff --git a/.dev/estimation/tools/test_records.py b/.dev/estimation/tools/test_records.py
deleted file mode 100644
index e9a97f9ce..000000000
--- a/.dev/estimation/tools/test_records.py
+++ /dev/null
@@ -1,304 +0,0 @@
-import json
-from decimal import Decimal
-from pathlib import Path
-
-import pytest
-
-from tools import acquire, records
-
-REPO = "IronbellyOrg/IronClaude"
-POLICY = json.loads((Path(__file__).resolve().parents[1] / "policy.json").read_text())
-
-
-def claim_body(hours="8 hours", complexity="medium"):
-    return f"## Claimed\n\n- **Effort estimate:** {hours}\n- **Complexity:** {complexity}\n\n<!-- sc:issue:claim -->"
-
-
-def issue(n, created="2026-01-01T00:00:00Z", closed="2026-01-02T00:00:00Z", reason="completed", comments=1, typ="Feature"):
-    return {"number": n, "html_url": f"https://github.com/{REPO}/issues/{n}", "created_at": created,
-            "closed_at": closed, "state_reason": reason, "comments": comments, "type": {"name": typ}}
-
-
-def claim(cid, at="2026-01-01T10:00:00Z", body=None, updated=None, user="User"):
-    return {"id": cid, "created_at": at, "updated_at": updated or at, "body": body or claim_body(),
-            "user": {"type": user}}
-
-
-def pr(n, merged="2026-01-02T00:00:00Z", ref="x", body=""):
-    return {"number": n, "merged_at": merged, "head": {"ref": ref}, "body": body, "html_url": f"https://x/pull/{n}"}
-
-
-def make_raw(tmp_path, issues, comments=None, pulls=(), commits=None, files=None, timeline=None,
-             closed=None, truncated=()):
-    """Store a synthetic raw folder with acquire.Store (so pages carry their hashes)."""
-    root = tmp_path / "estimation"
-    store = acquire.Store(root, {REPO: "public"})
-    comments, commits, files, timeline = comments or {}, commits or {}, files or {}, timeline or {}
-    store.put(REPO, "issues", "issues-p001", issues)
-    for n, cs in comments.items():
-        store.put(REPO, "comments", f"comments-{n}-p001", cs)
-    store.put(REPO, "pulls", "pulls-list-p001", list(pulls))
-    for n, ev in timeline.items():
-        store.put(REPO, "timeline", f"timeline-{n}-p001", ev)
-    expanded = {}
-    for p in pulls:
-        n = p["number"]
-        store.put(REPO, "pull_detail", f"pull-{n}", {"number": n, "html_url": p["html_url"]})
-        store.put(REPO, "pull_files", f"files-{n}-p001", [{"filename": f} for f in files.get(n, ["a.py"])])
-        store.put(REPO, "pull_commits", f"commits-{n}-p001",
-                  [{"sha": "s", "commit": {"author": {"date": d}, "committer": {"date": d}}}
-                   for d in commits.get(n, ["2026-01-01T12:00:00Z"])])
-        expanded[str(n)] = {"files_truncated": n in truncated}
-    claimed = {str(n): [c["id"] for c in cs if "sc:issue:claim" in c["body"]]
-               for n, cs in comments.items() if any("sc:issue:claim" in c["body"] for c in cs)}
-    index = {"closed_issues": closed or sorted(i["number"] for i in issues), "claimed_issues": claimed,
-             "pull_requests": expanded}
-    store.put(REPO, "index", "index", index)
-    return store.folder(REPO)
-
-
-def run(folder, listed, **kw):
-    return records.build(REPO, folder, listed, POLICY, **kw)
-
-
-def simple(tmp_path, **kw):
-    """Issue 1: claimed 10:00, one merged PR (#10, branch issue-1), merged and closed on 2026-01-02."""
-    return make_raw(tmp_path, [issue(1)], comments={1: [claim(11)]}, pulls=[pr(10, ref="me/issue-1-x")], **kw)
-
-
-def test_start_is_the_earliest_event_and_a_tie_names_the_listed_first(tmp_path):
-    folder = simple(tmp_path, commits={10: ["2026-01-01T10:00:00Z"]})  # first commit == claim time
-    rec = run(folder, [1])["records"][0]
-    assert rec["start_kind"] == "claim_comment" and rec["start_at"] == "2026-01-01T10:00:00Z"
-    assert "pre-claim" not in rec["quality_flags"]
-
-
-def test_pre_claim_and_first_commit_start_flags(tmp_path):
-    folder = simple(tmp_path, commits={10: ["2026-01-01T08:00:00Z", "2026-01-01T09:00:00Z"]})
-    rec = run(folder, [1])["records"][0]
-    assert rec["start_kind"] == "first_commit_of_linked_pull_request" and rec["start_at"] == "2026-01-01T08:00:00Z"
-    assert {"pre-claim", "start=first-commit"} <= set(rec["quality_flags"])
-    assert rec["elapsed_hours"] == Decimal("16.000000")  # 08:00 to 00:00 next day
-    assert rec["claim_created_at"] == "2026-01-01T10:00:00Z"
-
-
-def test_claim_comment_with_a_changed_updated_at_is_flagged(tmp_path):
-    folder = make_raw(tmp_path, [issue(1)], comments={1: [claim(11, updated="2026-01-01T11:00:00Z")]})
-    rec = run(folder, [1])["records"][0]
-    assert "claim-comment-edited" in rec["quality_flags"] and rec["claim_updated_at"] == "2026-01-01T11:00:00Z"
-
-
-def test_three_link_channels(tmp_path):
-    issues = [issue(1), issue(2), issue(3, closed="2026-01-03T00:00:00Z")]
-    comments = {n: [claim(10 + n)] for n in (1, 2, 3)}
-    pulls = [pr(20, ref="issue-1"),                                   # branch
-             pr(21, body="This PR fixes #2 and more"),                # closing keyword
-             pr(22, merged="2026-01-02T23:59:30Z", ref="plain"),      # closing reference: 30 s before the close
-             pr(23, ref="unrelated", body="mentions #3 only")]        # no channel
-    timeline = {3: [{"event": "cross-referenced", "source": {"issue": {"number": 22, "pull_request": {}}}}]}
-    out = run(make_raw(tmp_path, issues, comments, pulls, timeline=timeline), [1, 2, 3])["records"]
-    by = {r["issue_number"]: r["merged_prs"] for r in out}
-    assert [(p["number"], p["link_channel"]) for p in by[1]] == [(20, ["branch"])]
-    assert [(p["number"], p["link_channel"]) for p in by[2]] == [(21, ["closing_keyword"])]
-    assert [(p["number"], p["link_channel"]) for p in by[3]] == [(22, ["closing_reference"])]
-
-
-def test_closing_reference_needs_the_timeline_and_the_close_time(tmp_path):
-    pulls = [pr(22, merged="2026-01-01T20:00:00Z", ref="plain")]  # merged 4 h before the close
-    timeline = {1: [{"event": "cross-referenced", "source": {"issue": {"number": 22, "pull_request": {}}}}]}
-    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls, timeline=timeline), [1])["records"][0]
-    assert rec["merged_prs"] == [] and "close-only" in rec["quality_flags"]
-
-
-def test_close_only_issue_is_its_own_population(tmp_path):
-    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}), [1])["records"][0]
-    assert rec["end_kind"] == "close" and rec["end_at"] == rec["closed_at"] and "close-only" in rec["quality_flags"]
-    assert rec["elapsed_hours"] == Decimal("14.000000")
-
-
-def test_end_is_the_last_linked_merge_and_paths_are_kept(tmp_path):
-    pulls = [pr(10, merged="2026-01-01T20:00:00Z", ref="issue-1"), pr(11, merged="2026-01-01T22:00:00Z", ref="issue-1-b")]
-    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls, files={10: ["b.py", "a.py"]}), [1])["records"][0]
-    assert rec["end_at"] == "2026-01-01T22:00:00Z" and rec["end_kind"] == "last-linked-pr-merge"
-    assert rec["merged_prs"][0]["changed_paths"] == ["a.py", "b.py"]
-    assert rec["elapsed_hours"] == Decimal("12.000000")
-
-
-def test_ambiguous_link_gives_a_null_authoritative_end(tmp_path):
-    issues = [issue(1), issue(2)]
-    pulls = [pr(10, ref="issue-1", body="Closes #1 and closes #2")]  # one pull request closes two issues
-    out = run(make_raw(tmp_path, issues, {1: [claim(11)], 2: [claim(12)]}, pulls), [1, 2])["records"]
-    assert all(r["end_at"] is None and r["end_kind"] == "ambiguous-link" and r["elapsed_hours"] is None for r in out)
-    assert all("ambiguous-link" in r["quality_flags"] for r in out)
-
-
-def test_estimate_longer_than_the_claim_to_close_wall_clock_is_flagged(tmp_path):
-    body = claim_body("40 hours")  # claim 10:00, close next day 00:00 = 14 h
-    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11, body=body)]}), [1])["records"][0]
-    assert "estimate-exceeds-wallclock" in rec["quality_flags"] and rec["claim_estimate_hours"] == Decimal("40")
-
-
-def test_claim_without_parseable_hours_is_rejected_with_a_reason_not_dropped(tmp_path):
-    comments = {1: [claim(11, body=claim_body("a few days"))]}
-    out = run(make_raw(tmp_path, [issue(1)], comments), [1])
-    assert out["records"] == []
-    assert [(e["kind"], e["reason"], e["record_key"]) for e in out["ledger"]] == \
-        [("rejected", "claim-estimate-unparseable", f"{REPO}#1".lower())]
-    assert "comments/comments-1-p*.json#11" == out["ledger"][0]["locator"]
-
-
-def test_an_estimate_range_is_kept_with_a_flag_and_no_single_hours_value(tmp_path):
-    comments = {1: [claim(11, body=claim_body("3-5 hours (research)"))]}
-    rec = run(make_raw(tmp_path, [issue(1)], comments), [1])["records"][0]
-    assert rec["claim_estimate_hours"] is None and "estimate-range" in rec["quality_flags"]
-    assert rec["claim_estimate_source"].endswith("range 3-5 hours")
-
-
-def test_exclusions_each_get_one_policy_reason_and_the_sum_holds(tmp_path):
-    issues = [issue(1), issue(2, reason="not_planned"), issue(3, reason="duplicate"), issue(4)]
-    comments = {1: [claim(11)], 4: [{"id": 14, "created_at": "2026-01-01T01:00:00Z", "updated_at": "x",
-                                     "body": "plain", "user": {"type": "User"}}]}
-    out = run(make_raw(tmp_path, issues, comments), [1])
-    assert len(out["records"]) + len(out["ledger"]) == 4 == out["report"]["closed_issues"]
-    assert sorted((e["reason"]) for e in out["ledger"]) == ["duplicate", "no-claim-comment", "not-planned"]
-    assert all(e["reason"] in POLICY["exclusion_reasons"] for e in out["ledger"])
-    assert {e["record_key"] for e in out["ledger"]} == {f"{REPO}#{n}".lower() for n in (2, 3, 4)}
-
-
-def test_re_claim_and_multiple_assignees_are_flagged_not_dropped(tmp_path):
-    comments = {1: [claim(11), claim(12, at="2026-01-01T12:00:00Z")]}
-    timeline = {1: [{"event": "assigned", "assignee": {"login": "a"}}, {"event": "assigned", "assignee": {"login": "b"}}]}
-    rec = run(make_raw(tmp_path, [issue(1)], comments, timeline=timeline), [1])["records"][0]
-    assert {"re-claim", "multiple-assignees"} <= set(rec["quality_flags"])
-    assert rec["claim_created_at"] == "2026-01-01T10:00:00Z"  # the first claim comment
-
-
-def test_files_truncated_pull_request_flags_the_record(tmp_path):
-    rec = run(simple(tmp_path, truncated=(10,)), [1])["records"][0]
-    assert "files_truncated" in rec["quality_flags"]
-
-
-def test_summary_file_cross_check(tmp_path):
-    summaries = tmp_path / "issues"
-    (summaries / "1").mkdir(parents=True)
-    (summaries / "1" / "issue-summary.md").write_text("- Effort estimate: 6 hours\n")
-    rec = run(simple(tmp_path), [1], summary_dir=summaries)["records"][0]
-    assert "summary-differs" in rec["quality_flags"]  # the claim comment says 8
-    assert [s["kind"] for s in rec["sources"]][-1] == "issue_summary_file"
-    (summaries / "1" / "issue-summary.md").write_text("- Effort estimate: 8 hours\n")
-    assert "summary-differs" not in run(simple(tmp_path / "again"), [1], summary_dir=summaries)["records"][0]["quality_flags"]
-
-
-def test_every_source_carries_a_content_hash(tmp_path):
-    rec = run(simple(tmp_path), [1])["records"][0]
-    assert rec["sources"] and all(len(s["content_hash"]) == 64 for s in rec["sources"])
-
-
-# ---- population guard ----
-
-def test_guard_fails_on_an_empty_population(tmp_path):
-    with pytest.raises(records.PopulationGuardError):
-        run(make_raw(tmp_path, [], {}, closed=[]), [])
-
-
-def test_guard_fails_on_a_listed_number_that_was_not_acquired_even_if_another_claim_was_acquired_unlisted(tmp_path):
-    folder = make_raw(tmp_path, [issue(1), issue(2)], {1: [claim(11)], 2: [claim(12)]})
-    with pytest.raises(records.PopulationGuardError, match="not acquired"):
-        run(folder, [1, 99])  # 99 is listed but absent; 2 is acquired but unlisted
-
-
-def test_an_acquired_claimed_issue_missing_from_the_list_is_reported_not_an_error(tmp_path):
-    folder = make_raw(tmp_path, [issue(1), issue(2)], {1: [claim(11)], 2: [claim(12)]})
-    out = run(folder, [1])
-    assert out["report"]["claimed_acquired_not_listed"] == [2] and len(out["records"]) == 2
-
-
-def test_missing_list_is_a_named_error(tmp_path):
-    with pytest.raises(records.PopulationGuardError, match="missing"):
-        run(simple(tmp_path), None)
-
-
-def test_list_is_read_from_survey_json_for_public_and_survey_local_json_for_non_public(tmp_path):
-    public = tmp_path / "survey.json"
-    local = tmp_path / "survey-local.json"
-    public.write_text(json.dumps({"repositories": [{"repository": REPO, "claim_issue_numbers": [1, 2]}]}))
-    local.write_text(json.dumps({"repositories": [{"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}]}))
-    assert records.read_survey_numbers(REPO, "public", public, local) == [1, 2]
-    assert records.read_survey_numbers("IronbellyOrg/priv", "non_public", public, local) == [9]
-    with pytest.raises(records.PopulationGuardError, match="no claimed-issue list"):
-        records.read_survey_numbers("IronbellyOrg/other", "non_public", public, local)
-    with pytest.raises(records.PopulationGuardError, match="survey file missing"):
-        records.read_survey_numbers(REPO, "public", tmp_path / "none.json", local)
-
-
-# ---- schema ----
-
-def good(tmp_path):
-    return run(simple(tmp_path), [1])["records"][0]
-
-
-def test_schema_accepts_a_built_record_with_every_field_in_order(tmp_path):
-    rec = good(tmp_path)
-    assert tuple(rec) == records.FIELDS
-    assert records.validate_dataset([rec]) == 1
-
-
-def test_schema_fails_on_a_missing_field(tmp_path):
-    rec = good(tmp_path)
-    del rec["start_kind"]
-    with pytest.raises(records.SchemaError, match="missing"):
-        records.validate_record(rec)
-
-
-def test_schema_fails_on_an_unknown_field_and_an_unknown_version(tmp_path):
-    rec = good(tmp_path)
-    with pytest.raises(records.SchemaError, match="unknown"):
-        records.validate_record({**rec, "extra": 1})
-    with pytest.raises(records.SchemaError, match="schema_version"):
-        records.validate_record({**rec, "schema_version": "2"})
-
-
-def test_schema_fails_on_a_duplicate_record_key(tmp_path):
-    rec = good(tmp_path)
-    with pytest.raises(records.SchemaError, match="duplicate"):
-        records.validate_dataset([rec, dict(rec)])
-
-
-def test_a_reason_outside_policy_is_refused():
-    with pytest.raises(records.RecordsError):
-        records.reject([], REPO, 1, "excluded", "made-up-reason", "x", "y", POLICY)
-
-
-# ---- create-time complexity field ----
-
-def with_field(i, name="Medium"):
-    return {**i, "issue_field_values": [{"issue_field_name": "Priority", "single_select_option": {"name": "High"}},
-                                        {"issue_field_name": "Complexity", "single_select_option": {"name": name}}]}
-
-
-def test_create_time_complexity_is_the_stored_field_value_with_a_flag(tmp_path):
-    folder = make_raw(tmp_path, [with_field(issue(1))], {1: [claim(11)]})
-    rec = run(folder, [1])["records"][0]
-    assert rec["create_time_complexity"] == "medium"
-    assert "complexity-field-at-acquisition" in rec["quality_flags"]
-    assert "complexity-field-changed" not in rec["quality_flags"]
-
-
-def test_a_changed_complexity_field_is_flagged(tmp_path):
-    timeline = {1: [{"event": "issue_field_changed"}]}
-    rec = run(make_raw(tmp_path, [with_field(issue(1), "Complex")], {1: [claim(11)]}, timeline=timeline), [1])["records"][0]
-    assert rec["create_time_complexity"] == "complex" and "complexity-field-changed" in rec["quality_flags"]
-
-
-def test_no_complexity_field_leaves_it_null_without_a_flag(tmp_path):
-    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}), [1])["records"][0]
-    assert rec["create_time_complexity"] is None
-    assert not [f for f in rec["quality_flags"] if f.startswith("complexity-field")]
-
-
-def test_source_pages_of_a_pull_request_are_not_mixed_with_one_that_shares_its_number_prefix(tmp_path):
-    pulls = [pr(9, ref="issue-1"), pr(90, ref="unrelated")]
-    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls), [1])["records"][0]
-    detail = [s["locator"] for s in rec["sources"] if s["kind"] == "pull_detail"]
-    assert detail == ["pull_detail/pull-9.json"]
-    assert [p["number"] for p in rec["merged_prs"]] == [9]
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.py b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.py
deleted file mode 100644
index 37177bbec..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.py
+++ /dev/null
@@ -1,15 +0,0 @@
-import json, sys, collections
-from pathlib import Path
-sys.path.insert(0, ".dev/estimation")
-from tools import records
-policy = json.loads(Path(".dev/estimation/policy.json").read_text())
-E = Path(".dev/estimation")
-for repo, folder, listfile in (("IronbellyOrg/IronClaude", E/"dataset/pending/raw/IronbellyOrg__IronClaude", E/"dataset/pending/survey.json"),
-                               ("<non-public repository>", E/"local/pending/raw/<non-public repository>", E/"local/pending/survey-local.json"),
-                               ("<non-public repository>", E/"local/pending/raw/<non-public repository>", E/"local/pending/survey-local.json")):
-    survey = json.loads(listfile.read_text())
-    nums = [r for r in survey["repositories"] if r["repository"] == repo][0].get("claim_issue_numbers")
-    out = records.build(repo, folder, nums, policy, summary_dir=".dev/issues" if repo.endswith("IronClaude") else None)
-    flags = collections.Counter(f for r in out["records"] for f in r["quality_flags"])
-    reasons = collections.Counter((e["kind"], e["reason"]) for e in out["ledger"])
-    print(repo, out["report"], dict(flags), dict(reasons), collections.Counter(r["end_kind"] for r in out["records"]))
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.txt b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.txt
deleted file mode 100644
index e35deee5f..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-live-check.txt
+++ /dev/null
@@ -1,3 +0,0 @@
-IronbellyOrg/IronClaude {'repository': 'IronbellyOrg/IronClaude', 'closed_issues': 198, 'included': 55, 'excluded': 143, 'claimed_acquired_not_listed': []} {'complexity-field-at-acquisition': 33, 'estimate-exceeds-wallclock': 29, 'multiple-assignees': 3, 'claim-comment-edited': 1, 'close-only': 5, 'ambiguous-link': 2, 'pre-claim': 3, 'start=first-commit': 3, 're-claim': 1, 'complexity-field-changed': 4} {('excluded', 'no-claim-comment'): 61, ('excluded', 'not-planned'): 81, ('excluded', 'duplicate'): 1} Counter({'last-linked-pr-merge': 48, 'close': 5, 'ambiguous-link': 2})
-<non-public repository> {'repository': '<non-public repository>', 'closed_issues': 92, 'included': 7, 'excluded': 85, 'claimed_acquired_not_listed': []} {'estimate-exceeds-wallclock': 1, 'ambiguous-link': 1, 'complexity-field-at-acquisition': 2} {('excluded', 'no-claim-comment'): 78, ('excluded', 'not-planned'): 6, ('excluded', 'duplicate'): 1} Counter({'last-linked-pr-merge': 6, 'ambiguous-link': 1})
-<non-public repository> {'repository': '<non-public repository>', 'closed_issues': 1, 'included': 0, 'excluded': 1, 'claimed_acquired_not_listed': []} {} {('excluded', 'not-planned'): 1} Counter()
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-test.log
deleted file mode 100644
index f988d2df6..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t5-test.log
+++ /dev/null
@@ -1,16 +0,0 @@
-============================= test session starts ==============================
-platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
-SuperClaude: 6.1.0
-rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
-configfile: pyproject.toml
-plugins: anyio-4.16.0, superclaude-6.1.0
-collected 115 items
-
-.dev/estimation/tools/test_acquire.py ......................             [ 19%]
-.dev/estimation/tools/test_gh_calls.py ..........................        [ 41%]
-.dev/estimation/tools/test_records.py ..............................     [ 67%]
-.dev/estimation/tools/test_survey.py ...........                         [ 77%]
-.dev/estimation/tools/test_visibility.py ..........................      [100%]
-
-============================= 115 passed in 1.10s ==============================
-All checks passed!

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/estimation/tools/records.py:275 anchor="the create-time Complexity field and the claim-time complexity" chk=n,n,n,y family=create-time-complexity fix=fill create_time_complexity from the stored issue_field_values Complexity entry and flag that it is the value at acquisition time first=A1 origin=new: create_time_complexity is always null although stored issues carry the Complexity field
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/estimation/tools/records.py:266 anchor="the create-time Complexity field and the claim-time complexity" chk=n,n,n,y family=create-time-complexity fix=read the issue_field_added times in the stored timeline; when no issue_field_added event falls within a short window of the issue's created_at, set create_time_complexity to null or add a flag such as complexity-field-set-after-create, and add a test for it covers="the create-time Complexity field" first=A2 origin=fix-induced: in 7 of the 33 records with a field value (#289, #290, #352, #393, #571, #676, #698) the stored timeline shows the Complexity field was first set days or weeks after the issue was created (for #289 created 2026-10-23T18:05:26Z, issue_field_added only at 2026-11-23T23:40:24Z, timeline-289-p001.json:1573), yet the record reports create_time_complexity "medium"; the complexity-field-changed check also fires for other fields (the events do not name the field) and misses remove then add (#517)

Saved-probe re-check hit locations (may be empty): probe-1-1 create-time-complexity (re-run):
tools/records.py:36:    "create_time_complexity", "claim_complexity", "claim_estimate_hours", "claim_estimate_source",
tools/records.py:267:    field_complexity, field_flag = create_time_complexity(issue, timeline)
tools/records.py:280:        "issue_type": (issue.get("type") or {}).get("name"), "create_time_complexity": field_complexity,
tools/records.py:296:def create_time_complexity(issue, timeline):
tools/records.py:300:    the create-time value only when every current issue field has an ``issue_field_added`` event within
tools/records.py:304:    values = issue.get("issue_field_values") or []
tools/records.py:306:                   if v.get("issue_field_name") == "Complexity"), None)
tools/records.py:309:    events = [e for e in timeline if str(e.get("event", "")).startswith("issue_field_")]
tools/records.py:312:        e["event"] == "issue_field_added" and 0 <= (ts(e["created_at"]) - created).total_seconds()
tools/test_records.py:278:    values = [{"issue_field_name": f, "single_select_option": {"name": "High"}} for f in extra_fields]
tools/test_records.py:279:    values.append({"issue_field_name": "Complexity", "single_select_option": {"name": name}})
tools/test_records.py:280:    return {**i, "issue_field_values": values}
tools/test_records.py:283:def field_event(kind="issue_field_added", at="2026-01-01T00:00:05Z"):
tools/test_records.py:292:def test_field_values_added_within_a_minute_of_creation_are_the_create_time_value(tmp_path):
tools/test_records.py:294:    assert rec["create_time_complexity"] == "medium" and FLAG not in rec["quality_flags"]
tools/test_records.py:297:def test_a_field_first_set_a_month_later_is_not_a_create_time_value(tmp_path):  # the issue 289 shape
tools/test_records.py:299:    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
tools/test_records.py:304:    for later in (field_event("issue_field_changed", "2026-01-05T00:00:00Z"),
tools/test_records.py:305:                  field_event("issue_field_removed", "2026-01-05T00:00:00Z"),
tools/test_records.py:306:                  field_event("issue_field_added", "2026-01-05T00:00:01Z")):
tools/test_records.py:309:        assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"], later
tools/test_records.py:313:    rec = field_record(tmp_path, [field_event(at="2026-01-01T00:00:02Z"), field_event("issue_field_changed")])
tools/test_records.py:314:    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
tools/test_records.py:319:    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
tools/test_records.py:324:    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
tools/test_records.py:327:def test_an_event_before_creation_is_not_a_create_time_event(tmp_path):
tools/test_records.py:329:    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]
tools/test_records.py:332:def test_no_complexity_field_leaves_it_null_without_a_flag(tmp_path):
tools/test_records.py:334:    assert rec["create_time_complexity"] is None
tools/test_records.py:345:    assert records.create_time_complexity(issue_289, timeline) == (None, FLAG)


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
