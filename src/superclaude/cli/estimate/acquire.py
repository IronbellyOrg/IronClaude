"""Acquire raw issue, comment, pull request, commit and edit-history data (read only).

For each in-scope repository of ``survey.json`` this stores every response page
under ``raw/<owner>__<repo>/`` of the pending folder the visibility gate routes it
to (public: ``dataset/pending/``, otherwise ``local/pending/``). Run from the
repository root: ``uv run python .dev/estimation/tools/acquire.py``.

What is stored, and what is left out (recorded in ``index.json`` as ``reduced_fields``):

- The closed issue list, every comment of every closed issue, the closed pull request
  list, and for every merged pull request its detail, full changed-file list and commit
  list. Calls are paced against the hourly limit (``ensure_budget``).
- Fields no later task reads are dropped to keep the committed data small: the diff
  text and URLs of each changed file, and everything of a commit and a pull request
  except the listed fields (``REDUCED``).
- In the timeline of a public repository, a cross reference that comes from another
  repository is stored in full only when that repository is public; otherwise it is
  redacted, so private titles and bodies never reach a committed path.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import time
from pathlib import Path

from superclaude.cli.estimate import visibility
from superclaude.cli.estimate.survey import (
    Gh,
    SurveyError,
    _run_gh,
    retry_bound,
    scope_of,
)

MARKER = "sc:issue:claim"
PER_PAGE = 100
MAX_PAGES = 200
RAW_LIMIT = 1_000_000  # bytes; stored pages stay under 1000 KB
FILES_CAP = 3000  # the pulls/<n>/files endpoint returns at most this many files
BUDGET_CHECK_EVERY = 100  # calls between rate-limit checks
BUDGET_FLOOR = 200  # wait for the reset when fewer core calls than this remain


def visibility_owner():
    return "IronbellyOrg"


def _pr_fields(p):
    keep = {
        k: p.get(k)
        for k in (
            "number",
            "html_url",
            "title",
            "state",
            "merged",
            "merged_at",
            "created_at",
            "closed_at",
            "body",
            "changed_files",
            "commits",
            "additions",
            "deletions",
        )
        if k in p
    }
    for side in ("head", "base"):
        if side in p:
            keep[side] = {"ref": (p[side] or {}).get("ref")}
    return keep


def _commit_fields(c):
    commit = c.get("commit") or {}
    return {
        "sha": c.get("sha"),
        "parents": [{"sha": x.get("sha")} for x in c.get("parents", [])],
        "commit": {
            "author": {"date": (commit.get("author") or {}).get("date")},
            "committer": {"date": (commit.get("committer") or {}).get("date")},
        },
    }


def _file_fields(f):
    return {
        k: v
        for k, v in f.items()
        if k not in ("patch", "blob_url", "raw_url", "contents_url")
    }


REDUCED = {  # kind -> (function applied to every stored item, plain description for index.json)
    "pulls": (
        _pr_fields,
        "kept number, html_url, title, state, merged, merged_at, created_at, closed_at, body, "
        "head.ref, base.ref",
    ),
    "pull_detail": (
        _pr_fields,
        "kept the same fields plus changed_files, commits, additions, deletions",
    ),
    "pull_files": (_file_fields, "dropped patch, blob_url, raw_url, contents_url"),
    "pull_commits": (
        _commit_fields,
        "kept sha, parents[].sha, commit.author.date, commit.committer.date",
    ),
}

_BRANCH = re.compile(r"(?:^|[/_-])issue-(\d+)(?!\d)")
_KEYWORD = re.compile(
    r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\b:?\s+(?:([\w.-]+/[\w.-]+))?#(\d+)",
    re.I,
)


class AcquireError(Exception):
    """Base class of named acquisition stops."""


class TruncatedEnumeration(AcquireError):
    """A paginated list came back shorter than the count GitHub declares for it."""


class RetriesExhausted(AcquireError):
    """A call kept failing after the retry bound of policy.json."""


def page_text(obj):
    """Deterministic page text: sorted keys, one final newline, no trailing spaces."""
    text = json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
    if any(line.endswith((" ", "\t")) for line in text.split("\n")):
        raise AcquireError("page would hold trailing whitespace")
    return text


def split_items(items, limit):
    """Split a list into chunks whose page text stays at or under ``limit`` bytes."""
    if len(page_text(items).encode("utf-8")) <= limit or len(items) <= 1:
        if len(page_text(items).encode("utf-8")) > limit:
            raise AcquireError("a single item is larger than the page limit")
        return [items]
    mid = len(items) // 2
    return split_items(items[:mid], limit) + split_items(items[mid:], limit)


class Store:
    """Writes raw pages through the visibility router and counts files and items per repository."""

    def __init__(self, root, vis_by_repo):
        self.root, self.vis = Path(root), vis_by_repo
        self.files, self.items, self.queries = {}, {}, {}

    def folder(self, repo):
        return (
            visibility.pending_root(self.vis[repo], self.root)
            / "raw"
            / repo.replace("/", "__")
        )

    def reset(self, repo):
        """Remove this repository's earlier raw pages so a rerun cannot leave stale split pages."""
        target = self.folder(repo)
        expected = visibility.pending_root(self.vis[repo], self.root) / "raw"
        if target.parent != expected:
            raise AcquireError(f"refusing to clear {target}")
        shutil.rmtree(target, ignore_errors=True)

    def put(self, repo, kind, name, data):
        base = self.folder(repo) / kind
        chunks = split_items(data, RAW_LIMIT) if isinstance(data, list) else [data]
        for i, chunk in enumerate(chunks, 1):
            suffix = f"-s{i:02d}" if len(chunks) > 1 else ""
            text = page_text(chunk)
            if len(text.encode("utf-8")) > RAW_LIMIT:
                raise AcquireError(f"page {name} is over the size limit")
            path = base / f"{name}{suffix}.json"
            visibility.write_record(self.vis[repo], path, text, self.root)
            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
            visibility.write_record(
                self.vis[repo],
                path.with_name(path.name + ".sha256"),
                digest + "\n",
                self.root,
            )
        n = len(data) if isinstance(data, list) else 1
        self.files.setdefault(repo, {})[kind] = self.files.get(repo, {}).get(
            kind, 0
        ) + len(chunks)
        self.items.setdefault(repo, {})[kind] = (
            self.items.get(repo, {}).get(kind, 0) + n
        )
        return len(chunks)

    def note_query(self, repo, kind, args):
        text = " ".join(args)
        text = text.replace(repo, "<repo>")
        text = re.sub(r"/(\d+)(?=/|$| )", "/<n>", text)
        text = re.sub(r"(?<!per_)page=\d+", "page=<p>", text)
        text = re.sub(r'(node\(id: ")[^"]+', r"\1<id>", text)
        text = re.sub(r'(after: ")[^"]+', r"\1<cursor>", text)
        self.queries.setdefault(repo, {}).setdefault(kind, [])
        if text not in self.queries[repo][kind]:
            self.queries[repo][kind].append(text)


