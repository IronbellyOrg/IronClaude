3bdee8bc0e136426050fff5ddb3691dd8fd3d6e9
Review one task for spec compliance.

Task brief: ## Task 3: Survey the organisation for repositories that hold claim data

Depends on: Task 2

Create `.dev/estimation/tools/survey.py` and `.dev/estimation/tools/test_survey.py`. The survey lists the `IronbellyOrg` repositories (`gh repo list IronbellyOrg --limit 200`), and for each repository counts closed issues, closed issues with an issue type, issues with a comment containing the hidden claim marker `sc:issue:claim` that the claim template writes, counted as `claim_issues` (all states) and `claim_issues_closed` (using `gh search issues` with `--match comments` and the `--repo` scoped form, recording whether a search result reached its 1000-result cap), and, for the repositories that hold claims, how many closed issues carry the Complexity issue field (read through `gh api repos/<owner>/<repo>/issues/<n>/issue-field-values --method GET`; the first act of this task is to confirm that this endpoint answers a GET, and the result is recorded as VERIFIED or UNVERIFIED). It runs a recall check before it trusts a zero: the search must find the claim comment of issue 721 in `IronbellyOrg/IronClaude`, a known positive, and the result is recorded as `recall_check` (`found` or `not_found`); on `not_found` the survey stops with a named error and does not treat any repository with zero hits as having no claims. It writes `.dev/estimation/dataset/pending/survey.json` with counts for every repository and, for public repositories only, the survey's read time and the list `claim_issue_numbers` of the claimed issue numbers it found; for a non-public repository the list and the read time go to `.dev/estimation/local/pending/survey-local.json` (ignored by git, moved by `finalize` with the other local files) and the committed file keeps counts only (C-007, N-2). The list holds the closed claimed issues only, the population of `claim_issues_closed` (N-3).

