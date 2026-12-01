0f14d030021d47cc44d208467d1fec2186a9f35a
Review one task for spec compliance.

Task brief: ## Task 1: Write the facts script

Create `scripts/complexity_facts.py`, following the layout of `scripts/merged_pr_log.py` (module docstring, `main(argv)`, `if __name__ == "__main__"`). Pure functions: `area_of(path)` implements the area rule of the Constraints and returns the area string, or `tests` or `meta` for the paths that never count; `areas_of(paths)` returns the sorted distinct counting areas; `paths_named(text)` returns the repository paths a text names (tokens that contain a `/` and start with a known first segment: `src/`, `tests/`, `docs/`, `scripts/`, `.github/`); `facts_from(issue, pr)` builds the facts dict from the JSON that `gh issue view` and `gh pr view` print, including `areas_named` (the counting areas of `paths_named(body)`). Network part: `fetch_issue(repo, n)` and `fetch_pr(repo, n)` call `gh` with `subprocess.run` (read-only `issue view` and `pr view` with `--json`, the issue fetch including `closedByPullRequestsReferences`, `stateReason` and `issueType`), repo fixed by `--repo` with default `IronbellyOrg/IronClaude`. CLI: `uv run python scripts/complexity_facts.py <NUMBER or NUMBER:PR>... [--repo R]` prints one JSON list; when no pull request is given with a number, the closing pull requests listed by the issue are fetched. Facts per item: number, title, issue type, state and state reason, labels, body characters, comment count, distinct referenced issue numbers in the body (the issue's own number excluded), `areas_named`, closing pull request numbers, and for a pull request its changed files, `areas`, additions, deletions, commit count and review count. A missing pull request is recorded as `pr: null`, never guessed.

Acceptance criteria:
T1.AC1: `uv run python scripts/complexity_facts.py --help` exits 0 and lists the arguments, including the `NUMBER:PR` form.
T1.AC2: The script contains no write call to GitHub: the only `gh` subcommands are `issue view` and `pr view`.
T1.AC3: `area_of`, `areas_of`, `paths_named` and `facts_from` are importable and run without network access.
Global constraints: - Python only through UV (`uv run pytest`, `uv run python`, `uv run ruff`). No live Jev call and no paid model run.
- GitHub is read-only: `gh issue view`, `gh issue list`, `gh pr view` and `gh api` GET calls on IronbellyOrg/IronClaude are allowed on any issue whatever its state (the sibling issues 721, 898, 899, 930, 921, the evidence issues 923, 520, 549, 611, 346, and the labelled items). No comment, label, edit, close or any other write. Open issues are read, never scored or relabelled; the labelled set uses closed issues only.
- Do not edit the claim rubric (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`), the Complexity field logic (`refs/labels.md`), any issue template, or any file of the sibling issues 721, 898, 899, 930 and 921.
- Do not stage `.claude/` mirrors; `.dev/tasks/` is always staged, and so is `.dev/issues/923/` (M-01). Review folders under `.dev/reflect/` stay on disk, are not staged and are not part of the change set.
- Delivery files: `scripts/complexity_facts.py`, `tests/complexity_facts/__init__.py`, `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`. Evidence goes under `./artifacts/` of this package.
- The area rule is one rule, defined in Task 1 and stated in Task 5: product areas only. `src/superclaude/skills/<name>/...` is `skills/<name>`; `src/superclaude/cli/<name>/...` is `cli/<name>`; every other file under `src/superclaude/` (flat folders agents, commands, core, hooks, and the top-level files of skills and cli) is `<first folder under src/superclaude>`; `docs/...` is `docs`; `scripts/...` is `scripts`; any other first segment (for example `.github`) is its own area; paths under `tests/` are reported as `tests`, paths under `.dev/` and `plugins/` and files at the repository root as `meta`, and `tests` and `meta` never count as an area.
Start sha: 0f14d030021d47cc44d208467d1fec2186a9f35a
Diff against the start snapshot: diff --git a/scripts/complexity_facts.py b/scripts/complexity_facts.py
new file mode 100644
index 000000000..a97478c5d
--- /dev/null
+++ b/scripts/complexity_facts.py
@@ -0,0 +1,241 @@
+#!/usr/bin/env python3
+"""Facts about closed issues and their pull requests, for the complexity framework (issue 923).
+
+Read-only: the only GitHub calls are `gh issue view` and `gh pr view`. The pure functions
+(`area_of`, `areas_of`, `paths_named`, `facts_from`) need no network; they are what the tests
+cover. The area rule is the one in docs/reference/complexity-framework.md ("subsystem").
+
+Usage:
+  uv run python scripts/complexity_facts.py <NUMBER | NUMBER:PR[,PR...]>... [--repo OWNER/NAME]
+
+Prints one JSON list with one entry per number. Without `:PR` the closing pull requests that the
+issue lists (same repository only) are fetched. A pull request whose head branch is `integration`,
+`master` or `main` is a release pull request, not the work of the issue: it is recorded under
+`pr_skipped` and never used as `pr`.
+"""
+
+from __future__ import annotations
+
+import argparse
+import json
+import re
+import subprocess
+import sys
+from collections.abc import Iterable, Mapping, Sequence
+from typing import Any
+
+DEFAULT_REPO = "IronbellyOrg/IronClaude"
+# Areas that never count towards Breadth (the area of a test file or a root or tooling file).
+NON_COUNTING = ("tests", "meta")
+_META_FIRST = (".dev", "plugins")
+_PATH_ROOTS = ("src/", "tests/", "docs/", "scripts/", ".github/")
+_RELEASE_BRANCHES = ("integration", "master", "main")
+ISSUE_FIELDS = "number,title,state,stateReason,issueType,labels,body,comments,closedByPullRequestsReferences"
+PR_FIELDS = "number,headRefName,changedFiles,additions,deletions,commits,reviews,files"
+_ISSUE_REF = re.compile(r"(?:(?<![\w/])#|/(?:issues|pull)/)(\d+)\b")
+_TOKEN = re.compile(r"[^\s]+")
+_LINE_SUFFIX = re.compile(r":\d+(?:-\d+)?$")
+_ARG = re.compile(r"^(\d+)(?::(\d+(?:,\d+)*))?$")
+
+
+def area_of(path: str) -> str:
+    """Area of one repository path; `tests` or `meta` for the paths that never count."""
+    parts = [p for p in path.strip().removeprefix("./").split("/") if p]
+    if not parts:
+        raise ValueError("empty path")
+    first = parts[0]
+    if first == "tests":
+        return "tests"
+    if first in _META_FIRST or len(parts) == 1:
+        return "meta"
+    if first == "src" and len(parts) >= 3 and parts[1] == "superclaude":
+        rest = parts[2:]
+        if len(rest) == 1:  # a file directly under src/superclaude
+            return "superclaude"
+        if rest[0] in ("skills", "cli") and len(rest) >= 3:
+            return f"{rest[0]}/{rest[1]}"
+        return rest[0]
+    return first
+
+
+def areas_of(paths: Iterable[str]) -> list[str]:
+    """Sorted distinct counting areas of the paths (tests and meta are ignored)."""
+    return sorted({a for a in map(area_of, paths) if a not in NON_COUNTING})
+
+
+def paths_named(text: str) -> list[str]:
+    """Repository paths a text names, in order of first appearance, without duplicates."""
+    found: dict[str, None] = {}
+    for token in _TOKEN.findall(text or ""):
+        # strip leading wrappers only, never the dot of a path such as .github/...
+        token = token.lstrip("`'\"([{<*").rstrip("`'\")]}>,;.!?*:")
+        token = _LINE_SUFFIX.sub("", token).rstrip("`'\")]}>,;.!?*:")
+        if "/" in token and token.startswith(_PATH_ROOTS):
+            found[token] = None
+    return list(found)
+
+
+def referenced_issues(text: str, own: int | None = None) -> list[int]:
+    """Distinct issue or pull request numbers a text refers to, own number excluded."""
+    seen = {int(m) for m in _ISSUE_REF.findall(text or "")}
+    seen.discard(own if own is not None else -1)
+    return sorted(seen)
+
+
+def closing_pr_numbers(issue: Mapping[str, Any], repo: str = DEFAULT_REPO) -> list[int]:
+    """Closing pull requests the issue lists, same repository only."""
+    out = []
+    for ref in issue.get("closedByPullRequestsReferences") or []:
+        url = str(ref.get("url") or "")
+        if f"/{repo}/pull/" in url and ref.get("number") is not None:
+            out.append(int(ref["number"]))
+    return sorted(set(out))
+
+
+def _pr_block(prs: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
+    files: dict[str, tuple[int, int]] = {}
+    for pr in prs:
+        for f in pr.get("files") or []:
+            add, dele = files.get(f["path"], (0, 0))
+            files[f["path"]] = (
+                add + int(f.get("additions") or 0),
+                dele + int(f.get("deletions") or 0),
+            )
+    counted = {p: v for p, v in files.items() if area_of(p) not in NON_COUNTING}
+    total = sum(int(pr.get("changedFiles") or 0) for pr in prs)
+    return {
+        "numbers": sorted(int(pr["number"]) for pr in prs),
+        "changed_files": total,
+        "files_listed": len(files),
+        "files_truncated": len(files) < total,
+        "areas": areas_of(files),
+        "additions": sum(int(pr.get("additions") or 0) for pr in prs),
+        "deletions": sum(int(pr.get("deletions") or 0) for pr in prs),
+        "counted_additions": sum(v[0] for v in counted.values()),
+        "counted_deletions": sum(v[1] for v in counted.values()),
+        "commits": sum(len(pr.get("commits") or []) for pr in prs),
+        "reviews": sum(len(pr.get("reviews") or []) for pr in prs),
+    }
+
+
+def facts_from(
+    issue: Mapping[str, Any],
+    prs: Mapping[str, Any] | Sequence[Mapping[str, Any]] | None = None,
+    repo: str = DEFAULT_REPO,
+) -> dict[str, Any]:
+    """Facts dict from the JSON of `gh issue view` and of `gh pr view` (one pull request or a list)."""
+    if prs is None:
+        pr_list: list[Mapping[str, Any]] = []
+    elif isinstance(prs, Mapping):
+        pr_list = [prs]
+    else:
+        pr_list = list(prs)
+    own = int(issue["number"])
+    body = issue.get("body") or ""
+    kept = [p for p in pr_list if p.get("headRefName") not in _RELEASE_BRANCHES]
+    skipped = [
+        {
+            "number": p.get("number"),
+            "head": p.get("headRefName"),
+            "reason": "release pull request",
+        }
+        for p in pr_list
+        if p.get("headRefName") in _RELEASE_BRANCHES
+    ]
+    issue_type = issue.get("issueType")
+    return {
+        "number": own,
+        "title": issue.get("title") or "",
+        "issue_type": issue_type.get("name")
+        if isinstance(issue_type, Mapping)
+        else issue_type,
+        "state": issue.get("state"),
+        "state_reason": issue.get("stateReason"),
+        "labels": sorted(str(x.get("name")) for x in issue.get("labels") or []),
+        "body": body,
+        "body_chars": len(body),
+        "comments": len(issue.get("comments") or []),
+        "referenced_issues": referenced_issues(body, own),
+        "areas_named": areas_of(paths_named(body)),
+        "closing_prs": closing_pr_numbers(issue, repo),
+        "pr": _pr_block(kept) if kept else None,
+        "pr_skipped": skipped,
+    }
+
+
+def _gh(args: Sequence[str]) -> Any:
+    """Run a read-only gh command (issue view or pr view only) and decode its JSON."""
+    if tuple(args[:2]) not in (("issue", "view"), ("pr", "view")):
+        raise ValueError(
+            f"gh {' '.join(args[:2])} is not allowed here: read-only issue view and pr view only"
+        )
+    done = subprocess.run(["gh", *args], capture_output=True, text=True, check=False)
+    if done.returncode != 0:
+        first = (done.stderr.strip().splitlines() or ["gh failed"])[0]
+        raise RuntimeError(f"gh {args[0]} view {args[1]}: {first}")
+    return json.loads(done.stdout)
+
+
+def fetch_issue(repo: str, number: int) -> dict[str, Any]:
+    return _gh(["issue", "view", str(number), "--repo", repo, "--json", ISSUE_FIELDS])
+
+
+def fetch_pr(repo: str, number: int) -> dict[str, Any]:
+    return _gh(["pr", "view", str(number), "--repo", repo, "--json", PR_FIELDS])
+
+
+def build_parser() -> argparse.ArgumentParser:
+    p = argparse.ArgumentParser(
+        prog="complexity_facts.py",
+        description="Read-only facts of closed issues and their pull requests (gh issue view, gh pr view).",
+    )
+    p.add_argument(
+        "items",
+        nargs="+",
+        metavar="NUMBER[:PR[,PR...]]",
+        help="issue number, optionally with the pull request number(s) that did the work; "
+        "without :PR the closing pull requests the issue lists are fetched",
+    )
+    p.add_argument(
+        "--repo", default=DEFAULT_REPO, help=f"OWNER/NAME (default {DEFAULT_REPO})"
+    )
+    return p
+
+
+def main(argv: Sequence[str] | None = None) -> int:
+    parser = build_parser()
+    args = parser.parse_args(argv)
+    parsed: list[tuple[int, list[int] | None]] = []
+    for item in args.items:
+        m = _ARG.match(item)
+        if not m:
+            parser.error(f"bad item {item!r}: use NUMBER or NUMBER:PR[,PR...]")
+        parsed.append(
+            (
+                int(m.group(1)),
+                [int(x) for x in m.group(2).split(",")] if m.group(2) else None,
+            )
+        )
+    results: list[dict[str, Any]] = []
+    failed = False
+    for number, pr_numbers in parsed:
+        try:
+            issue = fetch_issue(args.repo, number)
+            wanted = (
+                pr_numbers
+                if pr_numbers is not None
+                else closing_pr_numbers(issue, args.repo)
+            )
+            results.append(
+                facts_from(issue, [fetch_pr(args.repo, n) for n in wanted], args.repo)
+            )
+        except (RuntimeError, ValueError, json.JSONDecodeError) as exc:
+            failed = True
+            results.append({"number": number, "error": str(exc)})
+    json.dump(results, sys.stdout, indent=2)
+    sys.stdout.write("\n")
+    return 1 if failed else 0
+
+
+if __name__ == "__main__":
+    raise SystemExit(main())
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/scripts/complexity_facts.py b/scripts/complexity_facts.py
index 835ed2da4..a97478c5d 100644
--- a/scripts/complexity_facts.py
+++ b/scripts/complexity_facts.py
@@ -67,8 +67,9 @@ def paths_named(text: str) -> list[str]:
     """Repository paths a text names, in order of first appearance, without duplicates."""
     found: dict[str, None] = {}
     for token in _TOKEN.findall(text or ""):
-        token = token.strip("`'\"()[]{}<>,;.!?*")
-        token = _LINE_SUFFIX.sub("", token).rstrip(".,;)")
+        # strip leading wrappers only, never the dot of a path such as .github/...
+        token = token.lstrip("`'\"([{<*").rstrip("`'\")]}>,;.!?*:")
+        token = _LINE_SUFFIX.sub("", token).rstrip("`'\")]}>,;.!?*:")
         if "/" in token and token.startswith(_PATH_ROOTS):
             found[token] = None
     return list(found)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=scripts/complexity_facts.py:70 anchor="tokens that contain a `/` and start with a known first segment: `src/`, `tests/`, `docs/`, `scripts/`, `.github/`" chk=n,n,n,y family=paths-named-github-prefix fix=Strip leading punctuation without the dot; add a test that paths_named("see .github/workflows/ci.yml") returns that path first=A1 origin=new: token.strip("`'\"()[]{}<>,;.!?*") removes the leading dot of .github/workflows/x.yml so the .github/ entry in _PATH_ROOTS is dead and the .github area never reaches areas_named.
Saved-probe re-check hit locations (may be empty): scripts/complexity_facts.py:43     parts = [p for p in path.strip().removeprefix("./").split("/") if p]
scripts/complexity_facts.py:71         token = token.lstrip("`'\"([{<*").rstrip("`'\")]}>,;.!?*:")
scripts/complexity_facts.py:72         token = _LINE_SUFFIX.sub("", token).rstrip("`'\")]}>,;.!?*:")
scripts/complexity_facts.py:174         first = (done.stderr.strip().splitlines() or ["gh failed"])[0]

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