class Acquirer:
    def __init__(self, gh, store, classify=None, sleeper=time.sleep, clock=time.time):
        self.gh, self.store, self.sleeper, self.clock = gh, store, sleeper, clock
        self._classify, self._seen, self.calls, self.waited, self.repo = (
            classify,
            {},
            0,
            0,
            None,
        )

    def call(self, args):
        self.calls += 1
        if self.calls % BUDGET_CHECK_EVERY == 0 and self.repo:
            self.ensure_budget(self.repo)
        try:
            return self.gh.json(args)
        except SurveyError as exc:
            raise RetriesExhausted(f"{' '.join(args[:3])}: {exc}") from exc

    def ensure_budget(self, repo):
        """Wait for the hourly reset when the remaining core calls fall below BUDGET_FLOOR.

        Reads the rate-limit headers of one repository call (``--include``), so the call
        still names its repository.
        """
        rc, out = self.gh.runner(
            ["gh", "api", f"repos/{repo}", "--method", "GET", "--include"]
        )
        remaining = re.search(
            r"^x-ratelimit-remaining:\s*(\d+)", out or "", re.I | re.M
        )
        reset = re.search(r"^x-ratelimit-reset:\s*(\d+)", out or "", re.I | re.M)
        if rc == 0 and remaining and reset and int(remaining.group(1)) < BUDGET_FLOOR:
            pause = max(int(reset.group(1)) - self.clock(), 0) + 5
            self.waited += pause
            self.sleeper(pause)

    def other_is_public(self, full_name):
        if full_name not in self._seen:
            # Only IronbellyOrg repositories are ever queried; any other origin counts as not shown to be public.
            ours = bool(full_name) and full_name.startswith(visibility_owner() + "/")
            self._seen[full_name] = (
                ours and self._classify(full_name) == visibility.PUBLIC
            )
        return self._seen[full_name]

    def sanitize_timeline(self, repo, events):
        """In a public repository, keep a cross reference from another repository only if that one is public."""
        if self.store.vis[repo] != visibility.PUBLIC:
            return events
        out = []
        for e in events:
            issue = (e.get("source") or {}).get("issue")
            if e.get("event") == "cross-referenced" and issue is not None:
                repository = issue.get("repository") or {}
                origin = (
                    repository.get("full_name")
                    or (issue.get("repository_url") or "").split("/repos/")[-1]
                )
                if origin.lower() != repo.lower() and not self.other_is_public(origin):
                    e = {
                        "event": e["event"],
                        "created_at": e.get("created_at"),
                        "id": e.get("id"),
                        "source": {
                            "redacted": "cross reference from a non-public repository"
                        },
                    }
            out.append(e)
        return out

    def paged(self, repo, path, kind, name, extra=()):
        items, page = [], 1
        while True:
            args = [
                "gh",
                "api",
                path,
                "--method",
                "GET",
                "-f",
                f"per_page={PER_PAGE}",
                "-f",
                f"page={page}",
                *extra,
            ]
            self.store.note_query(repo, kind, args)
            data = self.call(args)
            if not isinstance(data, list):
                raise AcquireError(f"{path}: expected a list")
            kept = self.shape(repo, kind, data)
            self.store.put(repo, kind, f"{name}-p{page:03d}", kept)
            items.extend(kept)
            if len(data) < PER_PAGE:
                return items
            page += 1
            if page > MAX_PAGES:
                raise TruncatedEnumeration(f"{path}: more than {MAX_PAGES} pages")

    def shape(self, repo, kind, data):
        if kind == "timeline":
            return self.sanitize_timeline(repo, data)
        if kind in REDUCED:
            return [REDUCED[kind][0](item) for item in data]
        return data

    def graphql(self, repo, kind, name, query):
        args = ["gh", "api", "graphql", "-f", f"query={query}"]
        self.store.note_query(repo, kind, args)
        data = self.call(args)
        if data.get("errors"):
            raise AcquireError(
                f"GraphQL errors for {name}: {str(data['errors'])[:200]}"
            )
        self.store.put(repo, kind, name, data)
        return data

    def acquire_repository(self, repo):
        owner, name = repo.split("/")
        self.repo = repo
        self.store.reset(repo)
        closed_all = self.paged(
            repo, f"repos/{repo}/issues", "issues", "issues", ("-f", "state=closed")
        )
        issues = [i for i in closed_all if "pull_request" not in i]
        claimed, claim_comments = {}, {}
        for issue in issues:
            n = issue["number"]
            comments = []
            if issue.get("comments", 0):
                comments = self.paged(
                    repo,
                    f"repos/{repo}/issues/{n}/comments",
                    "comments",
                    f"comments-{n}",
                )
            if len(comments) != issue.get("comments", 0):
                raise TruncatedEnumeration(
                    f"{repo}#{n}: {len(comments)} comments acquired, {issue.get('comments')} declared"
                )
            hits = [c for c in comments if MARKER in (c.get("body") or "")]
            if hits:
                claimed[n] = [c["id"] for c in hits]
                claim_comments[n] = hits
        pulls = self.paged(
            repo, f"repos/{repo}/pulls", "pulls", "pulls-list", ("-f", "state=closed")
        )
        merged = {p["number"]: p for p in pulls if p.get("merged_at")}
        timeline_prs = {}
        for n in sorted(claimed):
            events = self.paged(
                repo, f"repos/{repo}/issues/{n}/timeline", "timeline", f"timeline-{n}"
            )
            timeline_prs[n] = {
                e["source"]["issue"]["number"]
                for e in events
                if e.get("event") == "cross-referenced"
                and "pull_request" in e.get("source", {}).get("issue", {})
                and is_local_issue(e["source"]["issue"], repo)
            }
        candidates = link_candidates(repo, sorted(claimed), merged, timeline_prs)
        details = {pr: self.acquire_pull_request(repo, pr) for pr in sorted(merged)}
        for n in sorted(claim_comments):
            for comment in claim_comments[n]:
                self.acquire_edits(repo, owner, name, comment)
        index = {
            "repository": repo,
            "closed_issues": sorted(i["number"] for i in issues),
            "claimed_issues": {
                str(n): sorted(ids) for n, ids in sorted(claimed.items())
            },
            "candidates": {str(n): prs for n, prs in sorted(candidates.items())},
            "merged_pull_requests_listed": len(merged),
            "reduced_fields": {k: v[1] for k, v in REDUCED.items()},
            "pull_requests": {str(n): d for n, d in sorted(details.items())},
        }
        self.store.put(repo, "index", "index", index)
        derived = self.store.items.setdefault(repo, {})
        derived["closed_issues"] = len(issues)
        derived["claimed_issues"] = len(claimed)
        derived["claim_comments"] = sum(len(v) for v in claim_comments.values())
        derived["merged_pull_requests"] = len(merged)
        derived["pull_requests_expanded"] = len(details)
        derived["files_truncated"] = sum(
            1 for d in details.values() if d["files_truncated"]
        )
        return index

    def acquire_pull_request(self, repo, number):
        detail_args = ["gh", "api", f"repos/{repo}/pulls/{number}", "--method", "GET"]
        self.store.note_query(repo, "pull_detail", detail_args)
        detail = self.call(detail_args)
        self.store.put(repo, "pull_detail", f"pull-{number}", _pr_fields(detail))
        files = self.paged(
            repo, f"repos/{repo}/pulls/{number}/files", "pull_files", f"files-{number}"
        )
        commits = self.paged(
            repo,
            f"repos/{repo}/pulls/{number}/commits",
            "pull_commits",
            f"commits-{number}",
        )
        if len(commits) < detail.get("commits", 0):
            raise TruncatedEnumeration(
                f"{repo}#{number}: {len(commits)} commits acquired, {detail.get('commits')} declared"
            )
        declared = detail.get("changed_files", 0)
        truncated = len(files) < declared or declared >= FILES_CAP
        return {
            "changed_files": declared,
            "paths_acquired": len(files),
            "files_truncated": truncated,
            "commits_acquired": len(commits),
        }

    def acquire_edits(self, repo, owner, name, comment):
        pages, after = 0, ""
        while True:
            cursor = f', after: "{after}"' if after else ""
            query = (
                f'query {{ repository(owner: "{owner}", name: "{name}") {{ nameWithOwner }} '
                f'node(id: "{comment["node_id"]}") {{ ... on IssueComment {{ databaseId '
                f"userContentEdits(first: 100{cursor}) {{ nodes {{ createdAt editedAt deletedAt diff }} "
                f"pageInfo {{ hasNextPage endCursor }} }} }} }} }}"
            )
            data = self.graphql(
                repo, "claim_edits", f"edits-{comment['id']}-p{pages + 1:03d}", query
            )
            pages += 1
            if not (data.get("data") or {}).get("node"):
                raise AcquireError(
                    f"claim comment {comment['id']} not found by node id"
                )
            info = data["data"]["node"]["userContentEdits"]["pageInfo"]
            if not info["hasNextPage"]:
                return pages
            after = info["endCursor"]


