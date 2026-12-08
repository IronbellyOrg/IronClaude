c44fb9486efeeeff36b10175e4a8c1a3a75e4936
Review one task for spec compliance.

Task brief: ## Task 2: Build the visibility gate and the output router

Depends on: Task 1

Create `.dev/estimation/tools/visibility.py` and `.dev/estimation/tools/test_visibility.py`. The gate takes `<owner>/<repo>`, calls `gh api repos/<owner>/<repo> --method GET`, and returns `public` only when the response says `visibility` is `public` and the repository is not archived; every other answer, including an error, returns `non_public`. The router maps `public` to `.dev/estimation/dataset/pending/` and `non_public` to `.dev/estimation/local/pending/` while a snapshot is being built, and exposes a `finalize(snapshot_id)` function that moves both pending roots, `dataset/pending/` and `local/pending/` (the transcript interval file included), into folders named by the snapshot identifier (Tasks 8 and 11 call it) (N-1) (C-003); it refuses to write a per-record file anywhere else; for a non-public repository it also exposes a function that writes the aggregate-only counts file under the committed path.

Acceptance criteria:
- T2.AC1: Tests with recorded `gh` responses show: a public repository routes to the committed pending path; a private one, an archived one, a 404 and a network error route to the local pending path; a per-record write to the committed path for a non-public repository raises an error; `finalize` moves both pending roots to folders named by the given identifier and refuses to overwrite an existing identifier folder (C-003).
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
Start sha: c44fb9486efeeeff36b10175e4a8c1a3a75e4936
Diff against the start snapshot: diff --git a/.dev/estimation/tools/visibility.py b/.dev/estimation/tools/visibility.py
new file mode 100644
index 000000000..5869f7625
--- /dev/null
+++ b/.dev/estimation/tools/visibility.py
@@ -0,0 +1,130 @@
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
+        raise RouteError(f"public per-record write outside dataset/pending/ and local/: {path}")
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
+    body = json.dumps({"repository": owner_repo, "counts": dict(sorted(counts.items()))}, indent=2)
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
+    pairs = [(root / "dataset" / "pending", root / "dataset" / snapshot_id),
+             (root / "local" / "pending", root / "local" / snapshot_id)]
+    for _, dst in pairs:
+        if dst.exists():
+            raise RouteError(f"snapshot folder already exists: {dst}")
+    moved = [(src, dst) for src, dst in pairs if src.exists()]
+    if not moved:
+        raise RouteError("nothing to finalize: no pending folder exists")
+    for src, dst in moved:
+        shutil.move(str(src), str(dst))
+    return [dst for _, dst in moved]
diff --git a/.dev/estimation/tools/test_visibility.py b/.dev/estimation/tools/test_visibility.py
new file mode 100644
index 000000000..d59bafcb0
--- /dev/null
+++ b/.dev/estimation/tools/test_visibility.py
@@ -0,0 +1,144 @@
+import json
+
+import pytest
+
+from tools import visibility as v
+
+
+def runner_for(rc, payload):
+    calls = []
+
+    def run(args):
+        calls.append(args)
+        return rc, payload if isinstance(payload, str) else json.dumps(payload)
+
+    run.calls = calls
+    return run
+
+
+def test_public_repo_is_public_and_call_is_read_only():
+    run = runner_for(0, {"visibility": "public", "archived": False})
+    assert v.classify("IronbellyOrg/IronClaude", run) == v.PUBLIC
+    assert run.calls == [["gh", "api", "repos/IronbellyOrg/IronClaude", "--method", "GET"]]
+
+
+@pytest.mark.parametrize(
+    "rc,payload",
+    [
+        (0, {"visibility": "private", "archived": False}),
+        (0, {"visibility": "internal", "archived": False}),
+        (0, {"visibility": "public", "archived": True}),
+        (1, {"message": "Not Found", "status": "404"}),
+        (1, ""),
+        (0, "not json"),
+        (0, {"archived": False}),
+        (0, ["visibility"]),
+    ],
+)
+def test_everything_else_is_non_public(rc, payload):
+    assert v.classify("IronbellyOrg/x", runner_for(rc, payload)) == v.NON_PUBLIC
+
+
+def test_network_error_is_non_public():
+    def boom(args):
+        raise OSError("network down")
+
+    assert v.classify("IronbellyOrg/x", boom) == v.NON_PUBLIC
+
+
+@pytest.mark.parametrize("name", ["", "noslash", "a/b/c", "/b", "a/"])
+def test_malformed_name_is_non_public_without_a_call(name):
+    run = runner_for(0, {"visibility": "public", "archived": False})
+    assert v.classify(name, run) == v.NON_PUBLIC
+    assert run.calls == []
+
+
+def test_pending_roots(tmp_path):
+    assert v.pending_root(v.PUBLIC, tmp_path) == tmp_path / "dataset" / "pending"
+    assert v.pending_root(v.NON_PUBLIC, tmp_path) == tmp_path / "local" / "pending"
+
+
+def test_public_record_goes_to_committed_pending(tmp_path):
+    p = tmp_path / "dataset" / "pending" / "raw" / "a.json"
+    assert v.write_record(v.PUBLIC, p, "{}\n", tmp_path) == p
+    assert p.read_text() == "{}\n"
+
+
+def test_non_public_record_goes_to_local_pending(tmp_path):
+    p = tmp_path / "local" / "pending" / "raw" / "a.json"
+    v.write_record(v.NON_PUBLIC, p, "{}\n", tmp_path)
+    assert p.exists()
+
+
+def test_non_public_record_to_committed_path_raises(tmp_path):
+    for bad in (tmp_path / "dataset" / "pending" / "a.json", tmp_path / "dataset" / "x" / "a.json",
+                tmp_path / "evidence" / "a.md", tmp_path / "local_not" / "a.json"):
+        with pytest.raises(v.RouteError):
+            v.write_record(v.NON_PUBLIC, bad, "x", tmp_path)
+        assert not bad.exists()
+
+
+def test_public_record_outside_pending_raises(tmp_path):
+    with pytest.raises(v.RouteError):
+        v.write_record(v.PUBLIC, tmp_path / "evidence" / "a.json", "x", tmp_path)
+    with pytest.raises(v.RouteError):
+        v.write_record(v.PUBLIC, tmp_path / "dataset" / "abc" / "a.json", "x", tmp_path)
+
+
+def test_path_traversal_out_of_local_raises(tmp_path):
+    with pytest.raises(v.RouteError):
+        v.write_record(v.NON_PUBLIC, tmp_path / "local" / ".." / "dataset" / "pending" / "a", "x", tmp_path)
+
+
+def test_per_record_write_under_local_is_allowed_beyond_pending(tmp_path):
+    # P-1: Task 11 writes local/evidence/registry-per-claim-local.md
+    p = tmp_path / "local" / "evidence" / "registry-per-claim-local.md"
+    v.write_record(v.NON_PUBLIC, p, "rows\n", tmp_path)
+    v.write_record(v.PUBLIC, tmp_path / "local" / "evidence" / "x.md", "rows\n", tmp_path)
+    assert p.exists()
+
+
+def test_aggregate_counts_only(tmp_path):
+    p = v.write_aggregate_counts("IronbellyOrg/priv", {"claims": 3, "closed": 10}, tmp_path)
+    assert p == tmp_path / "dataset" / "pending" / "aggregate" / "IronbellyOrg__priv.json"
+    assert json.loads(p.read_text())["counts"] == {"claims": 3, "closed": 10}
+    assert p.read_text().endswith("}\n")
+    for bad in ({}, {"claims": "3"}, {"claims": 1.5}, {"claims": True}, {"claims": [1]}):
+        with pytest.raises(v.RouteError):
+            v.write_aggregate_counts("IronbellyOrg/priv", bad, tmp_path)
+
+
+def _seed(tmp_path):
+    (tmp_path / "dataset" / "pending").mkdir(parents=True)
+    (tmp_path / "dataset" / "pending" / "d.json").write_text("d")
+    (tmp_path / "local" / "pending").mkdir(parents=True)
+    (tmp_path / "local" / "pending" / "transcript-intervals.jsonl").write_text("t")
+
+
+def test_finalize_moves_both_pending_roots(tmp_path):
+    _seed(tmp_path)
+    v.finalize("abc123def456", tmp_path)
+    assert (tmp_path / "dataset" / "abc123def456" / "d.json").read_text() == "d"
+    assert (tmp_path / "local" / "abc123def456" / "transcript-intervals.jsonl").exists()
+    assert not (tmp_path / "dataset" / "pending").exists()
+    assert not (tmp_path / "local" / "pending").exists()
+
+
+def test_finalize_refuses_existing_identifier_and_moves_nothing(tmp_path):
+    _seed(tmp_path)
+    (tmp_path / "local" / "abc123def456").mkdir()
+    with pytest.raises(v.RouteError):
+        v.finalize("abc123def456", tmp_path)
+    assert (tmp_path / "dataset" / "pending" / "d.json").exists()
+    assert (tmp_path / "local" / "pending" / "transcript-intervals.jsonl").exists()
+
+
+def test_finalize_refuses_bad_id_and_empty_state(tmp_path):
+    _seed(tmp_path)
+    for bad in ("", "../x", "a/b", "x.y"):
+        with pytest.raises(v.RouteError):
+            v.finalize(bad, tmp_path)
+    empty = tmp_path / "empty"
+    empty.mkdir()
+    with pytest.raises(v.RouteError):
+        v.finalize("abc", empty)
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t2-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t2-test.log
new file mode 100644
index 000000000..6c0d023e7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t2-test.log
@@ -0,0 +1,12 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 26 items
+
+.dev/estimation/tools/test_visibility.py ..........................      [100%]
+
+============================== 26 passed in 0.06s ==============================
+All checks passed!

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