Acceptance criteria:
- T3.AC1: `survey.json` lists every repository returned by `gh repo list`, with `claim_issues`, `claim_issues_closed`, `closed_issues`, `typed_closed_issues`, `complexity_field_filled`, a `cap_reached` flag, a `visibility` value, the `recall_check` result and, for public repositories only, the list `claim_issue_numbers` and, once per file, the `read_time` (those of a non-public repository are in `survey-local.json`, not in `survey.json`) (C-007, N-2); a repository that cannot be read is listed with its error, not omitted.
- T3.AC2: The survey states which repositories are in the in-scope population for the dataset: those with at least one claim comment. Repositories without claims are named as out of scope with their count of zero (owner decision O-15 stays open). An in-scope population of zero repositories stops the run with a named error.
- T3.AC3: Tests with recorded responses cover a cap-reached search, an unreadable repository, a repository with no claims, a recall check that finds the known positive and a recall check that does not (the run stops).
- T3.AC4: This task creates `.dev/estimation/tools/test_gh_calls.py`, one test that covers every `.dev/estimation/tools/*.py` by glob and checks the argument list of every `gh` call at run time through the recorded-response harness: the repository is named, `--method GET` is present on every `gh api repos/...` call, no GraphQL text contains `mutation`, and no `gh issue comment`, `gh issue edit` or `gh pr create` is run; the two exceptions of the Constraints stay allowed (C-002).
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
Start sha: 3bdee8bc0e136426050fff5ddb3691dd8fd3d6e9
Diff against the start snapshot: diff --git a/.dev/estimation/tools/survey.py b/.dev/estimation/tools/survey.py
new file mode 100644
index 000000000..9e1347e2f
--- /dev/null
+++ b/.dev/estimation/tools/survey.py
@@ -0,0 +1,215 @@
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
+from __future__ import annotations
+
+import json
+import subprocess
+import sys
+import time
+from datetime import datetime, timezone
+from pathlib import Path
+
+try:
+    from tools import visibility
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import visibility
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
+    return proc.returncode, proc.stdout if proc.returncode == 0 else (proc.stderr or proc.stdout)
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
+                self.sleeper(2 ** attempt)
+        raise SurveyError(last)
+
+
+def list_repositories(gh):
+    data = gh.json(["gh", "repo", "list", OWNER, "--limit", "200", "--json", "nameWithOwner"])
+    return sorted(r["nameWithOwner"] for r in data)
+
+
+def search_claims(gh, repo):
+    """Return (claimed items [{number,state}], cap_reached) for one repository.
+
+    The CLI returns at most SEARCH_CAP results and does not report the real total, so
+    when the cap is reached the count is a lower bound (flagged by cap_reached).
+    """
+    items = gh.json(["gh", "search", "issues", MARKER, "--match", "comments", "--repo", repo,
+                     "--json", "number,state", "--limit", str(SEARCH_CAP)], pause=SEARCH_PAUSE_SECONDS)
+    return [{"number": i["number"], "state": i["state"]} for i in items], len(items) >= SEARCH_CAP
+
+
+def closed_issue_counts(gh, repo):
+    """Return (closed_numbers, typed_count) from the GraphQL closed-issue connection."""
+    owner, name = repo.split("/")
+    numbers, typed, after = [], 0, None
+    while True:
+        cursor = f', after: "{after}"' if after else ""
+        query = (f'query {{ repository(owner: "{owner}", name: "{name}") {{ issues(states: CLOSED, '
+                 f'first: 100{cursor}) {{ nodes {{ number issueType {{ name }} }} '
+                 f'pageInfo {{ hasNextPage endCursor }} }} }} }}')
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
+    return gh.json(["gh", "api", f"repos/{repo}/issues/{number}/issue-field-values", "--method", "GET"])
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
+    return "found" if any(i["number"] == KNOWN_POSITIVE[1] for i in items) else "not_found"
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
+            filled = sum(1 for n in numbers if has_complexity(field_values(gh, repo, n)))
+    except SurveyError as exc:
+        entry["error"] = str(exc)
+        return entry, [], now()
+    entry.update({"claim_issues": len(items), "claim_issues_closed": len(closed_claims),
+                  "closed_issues": len(numbers), "typed_closed_issues": typed,
+                  "complexity_field_filled": filled, "cap_reached": cap})
+    return entry, closed_claims, now()
+
+
+def run(runner=_run_gh, sleeper=time.sleep, now=_now, root=visibility.ROOT, bound=None):
+    root = Path(root)
+    gh = Gh(runner, sleeper, retry_bound(root) if bound is None else bound)
+    endpoint = check_complexity_endpoint(gh)  # first act: does the field endpoint answer a GET?
+    try:
+        recall = recall_check(gh)
+    except SurveyError as exc:
+        raise RecallCheckFailed(f"recall check could not run: {exc}") from exc
+    if recall != "found":
+        raise RecallCheckFailed(
+            f"the search did not find the known claim of issue {KNOWN_POSITIVE[1]} in "
+            f"{KNOWN_POSITIVE[0]}; zero hits cannot be read as no claims")
+    repos = list_repositories(gh)
+    local_lists, stamps = [], {"public": None, "non_public": None}
+    entries = []
+    for repo in repos:
+        vis = visibility.classify(repo, runner)
+        entry, closed_claims, stamp = survey_repository(gh, repo, vis, endpoint == "VERIFIED", now)
+        stamps[vis] = stamp
+        if vis == visibility.PUBLIC and "error" not in entry:
+            entry["claim_issue_numbers"] = closed_claims
+        if vis != visibility.PUBLIC and "error" not in entry and entry["claim_issues"]:
+            local_lists.append({"repository": repo, "claim_issue_numbers": closed_claims})
+        entries.append(entry)
+    ok = [e for e in entries if "error" not in e]
+    in_scope = [e["repository"] for e in ok if e["claim_issues"] > 0]
+    if not in_scope:
+        raise NoInScopeRepositories("no repository holds a claim comment")
+    doc = {
+        "schema_version": "1", "owner": OWNER, "recall_check": recall,
+        "complexity_endpoint": endpoint, "claim_marker": MARKER,
+        "search_form": "gh search issues sc:issue:claim --match comments --repo <owner>/<repo> --json number,state --limit 1000",
+        "in_scope": in_scope,
+        "out_of_scope": [{"repository": e["repository"], "claim_issues": 0} for e in ok if e["claim_issues"] == 0],
+        "unreadable": [{"repository": e["repository"], "error": e["error"]} for e in entries if "error" in e],
+        "repositories": entries,
+    }
+    if stamps[visibility.PUBLIC]:
+        doc["read_time"] = stamps[visibility.PUBLIC]
+    visibility.write_record(visibility.PUBLIC, root / "dataset" / "pending" / "survey.json", _dump(doc), root)
+    local = {"schema_version": "1", "read_time": stamps[visibility.NON_PUBLIC], "repositories": local_lists}
+    visibility.write_record(visibility.NON_PUBLIC, root / "local" / "pending" / "survey-local.json", _dump(local), root)
+    return doc
+
+
+def _dump(obj):
+    return json.dumps(obj, indent=2, sort_keys=True) + "\n"
+
+
+if __name__ == "__main__":
+    result = run()
+    print(f"in scope: {len(result['in_scope'])}, out of scope: {len(result['out_of_scope'])}, "
+          f"unreadable: {len(result['unreadable'])}, recall check: {result['recall_check']}, "
+          f"complexity endpoint: {result['complexity_endpoint']}")
diff --git a/.dev/estimation/tools/test_survey.py b/.dev/estimation/tools/test_survey.py
new file mode 100644
index 000000000..8865e4fcf
--- /dev/null
+++ b/.dev/estimation/tools/test_survey.py
@@ -0,0 +1,200 @@
+import json
+import re
+import shutil
+from pathlib import Path
+
+import pytest
+
+from tools import survey
+from tools.conftest import GhHarness
+
+POLICY = Path(__file__).resolve().parents[1] / "policy.json"
+IC = "IronbellyOrg/IronClaude"
+
+
+def make_world(extra=None):
+    """A small recorded GitHub: one public repo with claims, one private, one public without claims."""
+    world = {
+        IC: {"vis": "public", "claims": [(721, "closed"), (722, "open"), (700, "closed")],
+             "closed": {721: True, 700: False, 5: True}, "typed": {721, 5}, "fields": {721: True, 700: False, 5: True}},
+        "IronbellyOrg/priv": {"vis": "private", "claims": [(9, "closed")], "closed": {9: True},
+                              "typed": {9}, "fields": {9: True}},
+        "IronbellyOrg/empty": {"vis": "public", "claims": [], "closed": {1: False}, "typed": set(), "fields": {}},
+    }
+    world.update(extra or {})
+    return world
+
+
+def build_harness(world, fail=(), fields_fail=False):
+    gh = GhHarness()
+
+    def repo_list(args):
+        return [{"nameWithOwner": r} for r in world]
+
+    def repo_meta(args):
+        repo = args[2][len("repos/"):]
+        return {"visibility": world[repo]["vis"], "archived": False}
+
+    def search(args):
+        repo = args[args.index("--repo") + 1]
+        limit = int(args[args.index("--limit") + 1])
+        return [{"number": n, "state": s} for n, s in world[repo]["claims"][:limit]]
+
+    def graphql(args):
+        q = next(x[6:] for x in args if x.startswith("query="))
+        repo = "{}/{}".format(*re.search(r'owner: "([^"]+)", name: "([^"]+)"', q).groups())
+        after = re.search(r'after: "(\d+)"', q)
+        start = int(after.group(1)) if after else 0
+        nums = list(world[repo]["closed"])
+        chunk = nums[start:start + 100]
+        nodes = [{"number": n, "issueType": {"name": "Task"} if n in world[repo]["typed"] else None} for n in chunk]
+        more = start + 100 < len(nums)
+        return {"data": {"repository": {"issues": {"nodes": nodes,
+                "pageInfo": {"hasNextPage": more, "endCursor": str(start + 100)}}}}}
+
+    def fields(args):
+        m = re.match(r"repos/([^/]+/[^/]+)/issues/(\d+)/issue-field-values", args[2])
+        repo, n = m.group(1), int(m.group(2))
+        return [{"issue_field_name": "Complexity"}] if world[repo]["fields"].get(n) else [{"issue_field_name": "Priority"}]
+
+    for repo in fail:
+        gh.add(lambda a, r=repo: a[1:3] == ["search", "issues"] and a[a.index("--repo") + 1] == r, 1, "HTTP 502")
+    if fields_fail:
+        gh.add("issue-field-values", 1, "HTTP 404")
+    gh.add("repo list", payload=repo_list)
+    gh.add(lambda a: a[1:3] == ["search", "issues"], payload=search)
+    gh.add(lambda a: a[2] == "graphql", payload=graphql)
+    gh.add("issue-field-values", payload=fields)
+    gh.add(lambda a: re.fullmatch(r"repos/[^/]+/[^/]+", a[2] or ""), payload=repo_meta)
+    return gh
+
+
+def run_survey(world, tmp_path, **kw):
+    root = tmp_path / "estimation"
+    root.mkdir(exist_ok=True)
+    shutil.copy(POLICY, root / "policy.json")
+    gh = build_harness(world, **{k: v for k, v in kw.items() if k in ("fail", "fields_fail")})
+    sleeps = []
+    doc = survey.run(runner=gh, sleeper=sleeps.append, now=lambda: "2026-11-30T12:00:00Z", root=root,
+                     bound=kw.get("bound"))
+    return doc, root, gh, sleeps
+
+
+def drive_survey():
+    """Used by test_gh_calls: run the whole survey through a validating harness and return it."""
+    import tempfile
+    world = make_world()
+    gh = build_harness(world)
+    with tempfile.TemporaryDirectory() as tmp:
+        root = Path(tmp)
+        shutil.copy(POLICY, root / "policy.json")
+        survey.run(runner=gh, sleeper=lambda s: None, now=lambda: "t", root=root)
+    return gh
+
+
+def entry(doc, repo):
+    return next(e for e in doc["repositories"] if e["repository"] == repo)
+
+
+def test_counts_scope_and_privacy_split(tmp_path):
+    doc, root, gh, _ = run_survey(make_world(), tmp_path)
+    assert doc["recall_check"] == "found" and doc["complexity_endpoint"] == "VERIFIED"
+    assert doc["in_scope"] == [IC, "IronbellyOrg/priv"]
+    assert doc["out_of_scope"] == [{"repository": "IronbellyOrg/empty", "claim_issues": 0}]
+    ic = entry(doc, IC)
+    assert (ic["claim_issues"], ic["claim_issues_closed"], ic["closed_issues"], ic["typed_closed_issues"]) == (3, 2, 3, 2)
+    assert ic["complexity_field_filled"] == 2 and ic["cap_reached"] is False
+    assert ic["claim_issue_numbers"] == [700, 721]  # closed claimed issues only (N-3)
+    priv = entry(doc, "IronbellyOrg/priv")
+    assert "claim_issue_numbers" not in priv and priv["claim_issues_closed"] == 1
+    committed = (root / "dataset" / "pending" / "survey.json").read_text()
+    assert '"read_time": "2026-11-30T12:00:00Z"' in committed and committed.count("read_time") == 1
+    local = json.loads((root / "local" / "pending" / "survey-local.json").read_text())
+    assert local["repositories"] == [{"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}]
+    assert local["read_time"] == "2026-11-30T12:00:00Z"
+    assert committed.endswith("}\n")
+
+
+def test_every_repository_is_listed_with_all_fields(tmp_path):
+    doc, *_ = run_survey(make_world(), tmp_path)
+    assert [e["repository"] for e in doc["repositories"]] == sorted(make_world())
+    for e in doc["repositories"]:
+        for key in ("claim_issues", "claim_issues_closed", "closed_issues", "typed_closed_issues",
+                    "complexity_field_filled", "cap_reached", "visibility"):
+            assert key in e
+
+
+def test_repository_without_claims_is_out_of_scope_with_zero(tmp_path):
+    doc, *_ = run_survey(make_world(), tmp_path)
+    e = entry(doc, "IronbellyOrg/empty")
+    assert e["claim_issues"] == 0 and e["complexity_field_filled"] is None
+    assert e["claim_issue_numbers"] == []
+
+
+def test_search_cap_is_flagged(tmp_path):
+    big = [(721, "closed")] + [(n, "closed") for n in range(1, 1500)]  # the CLI returns only the first 1000
+    world = make_world({IC: {"vis": "public", "claims": big, "closed": {1: False}, "typed": set(), "fields": {}}})
+    doc, _, gh, sleeps = run_survey(world, tmp_path)
+    e = entry(doc, IC)
+    assert e["cap_reached"] is True and e["claim_issues"] == 1000
+    assert survey.SEARCH_PAUSE_SECONDS in sleeps  # throttled before each search
+    assert entry(doc, "IronbellyOrg/priv")["cap_reached"] is False
+
+
+def test_unreadable_repository_is_listed_with_its_error(tmp_path):
+    doc, _, gh, sleeps = run_survey(make_world(), tmp_path, fail=["IronbellyOrg/priv"], bound=3)
+    e = entry(doc, "IronbellyOrg/priv")
+    assert "HTTP 502" in e["error"] and "claim_issues" not in e
+    assert doc["unreadable"] == [{"repository": "IronbellyOrg/priv", "error": e["error"]}]
+    assert "IronbellyOrg/priv" not in doc["in_scope"]
+    attempts = [c for c in gh.calls if c[1:3] == ["search", "issues"] and "IronbellyOrg/priv" in c]
+    assert len(attempts) == 3  # the retry bound
+
+
+def test_retry_bound_comes_from_policy(tmp_path):
+    root = tmp_path / "e"
+    root.mkdir()
+    policy = json.loads(POLICY.read_text())
+    policy["acquisition_retry_bound"]["illustration"] = 2
+    (root / "policy.json").write_text(json.dumps(policy))
+    assert survey.retry_bound(root) == 2
+
+
+def test_recall_check_not_found_stops_and_writes_nothing(tmp_path):
+    world = make_world()
+    world[IC]["claims"] = [(700, "closed")]
+    with pytest.raises(survey.RecallCheckFailed):
+        run_survey(world, tmp_path)
+    assert not (tmp_path / "estimation" / "dataset").exists()
+
+
+def test_recall_check_failure_to_run_is_the_same_named_error(tmp_path):
+    with pytest.raises(survey.RecallCheckFailed):
+        run_survey(make_world(), tmp_path, fail=[IC], bound=1)
+
+
+def test_no_in_scope_repository_stops(tmp_path):
+    world = {"IronbellyOrg/empty": make_world()["IronbellyOrg/empty"], IC: make_world()[IC]}
+    gh_world = dict(world)
+    # recall passes (IronClaude has 721) but the repository list leaves IronClaude out
+    gh = build_harness(gh_world)
+    gh.routes.insert(0, ("repo list", 0, [{"nameWithOwner": "IronbellyOrg/empty"}]))
+    root = tmp_path / "e"
+    root.mkdir()
+    shutil.copy(POLICY, root / "policy.json")
+    with pytest.raises(survey.NoInScopeRepositories):
+        survey.run(runner=gh, sleeper=lambda s: None, now=lambda: "t", root=root)
+
+
+def test_unverified_complexity_endpoint_leaves_counts_null(tmp_path):
+    doc, *_ = run_survey(make_world(), tmp_path, fields_fail=True, bound=1)
+    assert doc["complexity_endpoint"] == "UNVERIFIED"
+    assert entry(doc, IC)["complexity_field_filled"] is None
+
+
+def test_closed_issues_are_paginated_in_full(tmp_path):
+    world = make_world()
+    world[IC]["closed"] = {n: False for n in range(1, 250)}
+    world[IC]["closed"][721] = True
+    doc, *_ = run_survey(world, tmp_path)
+    assert entry(doc, IC)["closed_issues"] == 250
diff --git a/.dev/estimation/tools/test_gh_calls.py b/.dev/estimation/tools/test_gh_calls.py
new file mode 100644
index 000000000..59c6c6fea
--- /dev/null
+++ b/.dev/estimation/tools/test_gh_calls.py
@@ -0,0 +1,98 @@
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
+# Later tasks add their module here (Task 4: acquire).
+DRIVERS = {"visibility": drive_visibility, "survey": drive_survey}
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
diff --git a/.dev/estimation/tools/conftest.py b/.dev/estimation/tools/conftest.py
new file mode 100644
index 000000000..532a7509c
--- /dev/null
+++ b/.dev/estimation/tools/conftest.py
@@ -0,0 +1,77 @@
+"""Shared test harness: a recorded-response runner that checks every gh call.
+
+``GhHarness`` is used as the ``runner`` of a tool. Each call is validated by
+``check_gh_args`` the moment it is made (read only, repository named, no write
+subcommand), then answered from the recorded routes.
+"""
+import json
+import re
+
+OWNER = "IronbellyOrg"
+_GRAPHQL_REPO = re.compile(r'repository\(\s*owner:\s*"IronbellyOrg"\s*,\s*name:\s*"[^"]+"\s*\)')
+
+
+def _flag_value(args, flag):
+    return args[args.index(flag) + 1] if flag in args and args.index(flag) + 1 < len(args) else None
+
+
+def check_gh_args(args):
+    """Raise AssertionError unless ``args`` is an allowed read-only gh call."""
+    a = list(args)
+    text = " ".join(a).lower()
+    assert a and a[0] == "gh", f"not a gh call: {a}"
+    assert "superclaude-org" not in text, f"upstream repository named: {a}"
+    assert "mutation" not in text, f"GraphQL mutation: {a}"
+    assert len(a) >= 3, f"gh call too short: {a}"
+    verb = (a[1], a[2])
+    if verb == ("repo", "list"):
+        assert len(a) > 3 and a[3] == OWNER, f"gh repo list must name the owner: {a}"
+    elif a[1] == "api":
+        _check_api(a)
+    elif verb == ("search", "issues"):
+        repo = _flag_value(a, "--repo")
+        assert repo and repo.startswith(OWNER + "/"), f"gh search issues needs --repo: {a}"
+    elif a[1] in ("pr", "issue") and a[2] in ("view", "list"):
+        repo = _flag_value(a, "--repo")
+        assert repo and repo.startswith(OWNER + "/"), f"gh {a[1]} {a[2]} needs --repo: {a}"
+    else:
+        raise AssertionError(f"gh call not on the read-only allowlist: {a}")
+
+
+def _check_api(a):
+    path = a[2]
+    assert "-X" not in a and "--input" not in a, f"write-capable gh api flag: {a}"
+    if path == "graphql":
+        query = next((x[len("query="):] for x in a if x.startswith("query=")), "")
+        assert _GRAPHQL_REPO.search(query), f"GraphQL text must name owner and repository: {a}"
+        return
+    assert _flag_value(a, "--method") == "GET", f"gh api needs --method GET: {a}"
+    if path.startswith("repos/"):
+        parts = path.split("/")
+        assert len(parts) >= 3 and parts[1] == OWNER and parts[2], f"repository not named: {a}"
+    else:
+        raise AssertionError(f"gh api path not allowed: {a}")
+
+
+class GhHarness:
+    """Callable runner: validates, records, and answers from recorded routes."""
+
+    def __init__(self):
+        self.routes = []
+        self.calls = []
+
+    def add(self, match, rc=0, payload=""):
+        """``match`` is a substring of the joined args or a predicate on the args list."""
+        self.routes.append((match, rc, payload))
+        return self
+
+    def __call__(self, args):
+        check_gh_args(args)
+        self.calls.append(list(args))
+        joined = " ".join(args)
+        for match, rc, payload in self.routes:
+            hit = match(args) if callable(match) else match in joined
+            if hit:
+                body = payload(args) if callable(payload) else payload
+                return rc, body if isinstance(body, str) else json.dumps(body)
+        raise AssertionError(f"no recorded response for: {args}")
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t3-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t3-test.log
new file mode 100644
index 000000000..13a3baa90
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t3-test.log
@@ -0,0 +1,14 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 62 items
+
+.dev/estimation/tools/test_gh_calls.py .........................         [ 40%]
+.dev/estimation/tools/test_survey.py ...........                         [ 58%]
+.dev/estimation/tools/test_visibility.py ..........................      [100%]
+
+============================== 62 passed in 0.15s ==============================
+All checks passed!
diff --git a/.dev/estimation/dataset/pending/survey.json b/.dev/estimation/dataset/pending/survey.json
new file mode 100644
index 000000000..ff7e62e3b
--- /dev/null
+++ b/.dev/estimation/dataset/pending/survey.json
@@ -0,0 +1,878 @@
+{
+  "claim_marker": "sc:issue:claim",
+  "complexity_endpoint": "VERIFIED",
+  "in_scope": [
+    "IronbellyOrg/Coder",
+    "IronbellyOrg/IronClaude",
+    "IronbellyOrg/IronFlow"
+  ],
+  "out_of_scope": [
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/CPA-Manager-Plus"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/ClaudeCodeCodeAudit"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/Communitai"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/DevOps"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/ElectronLauncher"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/Evals"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/Financials"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/GFCodeAnalyzer"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/GameCompKPI"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IBAssetFactory"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IBOpenCode"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IB_ReportingPlatform"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/InfraDocs"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/Iroborus"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IronFlowBacklog"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IronHands"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IronHands-CLI"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IronHandsDev"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IronOps"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IronOrca"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IronOrchestrator"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IronbellyOrg_Coder"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/IronbellyStudios-Site"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/Ironbrain"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/Ironeye"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/Ironhands-CLI_dev"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/Octodive"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/TUIBBS"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/TUIBBS-scp"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/ai-devops-mcp"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/chiba-gf-code"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/chiba-integration"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/chiba-source"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/click2dev"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/cloudbrain"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/coder_orca"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/gameframe-source"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/ironboros-slackbot"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/irondots"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/ironops-marketplace"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/ironrelay"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/llm-workflows"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/orchestrator-sandbox"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/proj-management-clickup-integration"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/recruiting-tailscale"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/ruleset-scratch-test"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/run-evidence"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/shrapnel-backend"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/shrapnel-frontend"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/shrapnel-gov"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/shrapnel-sds-ui"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/teamtailor"
+    },
+    {
+      "claim_issues": 0,
+      "repository": "IronbellyOrg/tracel3t"
+    }
+  ],
+  "owner": "IronbellyOrg",
+  "read_time": "2026-11-30T18:06:24Z",
+  "recall_check": "found",
+  "repositories": [
+    {
+      "cap_reached": false,
+      "claim_issue_numbers": [],
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/CPA-Manager-Plus",
+      "typed_closed_issues": 0,
+      "visibility": "public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/ClaudeCodeCodeAudit",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 12,
+      "claim_issues_closed": 8,
+      "closed_issues": 92,
+      "complexity_field_filled": 4,
+      "repository": "IronbellyOrg/Coder",
+      "typed_closed_issues": 9,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/Communitai",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/DevOps",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/ElectronLauncher",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/Evals",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/Financials",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/GFCodeAnalyzer",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/GameCompKPI",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IBAssetFactory",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IBOpenCode",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IB_ReportingPlatform",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/InfraDocs",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/Iroborus",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issue_numbers": [
+        289,
+        290,
+        315,
+        326,
+        331,
+        346,
+        352,
+        361,
+        365,
+        375,
+        379,
+        384,
+        389,
+        390,
+        393,
+        394,
+        407,
+        438,
+        440,
+        441,
+        443,
+        444,
+        450,
+        452,
+        454,
+        462,
+        463,
+        472,
+        <redacted: non-public issue number>,
+        504,
+        512,
+        517,
+        571,
+        593,
+        594,
+        595,
+        596,
+        597,
+        599,
+        606,
+        610,
+        624,
+        638,
+        642,
+        643,
+        644,
+        645,
+        647,
+        651,
+        655,
+        668,
+        669,
+        676,
+        679,
+        687,
+        698,
+        703,
+        712,
+        713,
+        714,
+        715,
+        737,
+        751,
+        758,
+        764,
+        765,
+        779,
+        780,
+        826,
+        827,
+        829,
+        834,
+        838,
+        841,
+        842,
+        848,
+        879,
+        922,
+        926
+      ],
+      "claim_issues": 92,
+      "claim_issues_closed": 79,
+      "closed_issues": 198,
+      "complexity_field_filled": 79,
+      "repository": "IronbellyOrg/IronClaude",
+      "typed_closed_issues": 67,
+      "visibility": "public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 1,
+      "claim_issues_closed": 1,
+      "closed_issues": 1,
+      "complexity_field_filled": 1,
+      "repository": "IronbellyOrg/IronFlow",
+      "typed_closed_issues": 1,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IronFlowBacklog",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IronHands",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issue_numbers": [],
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IronHands-CLI",
+      "typed_closed_issues": 0,
+      "visibility": "public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IronHandsDev",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IronOps",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issue_numbers": [],
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 1,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IronOrca",
+      "typed_closed_issues": 1,
+      "visibility": "public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IronOrchestrator",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IronbellyOrg_Coder",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/IronbellyStudios-Site",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 1,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/Ironbrain",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/Ironeye",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/Ironhands-CLI_dev",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/Octodive",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 1,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/TUIBBS",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/TUIBBS-scp",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/ai-devops-mcp",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/chiba-gf-code",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/chiba-integration",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/chiba-source",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/click2dev",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/cloudbrain",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issue_numbers": [],
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/coder_orca",
+      "typed_closed_issues": 0,
+      "visibility": "public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/gameframe-source",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/ironboros-slackbot",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issue_numbers": [],
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/irondots",
+      "typed_closed_issues": 0,
+      "visibility": "public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issue_numbers": [],
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/ironops-marketplace",
+      "typed_closed_issues": 0,
+      "visibility": "public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/ironrelay",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/llm-workflows",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/orchestrator-sandbox",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/proj-management-clickup-integration",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/recruiting-tailscale",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/ruleset-scratch-test",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/run-evidence",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/shrapnel-backend",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/shrapnel-frontend",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/shrapnel-gov",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/shrapnel-sds-ui",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/teamtailor",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    },
+    {
+      "cap_reached": false,
+      "claim_issues": 0,
+      "claim_issues_closed": 0,
+      "closed_issues": 0,
+      "complexity_field_filled": null,
+      "repository": "IronbellyOrg/tracel3t",
+      "typed_closed_issues": 0,
+      "visibility": "non_public"
+    }
+  ],
+  "schema_version": "1",
+  "search_form": "gh search issues sc:issue:claim --match comments --repo <owner>/<repo> --json number,state --limit 1000",
+  "unreadable": []
+}
diff --git a/.dev/estimation/local/pending/survey-local.json b/.dev/estimation/local/pending/survey-local.json
new file mode 100644
index 000000000..70835d5f4
--- /dev/null
+++ b/.dev/estimation/local/pending/survey-local.json
@@ -0,0 +1,25 @@
+{
+  "read_time": "2026-11-30T18:07:19Z",
+  "repositories": [
+    {
+      "claim_issue_numbers": [
+        <redacted: non-public issue number>,
+        <redacted: non-public issue number>,
+        <redacted: non-public issue number>,
+        <redacted: non-public issue number>,
+        <redacted: non-public issue number>,
+        <redacted: non-public issue number>,
+        <redacted: non-public issue number>,
+        <redacted: non-public issue number>
+      ],
+      "repository": "IronbellyOrg/Coder"
+    },
+    {
+      "claim_issue_numbers": [
+        <redacted: non-public issue number>
+      ],
+      "repository": "IronbellyOrg/IronFlow"
+    }
+  ],
+  "schema_version": "1"
+}

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/estimation/dataset/pending/survey.json b/.dev/estimation/dataset/pending/survey.json
deleted file mode 100644
index d3d6e97ae..000000000
--- a/.dev/estimation/dataset/pending/survey.json
+++ /dev/null
@@ -1,878 +0,0 @@
-{
-  "claim_marker": "sc:issue:claim",
-  "complexity_endpoint": "VERIFIED",
-  "in_scope": [
-    "IronbellyOrg/Coder",
-    "IronbellyOrg/IronClaude",
-    "IronbellyOrg/IronFlow"
-  ],
-  "out_of_scope": [
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/CPA-Manager-Plus"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/ClaudeCodeCodeAudit"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/Communitai"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/DevOps"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/ElectronLauncher"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/Evals"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/Financials"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/GFCodeAnalyzer"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/GameCompKPI"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IBAssetFactory"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IBOpenCode"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IB_ReportingPlatform"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/InfraDocs"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/Iroborus"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IronFlowBacklog"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IronHands"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IronHands-CLI"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IronHandsDev"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IronOps"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IronOrca"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IronOrchestrator"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IronbellyOrg_Coder"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/IronbellyStudios-Site"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/Ironbrain"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/Ironeye"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/Ironhands-CLI_dev"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/Octodive"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/TUIBBS"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/TUIBBS-scp"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/ai-devops-mcp"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/chiba-gf-code"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/chiba-integration"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/chiba-source"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/click2dev"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/cloudbrain"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/coder_orca"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/gameframe-source"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/ironboros-slackbot"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/irondots"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/ironops-marketplace"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/ironrelay"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/llm-workflows"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/orchestrator-sandbox"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/proj-management-clickup-integration"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/recruiting-tailscale"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/ruleset-scratch-test"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/run-evidence"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/shrapnel-backend"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/shrapnel-frontend"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/shrapnel-gov"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/shrapnel-sds-ui"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/teamtailor"
-    },
-    {
-      "claim_issues": 0,
-      "repository": "IronbellyOrg/tracel3t"
-    }
-  ],
-  "owner": "IronbellyOrg",
-  "read_time": "2026-11-30T17:53:41Z",
-  "recall_check": "found",
-  "repositories": [
-    {
-      "cap_reached": false,
-      "claim_issue_numbers": [],
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/CPA-Manager-Plus",
-      "typed_closed_issues": 0,
-      "visibility": "public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/ClaudeCodeCodeAudit",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 12,
-      "claim_issues_closed": 8,
-      "closed_issues": 92,
-      "complexity_field_filled": 4,
-      "repository": "IronbellyOrg/Coder",
-      "typed_closed_issues": 9,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/Communitai",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/DevOps",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/ElectronLauncher",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/Evals",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/Financials",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/GFCodeAnalyzer",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/GameCompKPI",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IBAssetFactory",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IBOpenCode",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IB_ReportingPlatform",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/InfraDocs",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/Iroborus",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issue_numbers": [
-        289,
-        290,
-        315,
-        326,
-        331,
-        346,
-        352,
-        361,
-        365,
-        375,
-        379,
-        384,
-        389,
-        390,
-        393,
-        394,
-        407,
-        438,
-        440,
-        441,
-        443,
-        444,
-        450,
-        452,
-        454,
-        462,
-        463,
-        472,
-        473,
-        504,
-        512,
-        517,
-        571,
-        593,
-        594,
-        595,
-        596,
-        597,
-        599,
-        606,
-        610,
-        624,
-        638,
-        642,
-        643,
-        644,
-        645,
-        647,
-        651,
-        655,
-        668,
-        669,
-        676,
-        679,
-        687,
-        698,
-        703,
-        712,
-        713,
-        714,
-        715,
-        737,
-        751,
-        758,
-        764,
-        765,
-        779,
-        780,
-        826,
-        827,
-        829,
-        834,
-        838,
-        841,
-        842,
-        848,
-        879,
-        922,
-        926
-      ],
-      "claim_issues": 92,
-      "claim_issues_closed": 79,
-      "closed_issues": 198,
-      "complexity_field_filled": 79,
-      "repository": "IronbellyOrg/IronClaude",
-      "typed_closed_issues": 67,
-      "visibility": "public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 1,
-      "claim_issues_closed": 1,
-      "closed_issues": 1,
-      "complexity_field_filled": 1,
-      "repository": "IronbellyOrg/IronFlow",
-      "typed_closed_issues": 1,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IronFlowBacklog",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IronHands",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issue_numbers": [],
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IronHands-CLI",
-      "typed_closed_issues": 0,
-      "visibility": "public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IronHandsDev",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IronOps",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issue_numbers": [],
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 1,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IronOrca",
-      "typed_closed_issues": 1,
-      "visibility": "public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IronOrchestrator",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IronbellyOrg_Coder",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/IronbellyStudios-Site",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 1,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/Ironbrain",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/Ironeye",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/Ironhands-CLI_dev",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/Octodive",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 1,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/TUIBBS",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/TUIBBS-scp",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/ai-devops-mcp",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/chiba-gf-code",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/chiba-integration",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/chiba-source",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/click2dev",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/cloudbrain",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issue_numbers": [],
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/coder_orca",
-      "typed_closed_issues": 0,
-      "visibility": "public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/gameframe-source",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/ironboros-slackbot",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issue_numbers": [],
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/irondots",
-      "typed_closed_issues": 0,
-      "visibility": "public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issue_numbers": [],
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/ironops-marketplace",
-      "typed_closed_issues": 0,
-      "visibility": "public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/ironrelay",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/llm-workflows",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/orchestrator-sandbox",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/proj-management-clickup-integration",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/recruiting-tailscale",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/ruleset-scratch-test",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/run-evidence",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/shrapnel-backend",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/shrapnel-frontend",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/shrapnel-gov",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/shrapnel-sds-ui",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/teamtailor",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    },
-    {
-      "cap_reached": false,
-      "claim_issues": 0,
-      "claim_issues_closed": 0,
-      "closed_issues": 0,
-      "complexity_field_filled": null,
-      "repository": "IronbellyOrg/tracel3t",
-      "typed_closed_issues": 0,
-      "visibility": "non_public"
-    }
-  ],
-  "schema_version": "1",
-  "search_form": "gh api search/issues --method GET, q = \"sc:issue:claim\" repo:<owner>/<repo> in:comments is:issue",
-  "unreadable": []
-}
diff --git a/.dev/estimation/tools/conftest.py b/.dev/estimation/tools/conftest.py
deleted file mode 100644
index 7a5793e0e..000000000
--- a/.dev/estimation/tools/conftest.py
+++ /dev/null
@@ -1,80 +0,0 @@
-"""Shared test harness: a recorded-response runner that checks every gh call.
-
-``GhHarness`` is used as the ``runner`` of a tool. Each call is validated by
-``check_gh_args`` the moment it is made (read only, repository named, no write
-subcommand), then answered from the recorded routes.
-"""
-import json
-import re
-
-OWNER = "IronbellyOrg"
-_GRAPHQL_REPO = re.compile(r'repository\(\s*owner:\s*"IronbellyOrg"\s*,\s*name:\s*"[^"]+"\s*\)')
-
-
-def _flag_value(args, flag):
-    return args[args.index(flag) + 1] if flag in args and args.index(flag) + 1 < len(args) else None
-
-
-def check_gh_args(args):
-    """Raise AssertionError unless ``args`` is an allowed read-only gh call."""
-    a = list(args)
-    text = " ".join(a).lower()
-    assert a and a[0] == "gh", f"not a gh call: {a}"
-    assert "superclaude-org" not in text, f"upstream repository named: {a}"
-    assert "mutation" not in text, f"GraphQL mutation: {a}"
-    assert len(a) >= 3, f"gh call too short: {a}"
-    verb = (a[1], a[2])
-    if verb == ("repo", "list"):
-        assert len(a) > 3 and a[3] == OWNER, f"gh repo list must name the owner: {a}"
-    elif a[1] == "api":
-        _check_api(a)
-    elif verb == ("search", "issues"):
-        repo = _flag_value(a, "--repo")
-        assert repo and repo.startswith(OWNER + "/"), f"gh search issues needs --repo: {a}"
-    elif a[1] in ("pr", "issue") and a[2] in ("view", "list"):
-        repo = _flag_value(a, "--repo")
-        assert repo and repo.startswith(OWNER + "/"), f"gh {a[1]} {a[2]} needs --repo: {a}"
-    else:
-        raise AssertionError(f"gh call not on the read-only allowlist: {a}")
-
-
-def _check_api(a):
-    path = a[2]
-    assert "-X" not in a and "--input" not in a, f"write-capable gh api flag: {a}"
-    if path == "graphql":
-        query = next((x[len("query="):] for x in a if x.startswith("query=")), "")
-        assert _GRAPHQL_REPO.search(query), f"GraphQL text must name owner and repository: {a}"
-        return
-    assert _flag_value(a, "--method") == "GET", f"gh api needs --method GET: {a}"
-    if path.startswith("repos/"):
-        parts = path.split("/")
-        assert len(parts) >= 3 and parts[1] == OWNER and parts[2], f"repository not named: {a}"
-    elif path == "search/issues":
-        q = next((x[2:] for x in a if x.startswith("q=")), "")
-        assert f"repo:{OWNER}/" in q, f"search query must name the repository: {a}"
-    else:
-        raise AssertionError(f"gh api path not allowed: {a}")
-
-
-class GhHarness:
-    """Callable runner: validates, records, and answers from recorded routes."""
-
-    def __init__(self):
-        self.routes = []
-        self.calls = []
-
-    def add(self, match, rc=0, payload=""):
-        """``match`` is a substring of the joined args or a predicate on the args list."""
-        self.routes.append((match, rc, payload))
-        return self
-
-    def __call__(self, args):
-        check_gh_args(args)
-        self.calls.append(list(args))
-        joined = " ".join(args)
-        for match, rc, payload in self.routes:
-            hit = match(args) if callable(match) else match in joined
-            if hit:
-                body = payload(args) if callable(payload) else payload
-                return rc, body if isinstance(body, str) else json.dumps(body)
-        raise AssertionError(f"no recorded response for: {args}")
diff --git a/.dev/estimation/tools/survey.py b/.dev/estimation/tools/survey.py
deleted file mode 100644
index 1fcaddec8..000000000
--- a/.dev/estimation/tools/survey.py
+++ /dev/null
@@ -1,223 +0,0 @@
-"""Survey the IronbellyOrg repositories for claim data (read only).
-
-Writes ``dataset/pending/survey.json`` (counts for every repository, lists only
-for public ones) and ``local/pending/survey-local.json`` (lists and read time of
-non-public repositories). Run from the repository root:
-``uv run python .dev/estimation/tools/survey.py``.
-
-The claim search uses ``gh api search/issues`` because the ``gh search issues``
-command line rejects a query that holds the colons of ``sc:issue:claim``.
-Task 4 scans the comments themselves for the marker; the search is the survey.
-"""
-from __future__ import annotations
-
-import json
-import subprocess
-import sys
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
-PAGE = 100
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
-    """Return (claimed items [{number,state}], total_count, cap_reached) for one repository."""
-    query = f'"{MARKER}" repo:{repo} in:comments is:issue'
-    items, total, page = [], 0, 1
-    while True:
-        data = gh.json(["gh", "api", "search/issues", "--method", "GET", "-f", f"q={query}",
-                        "-f", f"per_page={PAGE}", "-f", f"page={page}"], pause=SEARCH_PAUSE_SECONDS)
-        if data.get("incomplete_results"):
-            raise SurveyError("search returned incomplete results")
-        total = int(data.get("total_count", 0))
-        got = data.get("items", [])
-        items.extend({"number": i["number"], "state": i["state"]} for i in got)
-        if not got or len(items) >= min(total, SEARCH_CAP):
-            break
-        page += 1
-    return items, total, total > SEARCH_CAP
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
-    items, _, _ = search_claims(gh, KNOWN_POSITIVE[0])
-    return "found" if any(i["number"] == KNOWN_POSITIVE[1] for i in items) else "not_found"
-
-
-def survey_repository(gh, repo, visibility_value, endpoint_ok, now):
-    entry = {"repository": repo, "visibility": visibility_value}
-    try:
-        items, total, cap = search_claims(gh, repo)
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
-        "search_form": "gh api search/issues --method GET, q = \"sc:issue:claim\" repo:<owner>/<repo> in:comments is:issue",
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
-
-if __name__ == "__main__":
-    result = run()
-    print(f"in scope: {len(result['in_scope'])}, out of scope: {len(result['out_of_scope'])}, "
-          f"unreadable: {len(result['unreadable'])}, recall check: {result['recall_check']}, "
-          f"complexity endpoint: {result['complexity_endpoint']}")
diff --git a/.dev/estimation/tools/test_gh_calls.py b/.dev/estimation/tools/test_gh_calls.py
deleted file mode 100644
index f3bce7531..000000000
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
-    return drive(GhHarness())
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
-    ["gh", "api", "search/issues", "--method", "GET", "-f", 'q="sc:issue:claim" repo:IronbellyOrg/IronClaude in:comments'],
-    ["gh", "api", "graphql", "-f", 'query=query { repository(owner: "IronbellyOrg", name: "IronClaude") { id } }'],
-    ["gh", "search", "issues", "x", "--repo", "IronbellyOrg/IronClaude"],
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
-    ["gh", "api", "search/issues", "--method", "GET", "-f", "q=claim"],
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
diff --git a/.dev/estimation/tools/test_survey.py b/.dev/estimation/tools/test_survey.py
deleted file mode 100644
index 94bbd1289..000000000
--- a/.dev/estimation/tools/test_survey.py
+++ /dev/null
@@ -1,206 +0,0 @@
-import json
-import re
-import shutil
-from pathlib import Path
-
-import pytest
-
-from tools import survey
-from tools.conftest import GhHarness
-
-POLICY = Path(__file__).resolve().parents[1] / "policy.json"
-IC = "IronbellyOrg/IronClaude"
-
-
-def make_world(extra=None):
-    """A small recorded GitHub: one public repo with claims, one private, one public without claims."""
-    world = {
-        IC: {"vis": "public", "claims": [(721, "closed"), (722, "open"), (700, "closed")],
-             "closed": {721: True, 700: False, 5: True}, "typed": {721, 5}, "fields": {721: True, 700: False, 5: True}},
-        "IronbellyOrg/priv": {"vis": "private", "claims": [(9, "closed")], "closed": {9: True},
-                              "typed": {9}, "fields": {9: True}},
-        "IronbellyOrg/empty": {"vis": "public", "claims": [], "closed": {1: False}, "typed": set(), "fields": {}},
-    }
-    world.update(extra or {})
-    return world
-
-
-def build_harness(world, fail=(), total_override=None, fields_fail=False):
-    gh = GhHarness()
-
-    def repo_list(args):
-        return [{"nameWithOwner": r} for r in world]
-
-    def repo_meta(args):
-        repo = args[2][len("repos/"):]
-        return {"visibility": world[repo]["vis"], "archived": False}
-
-    def search(args):
-        q = next(x[2:] for x in args if x.startswith("q="))
-        repo = re.search(r"repo:(\S+)", q).group(1)
-        page = int(next(x[5:] for x in args if x.startswith("page=")))
-        claims = world[repo]["claims"]
-        total = (total_override or {}).get(repo, len(claims))
-        chunk = claims[(page - 1) * 100: page * 100]
-        return {"total_count": total, "incomplete_results": False,
-                "items": [{"number": n, "state": s} for n, s in chunk]}
-
-    def graphql(args):
-        q = next(x[6:] for x in args if x.startswith("query="))
-        repo = "{}/{}".format(*re.search(r'owner: "([^"]+)", name: "([^"]+)"', q).groups())
-        after = re.search(r'after: "(\d+)"', q)
-        start = int(after.group(1)) if after else 0
-        nums = list(world[repo]["closed"])
-        chunk = nums[start:start + 100]
-        nodes = [{"number": n, "issueType": {"name": "Task"} if n in world[repo]["typed"] else None} for n in chunk]
-        more = start + 100 < len(nums)
-        return {"data": {"repository": {"issues": {"nodes": nodes,
-                "pageInfo": {"hasNextPage": more, "endCursor": str(start + 100)}}}}}
-
-    def fields(args):
-        m = re.match(r"repos/([^/]+/[^/]+)/issues/(\d+)/issue-field-values", args[2])
-        repo, n = m.group(1), int(m.group(2))
-        return [{"issue_field_name": "Complexity"}] if world[repo]["fields"].get(n) else [{"issue_field_name": "Priority"}]
-
-    for repo in fail:
-        gh.add(lambda a, r=repo: a[2:3] == ["search/issues"] and f"repo:{r} " in " ".join(a), 1, "HTTP 502")
-    if fields_fail:
-        gh.add("issue-field-values", 1, "HTTP 404")
-    gh.add("repo list", payload=repo_list)
-    gh.add(lambda a: a[2] == "search/issues", payload=search)
-    gh.add(lambda a: a[2] == "graphql", payload=graphql)
-    gh.add("issue-field-values", payload=fields)
-    gh.add(lambda a: re.fullmatch(r"repos/[^/]+/[^/]+", a[2] or ""), payload=repo_meta)
-    return gh
-
-
-def run_survey(world, tmp_path, **kw):
-    root = tmp_path / "estimation"
-    root.mkdir(exist_ok=True)
-    shutil.copy(POLICY, root / "policy.json")
-    gh = build_harness(world, **{k: v for k, v in kw.items() if k in ("fail", "total_override", "fields_fail")})
-    sleeps = []
-    doc = survey.run(runner=gh, sleeper=sleeps.append, now=lambda: "2026-11-30T12:00:00Z", root=root,
-                     bound=kw.get("bound"))
-    return doc, root, gh, sleeps
-
-
-def drive_survey(runner):
-    """Used by test_gh_calls: run the whole survey through ``runner`` (already validating)."""
-    import tempfile
-    world = make_world()
-    gh = build_harness(world)
-    with tempfile.TemporaryDirectory() as tmp:
-        root = Path(tmp)
-        shutil.copy(POLICY, root / "policy.json")
-        survey.run(runner=gh, sleeper=lambda s: None, now=lambda: "t", root=root)
-    return gh
-
-
-def entry(doc, repo):
-    return next(e for e in doc["repositories"] if e["repository"] == repo)
-
-
-def test_counts_scope_and_privacy_split(tmp_path):
-    doc, root, gh, _ = run_survey(make_world(), tmp_path)
-    assert doc["recall_check"] == "found" and doc["complexity_endpoint"] == "VERIFIED"
-    assert doc["in_scope"] == [IC, "IronbellyOrg/priv"]
-    assert doc["out_of_scope"] == [{"repository": "IronbellyOrg/empty", "claim_issues": 0}]
-    ic = entry(doc, IC)
-    assert (ic["claim_issues"], ic["claim_issues_closed"], ic["closed_issues"], ic["typed_closed_issues"]) == (3, 2, 3, 2)
-    assert ic["complexity_field_filled"] == 2 and ic["cap_reached"] is False
-    assert ic["claim_issue_numbers"] == [700, 721]  # closed claimed issues only (N-3)
-    priv = entry(doc, "IronbellyOrg/priv")
-    assert "claim_issue_numbers" not in priv and priv["claim_issues_closed"] == 1
-    committed = (root / "dataset" / "pending" / "survey.json").read_text()
-    assert '"read_time": "2026-11-30T12:00:00Z"' in committed and committed.count("read_time") == 1
-    local = json.loads((root / "local" / "pending" / "survey-local.json").read_text())
-    assert local["repositories"] == [{"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}]
-    assert local["read_time"] == "2026-11-30T12:00:00Z"
-    assert committed.endswith("}\n")
-
-
-def test_every_repository_is_listed_with_all_fields(tmp_path):
-    doc, *_ = run_survey(make_world(), tmp_path)
-    assert [e["repository"] for e in doc["repositories"]] == sorted(make_world())
-    for e in doc["repositories"]:
-        for key in ("claim_issues", "claim_issues_closed", "closed_issues", "typed_closed_issues",
-                    "complexity_field_filled", "cap_reached", "visibility"):
-            assert key in e
-
-
-def test_repository_without_claims_is_out_of_scope_with_zero(tmp_path):
-    doc, *_ = run_survey(make_world(), tmp_path)
-    e = entry(doc, "IronbellyOrg/empty")
-    assert e["claim_issues"] == 0 and e["complexity_field_filled"] is None
-    assert e["claim_issue_numbers"] == []
-
-
-def test_search_cap_is_flagged(tmp_path):
-    big = [(n, "closed") for n in range(1, 1001)]
-    world = make_world({IC: {"vis": "public", "claims": big + [(721, "closed")][:0], "closed": {1: False},
-                             "typed": set(), "fields": {}}})
-    world[IC]["claims"][0] = (721, "closed")
-    doc, _, gh, sleeps = run_survey(world, tmp_path, total_override={IC: 1500})
-    e = entry(doc, IC)
-    assert e["cap_reached"] is True and e["claim_issues"] == 1000
-    assert sleeps.count(survey.SEARCH_PAUSE_SECONDS) >= 10  # throttled between search pages
-
-
-def test_unreadable_repository_is_listed_with_its_error(tmp_path):
-    doc, _, gh, sleeps = run_survey(make_world(), tmp_path, fail=["IronbellyOrg/priv"], bound=3)
-    e = entry(doc, "IronbellyOrg/priv")
-    assert "HTTP 502" in e["error"] and "claim_issues" not in e
-    assert doc["unreadable"] == [{"repository": "IronbellyOrg/priv", "error": e["error"]}]
-    assert "IronbellyOrg/priv" not in doc["in_scope"]
-    attempts = [c for c in gh.calls if c[2] == "search/issues" and "repo:IronbellyOrg/priv " in " ".join(c)]
-    assert len(attempts) == 3  # the retry bound
-
-
-def test_retry_bound_comes_from_policy(tmp_path):
-    root = tmp_path / "e"
-    root.mkdir()
-    policy = json.loads(POLICY.read_text())
-    policy["acquisition_retry_bound"]["illustration"] = 2
-    (root / "policy.json").write_text(json.dumps(policy))
-    assert survey.retry_bound(root) == 2
-
-
-def test_recall_check_not_found_stops_and_writes_nothing(tmp_path):
-    world = make_world()
-    world[IC]["claims"] = [(700, "closed")]
-    with pytest.raises(survey.RecallCheckFailed):
-        run_survey(world, tmp_path)
-    assert not (tmp_path / "estimation" / "dataset").exists()
-
-
-def test_recall_check_failure_to_run_is_the_same_named_error(tmp_path):
-    with pytest.raises(survey.RecallCheckFailed):
-        run_survey(make_world(), tmp_path, fail=[IC], bound=1)
-
-
-def test_no_in_scope_repository_stops(tmp_path):
-    world = {"IronbellyOrg/empty": make_world()["IronbellyOrg/empty"], IC: make_world()[IC]}
-    gh_world = dict(world)
-    # recall passes (IronClaude has 721) but the repository list leaves IronClaude out
-    gh = build_harness(gh_world)
-    gh.routes.insert(0, ("repo list", 0, [{"nameWithOwner": "IronbellyOrg/empty"}]))
-    root = tmp_path / "e"
-    root.mkdir()
-    shutil.copy(POLICY, root / "policy.json")
-    with pytest.raises(survey.NoInScopeRepositories):
-        survey.run(runner=gh, sleeper=lambda s: None, now=lambda: "t", root=root)
-
-
-def test_unverified_complexity_endpoint_leaves_counts_null(tmp_path):
-    doc, *_ = run_survey(make_world(), tmp_path, fields_fail=True, bound=1)
-    assert doc["complexity_endpoint"] == "UNVERIFIED"
-    assert entry(doc, IC)["complexity_field_filled"] is None
-
-
-def test_closed_issues_are_paginated_in_full(tmp_path):
-    world = make_world()
-    world[IC]["closed"] = {n: False for n in range(1, 250)}
-    world[IC]["closed"][721] = True
-    doc, *_ = run_survey(world, tmp_path)
-    assert entry(doc, IC)["closed_issues"] == 250
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t3-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t3-test.log
deleted file mode 100644
index 6ac53af8f..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t3-test.log
+++ /dev/null
@@ -1,14 +0,0 @@
-============================= test session starts ==============================
-platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
-SuperClaude: 6.1.0
-rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
-configfile: pyproject.toml
-plugins: anyio-4.16.0, superclaude-6.1.0
-collected 62 items
-
-.dev/estimation/tools/test_gh_calls.py .........................         [ 40%]
-.dev/estimation/tools/test_survey.py ...........                         [ 58%]
-.dev/estimation/tools/test_visibility.py ..........................      [100%]
-
-============================== 62 passed in 0.16s ==============================
-All checks passed!

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=.dev/estimation/tools/survey.py:8 anchor=.dev/estimation/tools/survey.py:8 chk=n,y,n,n family=search-form fix=delete the claim or replace it with the true one first=A1 origin=new: docstring says gh search issues rejects the colons of sc:issue:claim; false, only the quoted form is rejected
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/estimation/tools/survey.py:98 anchor="using `gh search issues` with `--match comments` and the `--repo` scoped form" chk=n,n,n,y family=search-form fix=search with gh search issues sc:issue:claim --match comments --repo R --json number,state --limit 1000, cap_reached when 1000 come back first=A1 origin=new: search_claims calls gh api search/issues instead of the instructed form
F1.3 sev=blocking trigger=B4 ac=scope at=.dev/estimation/tools/conftest.py:52 anchor="Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions" chk=n,n,n,y family=search-form fix=remove the search/issues branch and GOOD entry first=A1 origin=new: checker accepts a third exception
F1.4 sev=blocking trigger=B2 ac=scope at=.dev/estimation/tools/test_survey.py:88 anchor=.dev/estimation/tools/test_survey.py:89 chk=n,y,n,n family=driver-doc fix=use runner or drop the parameter and fix the docstring first=A1 origin=new: drive_survey docstring says it runs through runner but never uses it

Saved-probe re-check hit locations (may be empty): probe-1-1 search-form:
survey.py:8:The claim search is ``gh search issues sc:issue:claim --match comments --repo <r>``
survey.py:193:        "search_form": "gh search issues sc:issue:claim --match comments --repo <owner>/<repo> --json number,state --limit 1000",
conftest.py:33:        assert repo and repo.startswith(OWNER + "/"), f"gh search issues needs --repo: {a}"
test_gh_calls.py:63:    ["gh", "api", "search/issues", "--method", "GET", "-f", "q=claim repo:IronbellyOrg/IronClaude"],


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