def is_local_issue(issue, repo):
    """True when a timeline source ``issue`` belongs to ``repo``.

    The repository is its ``repository.full_name``, else the tail of its
    ``repository_url``; one that names no repository counts as local. A pull request
    number of another repository must never be matched against the local ones.
    """
    repository = issue.get("repository") or {}
    origin = (
        repository.get("full_name")
        or (issue.get("repository_url") or "").split("/repos/")[-1]
        or repo
    )
    return origin.lower() == repo.lower()


def link_candidates(repo, claimed_numbers, merged, timeline_prs):
    """Merged pull requests that may link to each claimed issue (timeline, branch, keyword)."""
    found = {n: set(timeline_prs.get(n, ())) & set(merged) for n in claimed_numbers}
    wanted = set(claimed_numbers)
    for number, pr in merged.items():
        m = _BRANCH.search((pr.get("head") or {}).get("ref") or "")
        if m and int(m.group(1)) in wanted:
            found[int(m.group(1))].add(number)
        for target_repo, issue in _KEYWORD.findall(pr.get("body") or ""):
            if (not target_repo or target_repo.lower() == repo.lower()) and int(
                issue
            ) in wanted:
                found[int(issue)].add(number)
    return {n: sorted(prs) for n, prs in found.items()}


def load_pages(folder, kind, prefix=""):
    """Read stored pages of one kind back (hash checked); lists are concatenated.

    ``prefix`` matches the start of the page name; a prefix ending in ``.json`` names one exact page.
    """
    out = []
    pattern = prefix if prefix.endswith(".json") else f"{prefix}*.json"
    for path in sorted((Path(folder) / kind).glob(pattern)):
        raw = path.read_bytes()
        expected = path.with_name(path.name + ".sha256").read_text().strip()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise AcquireError(f"hash mismatch: {path}")
        data = json.loads(raw)
        out.extend(data) if isinstance(data, list) else out.append(data)
    return out


def run(
    runner=_run_gh,
    sleeper=time.sleep,
    root=visibility.ROOT,
    bound=None,
    survey_path=None,
    clock=time.time,
    local_survey_path=None,
):
    root = Path(root)
    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
    local_survey_path = Path(
        local_survey_path or root / "local" / "pending" / "survey-local.json"
    )
    survey = json.loads(survey_path.read_text(encoding="utf-8"))
    # the public file names public repositories; the non-public ones are in the local file
    in_scope, _ = scope_of(survey, local_survey_path)
    gh = Gh(runner, sleeper, retry_bound(root) if bound is None else bound)
    vis = {repo: visibility.classify(repo, runner) for repo in in_scope}
    store = Store(root, vis)
    acq = Acquirer(
        gh,
        store,
        classify=lambda r: visibility.classify(r, runner),
        sleeper=sleeper,
        clock=clock,
    )
    for repo in in_scope:
        acq.acquire_repository(repo)
    rows = [
        {
            "repository": repo,
            "visibility": vis[repo],
            "files": dict(sorted(store.files.get(repo, {}).items())),
            "items": dict(sorted(store.items.get(repo, {}).items())),
        }
        for repo in in_scope
    ]
    summary = {
        "schema_version": "1",
        "note": "files = stored page files per kind; items = entries in them (issues includes pull requests)",
        "repositories": aggregate_non_public(rows),
    }
    visibility.write_record(
        visibility.PUBLIC,
        root / "dataset" / "pending" / "acquire-summary.json",
        page_text(_counts_only(summary)),
        root,
    )
    for kind_vis, folder, label in (
        (visibility.PUBLIC, "dataset", "queries.json"),
        (visibility.NON_PUBLIC, "local", "queries-local.json"),
    ):
        q = {r: k for r, k in store.queries.items() if vis[r] == kind_vis}
        visibility.write_record(
            kind_vis, root / folder / "pending" / label, page_text(q), root
        )
    return summary


def aggregate_non_public(rows):
    """``rows`` with every non-public row folded into one row without a name.

    The committed summary names public repositories only; the one aggregate row holds
    the sums of the counts of all the non-public ones.
    """
    kept = [r for r in rows if r["visibility"] == visibility.PUBLIC]
    private = [r for r in rows if r["visibility"] != visibility.PUBLIC]
    if not private:
        return kept
    total = {
        "repository": visibility.NON_PUBLIC_AGGREGATE,
        "visibility": visibility.NON_PUBLIC,
    }
    for part in ("files", "items"):
        keys = sorted({k for r in private for k in r[part]})
        total[part] = {k: sum(r[part].get(k, 0) for r in private) for k in keys}
    return [*kept, total]


def _counts_only(summary):
    """The committed summary holds names and counts, never per-record values."""
    for entry in summary["repositories"]:
        if not all(
            isinstance(v, int)
            for part in ("files", "items")
            for v in entry[part].values()
        ):
            raise AcquireError("summary may hold counts only")
    return summary


if __name__ == "__main__":
    from superclaude.cli.dev_submodule import guard

    with guard():
        result = run()
        for entry in result["repositories"]:
            print(
                entry["repository"],
                entry["visibility"],
                "files per kind:",
                entry["files"],
                "items:",
                entry["items"],
            )
