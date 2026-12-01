14b6f4900c9da3d3bc44a8d95115a2e9a8c46dbe
Review one task for spec compliance.

Task brief: ## Task 8: Resolve the start, compute active time at each idle threshold and finalize the snapshot

Depends on: Task 6, Task 7

Create `.dev/estimation/tools/active_time.py` and `.dev/estimation/tools/test_active_time.py`, and extend `.dev/estimation/tools/build_dataset.py` to call it. For each record it first resolves the final start: the earliest of the listed events, now including the first attributed transcript event, and recomputes `start_kind`, `elapsed_hours` and the `pre-claim` flag. It then takes every adapter's intervals between the resolved start and the end, sorts the events, adds `min(gap, T)` for each gap at each threshold of the policy, and reports both the union of overlapping sessions and the summed agent-hours. Coverage is `complete` only when attributed sessions span the start-to-end window within one threshold at each end, `partial` when they cover some of it, and `unavailable` when there are none. Partial or unavailable coverage leaves the authoritative active hours null; no elapsed time, zero, transcript lifetime or completion heartbeat is substituted. The task then finalizes the snapshot: it computes the identifier of Task 6 from the policy hash, the source hashes, the transcript interval file hash and the registry hash (`none` at this stage), writes `snapshot_id` into the manifest and calls `finalize`.

Overhead components and the other idle bucket (R2-2). "The overhead components" always means the three of the allowance, `human_wait_hours`, `interruption_hours` and `downtime_hours`; the fourth bucket, `other_idle_hours` (other idle time), is not an overhead component (Q-5). The four buckets are computed only for a record whose `active_coverage` is `complete` (else null), at each idle threshold T, from the same sorted event stream of the union of sessions as active time; its events are the end points of the Task 7 intervals with their `type` and session identifier (R2-2). For each pair of consecutive events with gap g, active time adds `min(g, T)` (unchanged), and the excess `max(g - T, 0)` goes to exactly one bucket: `downtime_hours` if the two events belong to different sessions; else `interruption_hours` if g is longer than the interruption bound B (added decision A-4, read from `policy.json`); else `human_wait_hours` if the earlier event has `type` assistant and the later has `type` user; else `other_idle_hours` (R2-2). When sessions overlap, a gap in one session that contains an event of another session is counted as a gap between sessions (downtime), so downtime can be overstated and human wait understated for such records (Q-3). Overhead is the sum of the three overhead components (R2-2). Each record also carries `event_span_hours`: the last minus the first event of the attributed union event stream between the resolved start and the end, the same for every threshold, null unless `active_coverage` is `complete` (Q-2). For a record with complete coverage, `event_span_hours` = active hours + `human_wait_hours` + `interruption_hours` + `downtime_hours` + `other_idle_hours` at each threshold (R2-2). Only timestamps, `sessionId` and `type` are used (R2-2). UNVERIFIED: a `type` of user can also be a tool result, so a long wait for a tool is counted as a human wait; the plan cannot tell them apart without reading message content, which FR-71 forbids (R2-2). `build_dataset.py` carries `human_wait_hours_by_threshold`, `interruption_hours_by_threshold`, `downtime_hours_by_threshold` and `other_idle_hours_by_threshold` in each record, null when coverage is not complete (R2-2).

Acceptance criteria:
- T8.AC1: Tests show: two overlapping sessions give the union as active time and the sum as agent-hours; a gap longer than T adds exactly T; a gap equal to T adds T; a record with partial coverage keeps null authoritative hours at every threshold; a record with no sessions is `unavailable`; a record whose first transcript event precedes its claim comment gets that event as its start, `start_kind` naming it, a recomputed `elapsed_hours` and the `pre-claim` flag; a record with no transcript but a first commit before the claim comment gets `start=first-commit`.
- T8.AC2: The records written by `build_dataset.py` carry `active_hours_by_threshold` with the thresholds of the policy and an `active_coverage` value; a test asserts that every record's set of `idle_seconds` equals the threshold list in the manifest; the rebuild-twice test of Task 6 still passes with the interval file in place.
- T8.AC3: Both pending roots, the interval file included, are moved into folders named by the computed identifier and the manifest holds it (C-003).
- T8.AC4: Tests of each overhead bucket show: a gap in another session goes to `downtime_hours`; a gap longer than B goes to `interruption_hours`; an assistant event followed by a user event within B goes to `human_wait_hours`; any other excess goes to `other_idle_hours`; a gap of at most T adds nothing to any bucket (R2-2).
- T8.AC5: A test on a fixture with complete coverage shows that `event_span_hours` equals active hours plus the four bucket fields at each threshold (R2-2, Q-2).
- T8.AC6: A record with partial or unavailable coverage has null for all four bucket fields and for `event_span_hours` at every threshold (R2-2, Q-2, Q-5).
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
Start sha: 14b6f4900c9da3d3bc44a8d95115a2e9a8c46dbe
Diff against the start snapshot: diff --git a/.dev/estimation/tools/build_dataset.py b/.dev/estimation/tools/build_dataset.py
deleted file mode 100644
index 471dd3117..000000000
--- a/.dev/estimation/tools/build_dataset.py
+++ /dev/null
@@ -1,185 +0,0 @@
-"""Build dataset.jsonl, rejects.jsonl and manifest.json from the acquired raw pages (no network).
-
-Run from the repository root: ``uv run python .dev/estimation/tools/build_dataset.py``.
-
-Outputs go to ``dataset/pending/`` (public repositories, committed) and ``local/pending/`` (per-record data of
-non-public repositories, never committed). The builder refuses to run unless ``policy.json`` still matches the
-last line of ``policy-hash.txt``. Tasks 8 and 11 reuse ``run`` (with their own inputs and ``postprocess``) and
-``snapshot_id``; ``snapshot_id`` in the manifest stays null until a task finalizes the snapshot.
-"""
-from __future__ import annotations
-
-import hashlib
-import json
-import sys
-from decimal import Decimal
-from pathlib import Path
-
-try:
-    from tools import records, visibility
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import records, visibility
-
-EXTRACTOR_VERSION = "build_dataset-1/records-1"
-CHECKOUT_REPO = "IronbellyOrg/IronClaude"  # the repository this checkout holds (its .dev/issues summaries are cross-checks)
-
-
-class BuildError(Exception):
-    """Base class of named build stops."""
-
-
-class PolicyMismatch(BuildError):
-    """policy.json is missing or differs from the last line of policy-hash.txt."""
-
-
-def sha256_bytes(data):
-    return hashlib.sha256(data).hexdigest()
-
-
-def check_policy(root):
-    """Return (policy dict, policy sha256, last policy-hash.txt line); refuse on any mismatch."""
-    root = Path(root)
-    policy_path, hash_path = root / "policy.json", root / "policy-hash.txt"
-    if not policy_path.is_file():
-        raise PolicyMismatch(f"{policy_path} is missing; the build refuses to run")
-    if not hash_path.is_file():
-        raise PolicyMismatch(f"{hash_path} is missing; the build refuses to run")
-    lines = [ln for ln in hash_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
-    if not lines:
-        raise PolicyMismatch(f"{hash_path} holds no line")
-    actual = sha256_bytes(policy_path.read_bytes())
-    if lines[-1].split(" ", 1)[0] != actual:
-        raise PolicyMismatch(
-            f"policy.json (sha256 {actual}) differs from the last line of policy-hash.txt; "
-            "append a line with the reason for the change, then build again")
-    return json.loads(policy_path.read_text(encoding="utf-8")), actual, lines[-1]
-
-
-def dumps(obj, order=None):
-    """Deterministic compact JSON: ``order`` fixes the top-level key order, other dicts sort their keys.
-
-    Decimals print as plain numbers; a float is an error (every number is an int or a Decimal).
-    """
-    if obj is None:
-        return "null"
-    if isinstance(obj, bool):
-        return "true" if obj else "false"
-    if isinstance(obj, int):
-        return str(obj)
-    if isinstance(obj, Decimal):
-        return format(obj, "f")
-    if isinstance(obj, float):
-        raise BuildError(f"float in a record: {obj!r}")
-    if isinstance(obj, str):
-        return json.dumps(obj, ensure_ascii=False)
-    if isinstance(obj, (list, tuple)):
-        return "[" + ",".join(dumps(x) for x in obj) + "]"
-    if isinstance(obj, dict):
-        keys = order if order is not None else sorted(obj)
-        return "{" + ",".join(json.dumps(k) + ":" + dumps(obj[k]) for k in keys) + "}"
-    raise BuildError(f"cannot serialise {type(obj).__name__}")
-
-
-def jsonl(rows, order=None):
-    return "".join(dumps(r, order) + "\n" for r in rows)
-
-
-def tree_hash(folder):
-    """One hash over every stored page hash of a raw folder (``<relative path> <sha256>`` lines, sorted)."""
-    folder = Path(folder)
-    lines = sorted(f"{p.relative_to(folder).as_posix()[:-len('.sha256')]} {p.read_text().strip()}"
-                   for p in folder.rglob("*.sha256"))
-    if not lines:
-        raise BuildError(f"no stored pages under {folder}")
-    return sha256_bytes(("\n".join(lines) + "\n").encode("utf-8"))
-
-
-def file_hash(path):
-    path = Path(path)
-    return sha256_bytes(path.read_bytes()) if path.is_file() else None
-
-
-def snapshot_id(policy_line, source_hashes, interval_hash=None, registry_hash=None):
-    """First 12 hex characters of the SHA-256 of the policy line, source hashes, interval hash and registry hash."""
-    parts = [policy_line, *[f"{k}={v}" for k, v in sorted(source_hashes.items())],
-             f"intervals={interval_hash or 'none'}", f"registry={registry_hash or 'none'}"]
-    return sha256_bytes("\n".join(parts).encode("utf-8"))[:12]
-
-
-def run(root=visibility.ROOT, public_in=None, local_in=None, postprocess=None, summary_dir=".dev/issues",
-        interval_path=None, registry_path=None):
-    """Build the pending dataset. Returns the manifest dict (public part).
-
-    ``public_in`` / ``local_in`` are the folders holding ``survey.json`` + ``raw/`` and ``survey-local.json`` + ``raw/``
-    (default: the pending folders). ``postprocess(record, repo, vis)`` may fill fields (Task 8, Task 11).
-    """
-    root = Path(root)
-    policy, policy_sha, policy_line = check_policy(root)
-    public_in = Path(public_in or visibility.pending_root(visibility.PUBLIC, root))
-    local_in = Path(local_in or visibility.pending_root(visibility.NON_PUBLIC, root))
-    survey_path, local_survey = public_in / "survey.json", local_in / "survey-local.json"
-    survey = json.loads(survey_path.read_text(encoding="utf-8"))
-    vis_of = {r["repository"]: r["visibility"] for r in survey["repositories"]}
-    per_side = {visibility.PUBLIC: {"records": [], "ledger": []}, visibility.NON_PUBLIC: {"records": [], "ledger": []}}
-    repo_rows, source_hashes = [], {"survey.json": file_hash(survey_path)}
-    if local_survey.is_file():
-        source_hashes["survey-local.json"] = file_hash(local_survey)
-    for repo in survey["in_scope"]:
-        vis = vis_of[repo]
-        folder = (public_in if vis == visibility.PUBLIC else local_in) / "raw" / repo.replace("/", "__")
-        numbers = records.read_survey_numbers(repo, vis, survey_path, local_survey)
-        out = records.build(repo, folder, numbers, policy,
-                            summary_dir=summary_dir if repo == CHECKOUT_REPO else None)
-        if postprocess is not None:
-            for rec in out["records"]:
-                postprocess(rec, repo, vis)
-        per_side[vis]["records"] += out["records"]
-        per_side[vis]["ledger"] += out["ledger"]
-        repo_rows.append({"repository": repo, "visibility": vis, "included": out["report"]["included"],
-                          "excluded": out["report"]["excluded"],
-                          "claimed_acquired_not_listed": len(out["report"]["claimed_acquired_not_listed"])})
-        source_hashes[f"raw/{repo}"] = tree_hash(folder)
-        summaries = sorted(f"{s['locator']} {s['content_hash']}" for rec in out["records"]
-                           for s in rec["sources"] if s["kind"] == "issue_summary_file")
-        if summaries:  # the summary files of this checkout that records.build read as a cross-check
-            source_hashes[f"issue-summaries/{repo}"] = sha256_bytes(("\n".join(summaries) + "\n").encode("utf-8"))
-    included = sum(r["included"] for r in repo_rows)
-    excluded = sum(r["excluded"] for r in repo_rows)
-    if included + excluded == 0:
-        raise records.PopulationGuardError("the run holds no included and no excluded records")
-    interval_hash = file_hash(interval_path) if interval_path else None
-    registry_hash = file_hash(registry_path) if registry_path else None
-    queries = {}
-    for name, folder in (("queries.json", public_in), ("queries-local.json", local_in)):
-        if (folder / name).is_file():
-            queries.update(json.loads((folder / name).read_text(encoding="utf-8")))
-    manifest = {
-        "schema_version": records.SCHEMA_VERSION, "snapshot_id": None, "extractor_version": EXTRACTOR_VERSION,
-        "policy_sha256": policy_sha, "policy_line": policy_line,
-        "gap_rule": policy["gap_rule"]["rule"], "idle_thresholds_seconds": policy["idle_thresholds_seconds"]["illustration"],
-        "source_hashes": dict(sorted(source_hashes.items())), "transcript_interval_sha256": interval_hash,
-        "registry_sha256": registry_hash, "raw_data_captured": (survey.get("read_time") or "")[:10] or None,
-        "included": included, "excluded": excluded, "repositories": repo_rows,
-        "queries": {r: q for r, q in sorted(queries.items()) if vis_of.get(r) == visibility.PUBLIC},
-    }
-    pending = {visibility.PUBLIC: visibility.pending_root(visibility.PUBLIC, root),
-               visibility.NON_PUBLIC: visibility.pending_root(visibility.NON_PUBLIC, root)}
-    for vis, side in per_side.items():
-        recs = sorted(side["records"], key=lambda r: r["record_key"])
-        records.validate_dataset(recs)
-        ledger = sorted(side["ledger"], key=lambda e: (e["record_key"], e["kind"], e["reason"]))
-        visibility.write_record(vis, pending[vis] / "dataset.jsonl", jsonl(recs, records.FIELDS), root)
-        visibility.write_record(vis, pending[vis] / "rejects.jsonl",
-                                jsonl(ledger, ("record_key", "kind", "reason", "detail", "locator")), root)
-    visibility.write_record(visibility.PUBLIC, pending[visibility.PUBLIC] / "manifest.json",
-                            json.dumps(manifest, indent=2, sort_keys=True) + "\n", root)
-    local_queries = {r: q for r, q in sorted(queries.items()) if vis_of.get(r) != visibility.PUBLIC}
-    visibility.write_record(visibility.NON_PUBLIC, pending[visibility.NON_PUBLIC] / "manifest-local.json",
-                            json.dumps({"queries": local_queries}, indent=2, sort_keys=True) + "\n", root)
-    return manifest
-
-
-if __name__ == "__main__":
-    result = run()
-    print(f"included {result['included']}, excluded {result['excluded']}; manifest policy {result['policy_sha256'][:12]}")
diff --git a/.dev/estimation/tools/test_build_dataset.py b/.dev/estimation/tools/test_build_dataset.py
deleted file mode 100644
index 48c6d0159..000000000
--- a/.dev/estimation/tools/test_build_dataset.py
+++ /dev/null
@@ -1,222 +0,0 @@
-import json
-import shutil
-from decimal import Decimal
-from pathlib import Path
-
-import pytest
-
-from tools import acquire, records
-from tools import build_dataset as bd
-from tools.test_records import REPO, claim, issue, make_raw, pr
-
-POLICY_SRC = Path(__file__).resolve().parents[1] / "policy.json"
-PLAIN = {"id": 12, "created_at": "2026-01-01T01:00:00Z", "updated_at": "2026-01-01T01:00:00Z", "body": "hello",
-         "user": {"type": "User"}}  # a comment without the claim marker: issue 2 is excluded as unclaimed
-
-
-def prepare(tmp_path, visibility="public", issues=None, comments=None, pulls=None, listed=(1,)):
-    """A root with policy files, a synthetic raw folder and a survey that lists it."""
-    issues = issues if issues is not None else [issue(1), issue(2)]
-    comments = comments if comments is not None else {1: [claim(11)], 2: [PLAIN]}
-    pulls = pulls if pulls is not None else [pr(10, ref="issue-1")]
-    make_raw(tmp_path, issues, comments, pulls)
-    root = tmp_path / "estimation"
-    shutil.copy(POLICY_SRC, root / "policy.json")
-    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
-    (root / "policy-hash.txt").write_text(f"{digest} initial freeze\n")
-    survey = {"in_scope": [REPO], "read_time": "2026-11-30T12:00:00Z",
-              "repositories": [{"repository": REPO, "visibility": visibility, "claim_issue_numbers": list(listed)}]}
-    if visibility == "public":
-        (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
-    else:
-        raw_src = root / "dataset" / "pending" / "raw"
-        (root / "local" / "pending").mkdir(parents=True)
-        shutil.move(str(raw_src), str(root / "local" / "pending" / "raw"))
-        (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
-        (root / "local" / "pending" / "survey-local.json").write_text(json.dumps(survey))
-    return root
-
-
-def outputs(root):
-    files = {}
-    for side in ("dataset", "local"):
-        for name in ("dataset.jsonl", "rejects.jsonl", "manifest.json", "manifest-local.json"):
-            p = root / side / "pending" / name
-            if p.is_file():
-                files[f"{side}/{name}"] = p.read_bytes()
-    return files
-
-
-def build(root, **kw):
-    return bd.run(root, summary_dir=None, **kw)
-
-
-def test_two_builds_of_the_same_inputs_are_byte_identical(tmp_path):
-    root = prepare(tmp_path)
-    build(root)
-    first = outputs(root)
-    build(root)
-    assert outputs(root) == first
-    other = prepare(tmp_path / "again")
-    build(other)
-    assert outputs(other) == first  # independent of where and when the build runs
-    assert {"dataset/dataset.jsonl", "dataset/rejects.jsonl", "dataset/manifest.json"} <= set(first)
-
-
-def test_stored_raw_pages_match_their_hashes(tmp_path):
-    root = prepare(tmp_path)
-    build(root)
-    folder = root / "dataset" / "pending" / "raw" / REPO.replace("/", "__")
-    assert acquire.load_pages(folder, "comments", "comments-1-")  # raises on a hash mismatch
-    assert bd.tree_hash(folder) == build(root)["source_hashes"][f"raw/{REPO}"]
-
-
-def test_outputs_have_one_final_newline_no_trailing_spaces_and_ordered_keys(tmp_path):
-    root = prepare(tmp_path, issues=[issue(2), issue(1)])
-    build(root)
-    for name, data in outputs(root).items():
-        if not data:  # an empty ledger is an empty file
-            continue
-        assert data.endswith(b"\n") and not data.endswith(b"\n\n"), name
-        assert all(not line.endswith((b" ", b"\t")) for line in data.split(b"\n")), name
-    lines = (root / "dataset/pending/dataset.jsonl").read_text().splitlines()
-    rows = [json.loads(ln) for ln in lines]
-    assert [r["record_key"] for r in rows] == sorted(r["record_key"] for r in rows)
-    assert list(rows[0]) == list(records.FIELDS)
-    assert '"elapsed_hours":14.000000' in lines[0]
-
-
-def test_decimals_print_as_plain_numbers_and_a_float_is_refused():
-    assert bd.dumps({"a": Decimal("14.000000"), "b": Decimal("0.5")}) == '{"a":14.000000,"b":0.5}'
-    with pytest.raises(bd.BuildError):
-        bd.dumps({"a": 1.5})
-
-
-def test_the_manifest_holds_policy_rule_thresholds_hashes_counts_and_a_null_snapshot_id(tmp_path):
-    root = prepare(tmp_path)
-    manifest = build(root)
-    on_disk = json.loads((root / "dataset/pending/manifest.json").read_text())
-    assert on_disk == manifest
-    policy = json.loads(POLICY_SRC.read_text())
-    assert manifest["policy_sha256"] == bd.sha256_bytes(POLICY_SRC.read_bytes())
-    assert manifest["gap_rule"] == "min(gap, T)" and manifest["idle_thresholds_seconds"] == [300, 900, 1800]
-    assert manifest["idle_thresholds_seconds"] == policy["idle_thresholds_seconds"]["illustration"]
-    assert manifest["snapshot_id"] is None and manifest["extractor_version"] == bd.EXTRACTOR_VERSION
-    assert manifest["included"] == 1 and manifest["excluded"] == 1 and manifest["raw_data_captured"] == "2026-11-30"
-    assert set(manifest["source_hashes"]) == {"survey.json", f"raw/{REPO}"}
-    assert manifest["transcript_interval_sha256"] is None and manifest["registry_sha256"] is None
-    assert not any(k in manifest for k in ("built_at", "created_at", "run_time", "timestamp"))
-
-
-def test_the_summary_files_a_record_cross_checks_are_in_the_source_hashes(tmp_path):
-    root = prepare(tmp_path)
-    summaries = tmp_path / "issues"
-    (summaries / "1").mkdir(parents=True)
-    summary = summaries / "1" / "issue-summary.md"
-    summary.write_text("- Effort estimate: 8 hours\n")
-    first = bd.run(root, summary_dir=summaries)
-    key = f"issue-summaries/{REPO}"
-    assert key in first["source_hashes"]
-    summary.write_text("- Effort estimate: 6 hours\n")  # an edited summary changes the records, so it must change the hashes
-    second = bd.run(root, summary_dir=summaries)
-    assert second["source_hashes"][key] != first["source_hashes"][key]
-    ids = [bd.snapshot_id(m["policy_line"], m["source_hashes"]) for m in (first, second)]
-    assert ids[0] != ids[1]
-    assert key not in build(root)["source_hashes"]  # no summary read, no entry
-
-
-def test_the_builder_refuses_without_policy_json(tmp_path):
-    root = prepare(tmp_path)
-    (root / "policy.json").unlink()
-    with pytest.raises(bd.PolicyMismatch, match="missing"):
-        build(root)
-    assert "dataset/dataset.jsonl" not in outputs(root)
-
-
-def test_the_builder_refuses_after_an_edit_and_runs_after_a_line_with_a_reason_is_appended(tmp_path):
-    root = prepare(tmp_path)
-    build(root)
-    policy = json.loads((root / "policy.json").read_text())
-    policy["acquisition_retry_bound"]["illustration"] = 4
-    (root / "policy.json").write_text(json.dumps(policy, indent=2) + "\n")
-    with pytest.raises(bd.PolicyMismatch, match="differs from the last line"):
-        build(root)
-    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
-    with (root / "policy-hash.txt").open("a") as fh:
-        fh.write(f"{digest} retry bound changed to 4\n")
-    assert build(root)["policy_sha256"] == digest
-
-
-def test_the_snapshot_identifier_depends_on_every_input():
-    base = dict(policy_line="aaa initial freeze", source_hashes={"survey.json": "s1", "raw/x": "r1"})
-    one = bd.snapshot_id(**base)
-    assert len(one) == 12 and all(c in "0123456789abcdef" for c in one)
-    assert bd.snapshot_id(**base) == one
-    assert bd.snapshot_id(**base, registry_hash="reg1") != one                       # a changed registry hash
-    assert bd.snapshot_id(**base, registry_hash="reg1") != bd.snapshot_id(**base, registry_hash="reg2")
-    assert bd.snapshot_id(**base, interval_hash="iv1") != one                        # a transcript interval file
-    assert bd.snapshot_id(**base, interval_hash="iv1") != bd.snapshot_id(**base, interval_hash="iv2")
-    assert bd.snapshot_id(**{**base, "policy_line": "aaa changed the floor"}) != one  # last policy-hash.txt line
-    assert bd.snapshot_id(**{**base, "source_hashes": {"survey.json": "s1", "raw/x": "r2"}}) != one
-
-
-def test_a_manifest_carries_the_inputs_the_snapshot_identifier_is_computed_from(tmp_path):
-    root = prepare(tmp_path)
-    interval = tmp_path / "intervals.jsonl"
-    interval.write_text("{}\n")
-    registry = tmp_path / "subsystems.json"
-    registry.write_text("{}\n")
-    plain = build(root)
-    full = build(root, interval_path=interval, registry_path=registry)
-    assert full["transcript_interval_sha256"] == bd.file_hash(interval) and full["registry_sha256"] == bd.file_hash(registry)
-    ids = {bd.snapshot_id(m["policy_line"], m["source_hashes"], m["transcript_interval_sha256"], m["registry_sha256"])
-           for m in (plain, full)}
-    assert len(ids) == 2
-
-
-def test_a_non_public_repository_writes_its_records_under_local_and_the_committed_manifest_holds_counts_only(tmp_path):
-    root = prepare(tmp_path, visibility="non_public")
-    manifest = build(root)
-    local_rows = (root / "local/pending/dataset.jsonl").read_text().splitlines()
-    assert len(local_rows) == 1 and json.loads(local_rows[0])["issue_number"] == 1
-    assert (root / "dataset/pending/dataset.jsonl").read_text() == ""
-    assert (root / "dataset/pending/rejects.jsonl").read_text() == ""
-    assert "no-claim-comment" in (root / "local/pending/rejects.jsonl").read_text()
-    committed = (root / "dataset/pending/manifest.json").read_text()
-    assert manifest["repositories"] == [{"repository": REPO, "visibility": "non_public", "included": 1, "excluded": 1,
-                                         "claimed_acquired_not_listed": 0}]
-    assert "claim-comment" not in committed and manifest["queries"] == {}
-
-
-def test_an_empty_population_stops_the_run(tmp_path):
-    root = tmp_path / "estimation"
-    store = acquire.Store(root, {REPO: "public"})
-    for kind, name, data in (("issues", "issues-p001", []), ("pulls", "pulls-list-p001", []),
-                             ("index", "index", {"closed_issues": [], "claimed_issues": {}, "pull_requests": {}})):
-        store.put(REPO, kind, name, data)
-    shutil.copy(POLICY_SRC, root / "policy.json")
-    (root / "policy-hash.txt").write_text(f"{bd.sha256_bytes(POLICY_SRC.read_bytes())} initial freeze\n")
-    survey = {"in_scope": [REPO], "repositories": [{"repository": REPO, "visibility": "public", "claim_issue_numbers": []}]}
-    (root / "dataset/pending/survey.json").write_text(json.dumps(survey))
-    with pytest.raises(records.PopulationGuardError):
-        build(root)
-
-
-def test_postprocess_is_applied_before_the_records_are_written(tmp_path):
-    root = prepare(tmp_path)
-
-    def fill(rec, repo, vis):
-        rec["subsystems"] = ["demo"]
-
-    build(root, postprocess=fill)
-    row = json.loads((root / "dataset/pending/dataset.jsonl").read_text().splitlines()[0])
-    assert row["subsystems"] == ["demo"]
-
-
-def test_inputs_can_come_from_another_folder_for_a_rebuild(tmp_path):
-    root = prepare(tmp_path)
-    snapshot = root / "dataset" / "first"
-    shutil.copytree(root / "dataset" / "pending", snapshot)
-    shutil.rmtree(root / "dataset" / "pending")
-    out = bd.run(root, public_in=snapshot, local_in=root / "local" / "first", summary_dir=None)
-    assert out["included"] == 1 and (root / "dataset/pending/dataset.jsonl").is_file()
diff --git a/.dev/estimation/tools/active_time.py b/.dev/estimation/tools/active_time.py
new file mode 100644
index 000000000..58fd63ac6
--- /dev/null
+++ b/.dev/estimation/tools/active_time.py
@@ -0,0 +1,148 @@
+"""Resolve each record's start and compute active working time and overhead from attributed intervals.
+
+Everything is computed in whole seconds (an event time is floored to its second) and printed as hours with six
+decimals, so the identity below holds exactly in seconds (an hour value rounded to six decimals is within 0.004 s
+of its seconds; compare in whole seconds, never in rounded hours).
+
+For a record with ``active_coverage`` ``complete``, at each idle threshold T, over the sorted event stream of the
+union of all sessions between the resolved start and the end:
+
+- ``union_hours``: the sum over consecutive events of ``min(gap, T)``;
+- ``summed_hours``: the same over each session's own intervals, added up (agent-hours; overlap counts twice);
+- the excess ``max(gap - T, 0)`` goes to exactly one bucket: ``downtime`` when the two events belong to different
+  sessions; else ``interruption`` when the gap is longer than the interruption bound B (policy A-4); else
+  ``human_wait`` when the earlier event has type ``assistant`` and the later ``user``; else ``other_idle``;
+- ``event_span_hours`` (same for every T) = last event minus first event, and always equals
+  union + human_wait + interruption + downtime + other_idle.
+
+UNVERIFIED: a ``user`` line can also be a tool result, so a long wait for a tool counts as a human wait (message
+content may not be read). When sessions overlap, a gap in one session that holds an event of another session is a
+gap between sessions (downtime), so downtime can be overstated and human wait understated for such records.
+
+Coverage is judged at the smallest idle threshold of the policy: ``complete`` when the first attributed event is
+within T of the start and the last within T of the end; ``partial`` when some attributed event lies in the window;
+``unavailable`` when none does (or the end is unknown). Partial or unavailable leaves every active and overhead
+field null; nothing is substituted.
+"""
+from __future__ import annotations
+
+import json
+import sys
+from datetime import datetime, timezone
+from decimal import Decimal
+from pathlib import Path
+
+try:
+    from tools import adapters, records
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import adapters, records
+
+BUCKETS = ("human_wait", "interruption", "downtime", "other_idle")
+TRANSCRIPT_START = "first_attributed_transcript_event"
+
+
+def whole(text):
+    """Seconds since the epoch of an ISO timestamp, floored to the second."""
+    return int(adapters.seconds(text))
+
+
+def iso(sec):
+    return datetime.fromtimestamp(sec, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def hours(sec):
+    return (Decimal(sec) / Decimal(3600)).quantize(Decimal("0.000001"))
+
+
+def to_seconds(value):
+    """Whole seconds of an hours value (a Decimal with six decimals); the way identities are compared."""
+    return int((Decimal(value) * 3600).to_integral_value())
+
+
+def load_intervals(path):
+    """Group the interval file (jsonl) by issue key."""
+    by_issue = {}
+    for line in Path(path).read_text(encoding="utf-8").splitlines():
+        if line.strip():
+            row = json.loads(line)
+            by_issue.setdefault(row["issue_key"], []).append(row)
+    return by_issue
+
+
+def event_stream(intervals, start, end):
+    """Sorted, de-duplicated events (second, session, type) of the intervals that fall in [start, end]."""
+    events = set()
+    for i in intervals:
+        events.add((whole(i["start"]), i["prev_session_id"], i["prev_type"]))
+        events.add((whole(i["end"]), i["next_session_id"], i["next_type"]))
+    return sorted(e for e in events if start <= e[0] <= end)
+
+
+def coverage_of(events, start, end, smallest):
+    if not events:
+        return "unavailable"
+    return "complete" if events[0][0] - start <= smallest and end - events[-1][0] <= smallest else "partial"
+
+
+def measure(intervals, start, end, thresholds, bound):
+    """Active hours and overhead buckets of a complete record, one entry per threshold."""
+    events = event_stream(intervals, start, end)
+    own = [(whole(i["start"]), whole(i["end"])) for i in intervals if start <= whole(i["start"]) and whole(i["end"]) <= end]
+    out = {"active": [], **{b: [] for b in BUCKETS}}
+    for cap in thresholds:
+        union = sum(min(b[0] - a[0], cap) for a, b in zip(events, events[1:]))
+        summed = sum(min(e - s, cap) for s, e in own)
+        sums = dict.fromkeys(BUCKETS, 0)
+        for a, b in zip(events, events[1:]):
+            excess = max(b[0] - a[0] - cap, 0)
+            if not excess:
+                continue
+            gap = b[0] - a[0]
+            if a[1] != b[1]:
+                sums["downtime"] += excess
+            elif gap > bound:
+                sums["interruption"] += excess
+            elif a[2] == "assistant" and b[2] == "user":
+                sums["human_wait"] += excess
+            else:
+                sums["other_idle"] += excess
+        out["active"].append({"idle_seconds": cap, "union_hours": hours(union), "summed_hours": hours(summed)})
+        for b in BUCKETS:
+            out[b].append({"idle_seconds": cap, "hours": hours(sums[b])})
+    span = events[-1][0] - events[0][0] if events else 0
+    return out, hours(span)
+
+
+def apply(record, intervals, policy):
+    """Resolve the final start and fill the active-time fields of one record (in place)."""
+    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
+    bound = policy["interruption_bound_seconds"]["illustration"]
+    flags = {f for f in record["quality_flags"] if f not in ("pre-claim", "start=first-commit", "start=transcript")}
+    first = min((whole(i["start"]) for i in intervals), default=None)
+    if first is not None and first < whole(record["start_at"]):
+        record["start_at"], record["start_kind"] = iso(first), TRANSCRIPT_START
+    if whole(record["start_at"]) < whole(record["claim_created_at"]):
+        flags.add("pre-claim")
+    if record["start_kind"] == "first_commit_of_linked_pull_request":
+        flags.add("start=first-commit")
+    if record["start_kind"] == TRANSCRIPT_START:
+        flags.add("start=transcript")
+    end = record["end_at"]
+    record["elapsed_hours"] = records.hours_between(record["start_at"], end) if end else None
+    null_list = [{"idle_seconds": T, "union_hours": None, "summed_hours": None} for T in thresholds]
+    null_buckets = [{"idle_seconds": T, "hours": None} for T in thresholds]
+    result = {"active_hours_by_threshold": null_list, "event_span_hours": None,
+              **{f"{b}_hours_by_threshold": null_buckets for b in BUCKETS}}
+    coverage = "unavailable"
+    if end is not None:
+        s, e = whole(record["start_at"]), whole(end)
+        coverage = coverage_of(event_stream(intervals, s, e), s, e, min(thresholds)) if e >= s else "unavailable"
+        if coverage == "complete":
+            measured, span = measure(intervals, s, e, thresholds, bound)
+            result = {"active_hours_by_threshold": measured["active"], "event_span_hours": span,
+                      **{f"{b}_hours_by_threshold": measured[b] for b in BUCKETS}}
+    record.update(result)
+    record["active_coverage"] = coverage
+    record["quality_flags"] = sorted(flags)
+    return record
diff --git a/.dev/estimation/tools/test_active_time.py b/.dev/estimation/tools/test_active_time.py
new file mode 100644
index 000000000..f9a8d894a
--- /dev/null
+++ b/.dev/estimation/tools/test_active_time.py
@@ -0,0 +1,204 @@
+import json
+from decimal import Decimal
+from pathlib import Path
+
+from tools import active_time as at
+from tools import adapters
+
+POLICY = json.loads((Path(__file__).resolve().parents[1] / "policy.json").read_text())
+KEY = "ironbellyorg/ironclaude#1"
+THRESHOLDS = POLICY["idle_thresholds_seconds"]["illustration"]  # 300, 900, 1800
+B = POLICY["interruption_bound_seconds"]["illustration"]  # 7200
+
+
+def t(hms, day="2026-01-01"):
+    return f"{day}T{hms}Z"
+
+
+def iv(start, end, session="s1", prev="user", nxt="assistant"):
+    return adapters.make_interval("transcript", KEY, t(start), t(end), session, "main", prev, nxt, session, session)
+
+
+def rec(start="10:00:00", end="10:15:00", kind="claim_comment", claim="10:00:00", flags=()):
+    return {"start_at": t(start), "start_kind": kind, "claim_created_at": t(claim), "end_at": t(end) if end else None,
+            "quality_flags": list(flags), "elapsed_hours": None}
+
+
+def run(record, intervals):
+    return at.apply(record, intervals, POLICY)
+
+
+def sec(entries, field):
+    return {e["idle_seconds"]: (None if e[field] is None else at.to_seconds(e[field])) for e in entries}
+
+
+def test_two_overlapping_sessions_give_the_union_as_active_time_and_the_sum_as_agent_hours():
+    r = run(rec(), [iv("10:00:00", "10:10:00", "A"), iv("10:05:00", "10:15:00", "B")])
+    assert r["active_coverage"] == "complete"
+    by = {e["idle_seconds"]: e for e in r["active_hours_by_threshold"]}
+    assert at.to_seconds(by[900]["union_hours"]) == 900   # events 0, 300, 600, 900: three gaps of 300
+    assert at.to_seconds(by[900]["summed_hours"]) == 1200  # 600 + 600, the overlap counted twice
+    assert by[900]["union_hours"] == Decimal("0.250000") and by[900]["summed_hours"] == Decimal("0.333333")
+
+
+def test_a_gap_longer_than_t_adds_exactly_t_and_a_gap_equal_to_t_adds_t():
+    long = run(rec(end="10:33:20"), [iv("10:00:00", "10:33:20")])  # one gap of 2000 s
+    assert sec(long["active_hours_by_threshold"], "union_hours") == {300: 300, 900: 900, 1800: 1800}
+    equal = run(rec(end="10:15:00"), [iv("10:00:00", "10:15:00")])  # one gap of exactly 900 s
+    assert sec(equal["active_hours_by_threshold"], "union_hours")[900] == 900
+    assert sec(equal["active_hours_by_threshold"], "union_hours")[300] == 300
+
+
+def test_thresholds_in_the_record_equal_the_policy_list():
+    for r in (run(rec(), [iv("10:00:00", "10:15:00")]), run(rec(), []), run(rec(end=None), [])):
+        for field in ("active_hours_by_threshold", "human_wait_hours_by_threshold", "interruption_hours_by_threshold",
+                      "downtime_hours_by_threshold", "other_idle_hours_by_threshold"):
+            assert [e["idle_seconds"] for e in r[field]] == THRESHOLDS
+
+
+def test_partial_coverage_keeps_every_authoritative_value_null():
+    r = run(rec(start="09:00:00", end="12:00:00", claim="09:00:00"), [iv("10:00:00", "10:05:00")])
+    assert r["active_coverage"] == "partial"
+    assert all(e["union_hours"] is None and e["summed_hours"] is None for e in r["active_hours_by_threshold"])
+    for field in ("human_wait", "interruption", "downtime", "other_idle"):
+        assert all(e["hours"] is None for e in r[f"{field}_hours_by_threshold"])
+    assert r["event_span_hours"] is None
+
+
+def test_coverage_needs_the_events_within_one_threshold_of_both_ends():
+    ok = run(rec(start="10:00:00", end="10:20:00"), [iv("10:04:00", "10:15:00")])  # 240 s and 300 s from the ends
+    assert ok["active_coverage"] == "complete"
+    late_start = run(rec(start="10:00:00", end="10:20:00"), [iv("10:05:01", "10:15:00")])  # 301 s after the start
+    assert late_start["active_coverage"] == "partial"
+    early_end = run(rec(start="10:00:00", end="10:20:00"), [iv("10:04:00", "10:14:59")])  # 301 s before the end
+    assert early_end["active_coverage"] == "partial"
+
+
+def test_a_record_with_no_sessions_is_unavailable_and_no_value_is_substituted():
+    r = run(rec(), [])
+    assert r["active_coverage"] == "unavailable" and r["event_span_hours"] is None
+    assert all(e["union_hours"] is None for e in r["active_hours_by_threshold"])
+    assert r["elapsed_hours"] == Decimal("0.250000")  # elapsed time is its own field, not an active figure
+
+
+def test_an_unknown_end_is_unavailable_and_elapsed_is_null():
+    r = run(rec(end=None), [iv("10:00:00", "10:15:00")])
+    assert r["active_coverage"] == "unavailable" and r["elapsed_hours"] is None
+
+
+def test_a_first_transcript_event_before_the_claim_becomes_the_start():
+    r = run(rec(start="10:00:00", claim="10:00:00", end="12:00:00"), [iv("09:00:00", "09:05:00"), iv("11:55:00", "12:00:00")])
+    assert r["start_at"] == t("09:00:00") and r["start_kind"] == "first_attributed_transcript_event"
+    assert r["elapsed_hours"] == Decimal("3.000000")
+    assert {"pre-claim", "start=transcript"} <= set(r["quality_flags"])
+
+
+def test_a_transcript_event_after_the_provisional_start_does_not_move_it_and_a_tie_keeps_the_listed_first():
+    r = run(rec(), [iv("10:00:00", "10:15:00")])  # the transcript starts exactly at the claim
+    assert r["start_kind"] == "claim_comment" and "pre-claim" not in r["quality_flags"]
+    later = run(rec(), [iv("10:02:00", "10:15:00")])
+    assert later["start_at"] == t("10:00:00") and later["start_kind"] == "claim_comment"
+
+
+def test_no_transcript_and_a_first_commit_before_the_claim_gives_start_first_commit():
+    r = run(rec(start="09:00:00", kind="first_commit_of_linked_pull_request", claim="10:00:00", end="11:00:00"), [])
+    assert r["start_kind"] == "first_commit_of_linked_pull_request"
+    assert {"pre-claim", "start=first-commit"} <= set(r["quality_flags"])
+    assert r["active_coverage"] == "unavailable"
+
+
+def test_stale_start_flags_are_recomputed():
+    r = run(rec(flags=["pre-claim", "start=first-commit", "close-only"]), [iv("10:00:00", "10:15:00")])
+    assert r["quality_flags"] == ["close-only"]
+
+
+# ---- overhead buckets ----
+
+def buckets(record):
+    return {b: sec(record[f"{b}_hours_by_threshold"], "hours") for b in at.BUCKETS}
+
+
+def test_a_gap_in_another_session_goes_to_downtime():
+    r = run(rec(end="12:01:00"), [iv("10:00:00", "10:01:00", "s1"), iv("12:00:00", "12:01:00", "s2")])
+    assert r["active_coverage"] == "complete"
+    b = buckets(r)
+    assert b["downtime"][300] == 7140 - 300 and b["human_wait"][300] == b["interruption"][300] == 0
+
+
+def test_a_gap_longer_than_the_bound_goes_to_interruption():
+    r = run(rec(end="13:01:00"), [iv("10:00:00", "10:01:00", nxt="assistant"), iv("13:00:00", "13:01:00")])
+    gap = 3 * 3600 - 60
+    assert gap > B and buckets(r)["interruption"][900] == gap - 900 and buckets(r)["human_wait"][900] == 0
+
+
+def test_an_assistant_event_followed_by_a_user_event_within_the_bound_is_human_wait():
+    r = run(rec(end="10:21:00"), [iv("10:00:00", "10:01:00", prev="user", nxt="assistant"),
+                                  iv("10:01:00", "10:21:00", prev="assistant", nxt="user")])
+    b = buckets(r)
+    assert b["human_wait"] == {300: 1200 - 300, 900: 1200 - 900, 1800: 0}
+    assert b["other_idle"][300] == 0 and b["downtime"][300] == 0
+
+
+def test_any_other_excess_goes_to_other_idle():
+    r = run(rec(end="10:21:00"), [iv("10:00:00", "10:01:00", prev="assistant", nxt="user"),
+                                  iv("10:01:00", "10:21:00", prev="user", nxt="assistant")])
+    assert buckets(r)["other_idle"][300] == 1200 - 300 and buckets(r)["human_wait"][300] == 0
+
+
+def test_a_gap_of_at_most_t_adds_nothing_to_any_bucket():
+    r = run(rec(end="10:15:00"), [iv("10:00:00", "10:15:00", prev="assistant", nxt="user")])
+    assert all(buckets(r)[b][900] == 0 for b in at.BUCKETS)  # the gap is exactly 900 s at T = 900
+    assert buckets(r)["human_wait"][300] == 600
+
+
+def fixture_with_everything():
+    return rec(start="10:00:00", end="16:30:00", claim="10:00:00"), [
+        iv("10:00:00", "10:01:00", "s1", "user", "assistant"),
+        iv("10:01:00", "10:25:41", "s1", "assistant", "user"),   # a human wait
+        iv("10:25:41", "10:26:00", "s1", "user", "assistant"),
+        iv("11:00:07", "11:03:33", "s2", "user", "assistant"),   # another session: downtime in between
+        iv("14:00:00", "14:00:29", "s2", "user", "assistant"),   # a long gap: an interruption
+        iv("16:29:31", "16:30:00", "s2", "user", "assistant"),
+    ]
+
+
+def test_event_span_equals_active_plus_the_four_buckets_in_whole_seconds_at_each_threshold():
+    record, intervals = fixture_with_everything()
+    r = run(record, intervals)
+    assert r["active_coverage"] == "complete"
+    span = at.to_seconds(r["event_span_hours"])
+    assert span == 6 * 3600 + 30 * 60
+    for i, cap in enumerate(THRESHOLDS):
+        total = at.to_seconds(r["active_hours_by_threshold"][i]["union_hours"]) + sum(
+            at.to_seconds(r[f"{b}_hours_by_threshold"][i]["hours"]) for b in at.BUCKETS)
+        assert total == span, cap
+
+
+def test_the_identity_is_not_checked_in_rounded_hours_because_that_can_fail_on_correct_data():
+    # three fields of 1000 s each print as 0.277778 h; their hour sum 0.833334 differs from 3000 s = 0.833333 h
+    parts = [at.hours(1000)] * 3
+    assert sum(parts) != at.hours(3000)
+    assert sum(at.to_seconds(p) for p in parts) == at.to_seconds(at.hours(3000)) == 3000
+
+
+def test_partial_and_unavailable_records_have_null_event_span_and_buckets():
+    for r in (run(rec(start="09:00:00", end="12:00:00", claim="09:00:00"), [iv("10:00:00", "10:05:00")]), run(rec(), [])):
+        assert r["event_span_hours"] is None
+        for b in at.BUCKETS:
+            assert all(e["hours"] is None for e in r[f"{b}_hours_by_threshold"])
+
+
+def test_an_interval_straddling_the_window_edge_is_not_counted_in_summed_hours():
+    r = run(rec(start="10:00:00", end="10:20:00"), [iv("10:00:00", "10:10:00"), iv("10:19:00", "10:25:00")])
+    by = {e["idle_seconds"]: e for e in r["active_hours_by_threshold"]}
+    assert r["active_coverage"] == "complete"
+    assert at.to_seconds(by[1800]["summed_hours"]) == 600  # only the first interval lies inside the window
+    assert at.to_seconds(by[1800]["union_hours"]) == 600 + 540  # events at 10:00, 10:10 and 10:19
+
+
+def test_load_intervals_groups_the_file_by_issue(tmp_path):
+    path = tmp_path / "i.jsonl"
+    other = dict(iv("10:00:00", "10:01:00"), issue_key="x/y#2")
+    path.write_text("\n".join(json.dumps(i) for i in (iv("10:00:00", "10:01:00"), other)) + "\n")
+    grouped = at.load_intervals(path)
+    assert sorted(grouped) == [KEY, "x/y#2"] and len(grouped[KEY]) == 1
diff --git a/.dev/estimation/tools/build_dataset.py b/.dev/estimation/tools/build_dataset.py
new file mode 100644
index 000000000..ea3e347bc
--- /dev/null
+++ b/.dev/estimation/tools/build_dataset.py
@@ -0,0 +1,213 @@
+"""Build dataset.jsonl, rejects.jsonl and manifest.json from the acquired raw pages (no network).
+
+Run from the repository root: ``uv run python .dev/estimation/tools/build_dataset.py``.
+
+Outputs go to ``dataset/pending/`` (public repositories, committed) and ``local/pending/`` (per-record data of
+non-public repositories, never committed). The builder refuses to run unless ``policy.json`` still matches the
+last line of ``policy-hash.txt``. Tasks 8 and 11 reuse ``run`` (with their own inputs and ``postprocess``) and
+``snapshot_id``; ``snapshot_id`` in the manifest stays null until a task finalizes the snapshot.
+"""
+from __future__ import annotations
+
+import hashlib
+import json
+import sys
+from decimal import Decimal
+from pathlib import Path
+
+try:
+    from tools import active_time, records, visibility
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import active_time, records, visibility
+
+EXTRACTOR_VERSION = "build_dataset-1/records-1"
+CHECKOUT_REPO = "IronbellyOrg/IronClaude"  # the repository this checkout holds (its .dev/issues summaries are cross-checks)
+
+
+class BuildError(Exception):
+    """Base class of named build stops."""
+
+
+class PolicyMismatch(BuildError):
+    """policy.json is missing or differs from the last line of policy-hash.txt."""
+
+
+def sha256_bytes(data):
+    return hashlib.sha256(data).hexdigest()
+
+
+def check_policy(root):
+    """Return (policy dict, policy sha256, last policy-hash.txt line); refuse on any mismatch."""
+    root = Path(root)
+    policy_path, hash_path = root / "policy.json", root / "policy-hash.txt"
+    if not policy_path.is_file():
+        raise PolicyMismatch(f"{policy_path} is missing; the build refuses to run")
+    if not hash_path.is_file():
+        raise PolicyMismatch(f"{hash_path} is missing; the build refuses to run")
+    lines = [ln for ln in hash_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
+    if not lines:
+        raise PolicyMismatch(f"{hash_path} holds no line")
+    actual = sha256_bytes(policy_path.read_bytes())
+    if lines[-1].split(" ", 1)[0] != actual:
+        raise PolicyMismatch(
+            f"policy.json (sha256 {actual}) differs from the last line of policy-hash.txt; "
+            "append a line with the reason for the change, then build again")
+    return json.loads(policy_path.read_text(encoding="utf-8")), actual, lines[-1]
+
+
+def dumps(obj, order=None):
+    """Deterministic compact JSON: ``order`` fixes the top-level key order, other dicts sort their keys.
+
+    Decimals print as plain numbers; a float is an error (every number is an int or a Decimal).
+    """
+    if obj is None:
+        return "null"
+    if isinstance(obj, bool):
+        return "true" if obj else "false"
+    if isinstance(obj, int):
+        return str(obj)
+    if isinstance(obj, Decimal):
+        return format(obj, "f")
+    if isinstance(obj, float):
+        raise BuildError(f"float in a record: {obj!r}")
+    if isinstance(obj, str):
+        return json.dumps(obj, ensure_ascii=False)
+    if isinstance(obj, (list, tuple)):
+        return "[" + ",".join(dumps(x) for x in obj) + "]"
+    if isinstance(obj, dict):
+        keys = order if order is not None else sorted(obj)
+        return "{" + ",".join(json.dumps(k) + ":" + dumps(obj[k]) for k in keys) + "}"
+    raise BuildError(f"cannot serialise {type(obj).__name__}")
+
+
+def jsonl(rows, order=None):
+    return "".join(dumps(r, order) + "\n" for r in rows)
+
+
+def tree_hash(folder):
+    """One hash over every stored page hash of a raw folder (``<relative path> <sha256>`` lines, sorted)."""
+    folder = Path(folder)
+    lines = sorted(f"{p.relative_to(folder).as_posix()[:-len('.sha256')]} {p.read_text().strip()}"
+                   for p in folder.rglob("*.sha256"))
+    if not lines:
+        raise BuildError(f"no stored pages under {folder}")
+    return sha256_bytes(("\n".join(lines) + "\n").encode("utf-8"))
+
+
+def file_hash(path):
+    path = Path(path)
+    return sha256_bytes(path.read_bytes()) if path.is_file() else None
+
+
+def snapshot_id(policy_line, source_hashes, interval_hash=None, registry_hash=None):
+    """First 12 hex characters of the SHA-256 of the policy line, source hashes, interval hash and registry hash."""
+    parts = [policy_line, *[f"{k}={v}" for k, v in sorted(source_hashes.items())],
+             f"intervals={interval_hash or 'none'}", f"registry={registry_hash or 'none'}"]
+    return sha256_bytes("\n".join(parts).encode("utf-8"))[:12]
+
+
+def run(root=visibility.ROOT, public_in=None, local_in=None, postprocess=None, summary_dir=".dev/issues",
+        interval_path=None, registry_path=None):
+    """Build the pending dataset. Returns the manifest dict (public part).
+
+    ``public_in`` / ``local_in`` are the folders holding ``survey.json`` + ``raw/`` and ``survey-local.json`` + ``raw/``
+    (default: the pending folders). ``interval_path`` is the transcript interval file (its hash is a snapshot source);
+    every record gets its start resolved and its active-time fields filled from it (``unavailable`` when it has no
+    intervals for the record). ``postprocess(record, repo, vis)`` may fill more fields (Task 11).
+    """
+    root = Path(root)
+    policy, policy_sha, policy_line = check_policy(root)
+    has_intervals = bool(interval_path) and Path(interval_path).is_file()
+    intervals_by_issue = active_time.load_intervals(interval_path) if has_intervals else {}
+    interval_path = interval_path if has_intervals else None
+    public_in = Path(public_in or visibility.pending_root(visibility.PUBLIC, root))
+    local_in = Path(local_in or visibility.pending_root(visibility.NON_PUBLIC, root))
+    survey_path, local_survey = public_in / "survey.json", local_in / "survey-local.json"
+    survey = json.loads(survey_path.read_text(encoding="utf-8"))
+    vis_of = {r["repository"]: r["visibility"] for r in survey["repositories"]}
+    per_side = {visibility.PUBLIC: {"records": [], "ledger": []}, visibility.NON_PUBLIC: {"records": [], "ledger": []}}
+    repo_rows, source_hashes = [], {"survey.json": file_hash(survey_path)}
+    if local_survey.is_file():
+        source_hashes["survey-local.json"] = file_hash(local_survey)
+    for repo in survey["in_scope"]:
+        vis = vis_of[repo]
+        folder = (public_in if vis == visibility.PUBLIC else local_in) / "raw" / repo.replace("/", "__")
+        numbers = records.read_survey_numbers(repo, vis, survey_path, local_survey)
+        out = records.build(repo, folder, numbers, policy,
+                            summary_dir=summary_dir if repo == CHECKOUT_REPO else None)
+        for rec in out["records"]:
+            active_time.apply(rec, intervals_by_issue.get(rec["record_key"], []), policy)
+            if postprocess is not None:
+                postprocess(rec, repo, vis)
+        per_side[vis]["records"] += out["records"]
+        per_side[vis]["ledger"] += out["ledger"]
+        repo_rows.append({"repository": repo, "visibility": vis, "included": out["report"]["included"],
+                          "excluded": out["report"]["excluded"],
+                          "claimed_acquired_not_listed": len(out["report"]["claimed_acquired_not_listed"])})
+        source_hashes[f"raw/{repo}"] = tree_hash(folder)
+        summaries = sorted(f"{s['locator']} {s['content_hash']}" for rec in out["records"]
+                           for s in rec["sources"] if s["kind"] == "issue_summary_file")
+        if summaries:  # the summary files of this checkout that records.build read as a cross-check
+            source_hashes[f"issue-summaries/{repo}"] = sha256_bytes(("\n".join(summaries) + "\n").encode("utf-8"))
+    included = sum(r["included"] for r in repo_rows)
+    excluded = sum(r["excluded"] for r in repo_rows)
+    if included + excluded == 0:
+        raise records.PopulationGuardError("the run holds no included and no excluded records")
+    interval_hash = file_hash(interval_path) if interval_path else None
+    registry_hash = file_hash(registry_path) if registry_path else None
+    queries = {}
+    for name, folder in (("queries.json", public_in), ("queries-local.json", local_in)):
+        if (folder / name).is_file():
+            queries.update(json.loads((folder / name).read_text(encoding="utf-8")))
+    manifest = {
+        "schema_version": records.SCHEMA_VERSION, "snapshot_id": None, "extractor_version": EXTRACTOR_VERSION,
+        "policy_sha256": policy_sha, "policy_line": policy_line,
+        "gap_rule": policy["gap_rule"]["rule"], "idle_thresholds_seconds": policy["idle_thresholds_seconds"]["illustration"],
+        "source_hashes": dict(sorted(source_hashes.items())), "transcript_interval_sha256": interval_hash,
+        "registry_sha256": registry_hash, "raw_data_captured": (survey.get("read_time") or "")[:10] or None,
+        "included": included, "excluded": excluded, "repositories": repo_rows,
+        "queries": {r: q for r, q in sorted(queries.items()) if vis_of.get(r) == visibility.PUBLIC},
+    }
+    pending = {visibility.PUBLIC: visibility.pending_root(visibility.PUBLIC, root),
+               visibility.NON_PUBLIC: visibility.pending_root(visibility.NON_PUBLIC, root)}
+    for vis, side in per_side.items():
+        recs = sorted(side["records"], key=lambda r: r["record_key"])
+        records.validate_dataset(recs)
+        ledger = sorted(side["ledger"], key=lambda e: (e["record_key"], e["kind"], e["reason"]))
+        visibility.write_record(vis, pending[vis] / "dataset.jsonl", jsonl(recs, records.FIELDS), root)
+        visibility.write_record(vis, pending[vis] / "rejects.jsonl",
+                                jsonl(ledger, ("record_key", "kind", "reason", "detail", "locator")), root)
+    visibility.write_record(visibility.PUBLIC, pending[visibility.PUBLIC] / "manifest.json",
+                            json.dumps(manifest, indent=2, sort_keys=True) + "\n", root)
+    local_queries = {r: q for r, q in sorted(queries.items()) if vis_of.get(r) != visibility.PUBLIC}
+    visibility.write_record(visibility.NON_PUBLIC, pending[visibility.NON_PUBLIC] / "manifest-local.json",
+                            json.dumps({"queries": local_queries}, indent=2, sort_keys=True) + "\n", root)
+    return manifest
+
+
+def finalize(root=visibility.ROOT):
+    """Compute the snapshot identifier, write it into the manifests and move both pending roots to folders named by it."""
+    root = Path(root)
+    public_pending = visibility.pending_root(visibility.PUBLIC, root)
+    local_pending = visibility.pending_root(visibility.NON_PUBLIC, root)
+    manifest = json.loads((public_pending / "manifest.json").read_text(encoding="utf-8"))
+    sid = snapshot_id(manifest["policy_line"], manifest["source_hashes"], manifest["transcript_interval_sha256"],
+                      manifest["registry_sha256"])
+    manifest["snapshot_id"] = sid
+    visibility.write_record(visibility.PUBLIC, public_pending / "manifest.json",
+                            json.dumps(manifest, indent=2, sort_keys=True) + "\n", root)
+    local_path = local_pending / "manifest-local.json"
+    if local_path.is_file():
+        local = json.loads(local_path.read_text(encoding="utf-8"))
+        local["snapshot_id"] = sid
+        visibility.write_record(visibility.NON_PUBLIC, local_path, json.dumps(local, indent=2, sort_keys=True) + "\n", root)
+    visibility.finalize(sid, root)
+    return sid
+
+
+if __name__ == "__main__":
+    interval = visibility.pending_root(visibility.NON_PUBLIC, visibility.ROOT) / "transcript-intervals.jsonl"
+    result = run(interval_path=interval)
+    print(f"included {result['included']}, excluded {result['excluded']}; manifest policy {result['policy_sha256'][:12]}")
+    print(f"snapshot {finalize()}")
diff --git a/.dev/estimation/tools/test_build_dataset.py b/.dev/estimation/tools/test_build_dataset.py
new file mode 100644
index 000000000..7acd10bca
--- /dev/null
+++ b/.dev/estimation/tools/test_build_dataset.py
@@ -0,0 +1,284 @@
+import json
+import shutil
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+
+from tools import acquire, adapters, records
+from tools import build_dataset as bd
+from tools.test_records import REPO, claim, issue, make_raw, pr
+
+POLICY_SRC = Path(__file__).resolve().parents[1] / "policy.json"
+PLAIN = {"id": 12, "created_at": "2026-01-01T01:00:00Z", "updated_at": "2026-01-01T01:00:00Z", "body": "hello",
+         "user": {"type": "User"}}  # a comment without the claim marker: issue 2 is excluded as unclaimed
+
+
+def prepare(tmp_path, visibility="public", issues=None, comments=None, pulls=None, listed=(1,)):
+    """A root with policy files, a synthetic raw folder and a survey that lists it."""
+    issues = issues if issues is not None else [issue(1), issue(2)]
+    comments = comments if comments is not None else {1: [claim(11)], 2: [PLAIN]}
+    pulls = pulls if pulls is not None else [pr(10, ref="issue-1")]
+    make_raw(tmp_path, issues, comments, pulls)
+    root = tmp_path / "estimation"
+    shutil.copy(POLICY_SRC, root / "policy.json")
+    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
+    (root / "policy-hash.txt").write_text(f"{digest} initial freeze\n")
+    survey = {"in_scope": [REPO], "read_time": "2026-11-30T12:00:00Z",
+              "repositories": [{"repository": REPO, "visibility": visibility, "claim_issue_numbers": list(listed)}]}
+    if visibility == "public":
+        (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
+    else:
+        raw_src = root / "dataset" / "pending" / "raw"
+        (root / "local" / "pending").mkdir(parents=True)
+        shutil.move(str(raw_src), str(root / "local" / "pending" / "raw"))
+        (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
+        (root / "local" / "pending" / "survey-local.json").write_text(json.dumps(survey))
+    return root
+
+
+def outputs(root):
+    files = {}
+    for side in ("dataset", "local"):
+        for name in ("dataset.jsonl", "rejects.jsonl", "manifest.json", "manifest-local.json"):
+            p = root / side / "pending" / name
+            if p.is_file():
+                files[f"{side}/{name}"] = p.read_bytes()
+    return files
+
+
+def build(root, **kw):
+    return bd.run(root, summary_dir=None, **kw)
+
+
+def test_two_builds_of_the_same_inputs_are_byte_identical(tmp_path):
+    root = prepare(tmp_path)
+    build(root)
+    first = outputs(root)
+    build(root)
+    assert outputs(root) == first
+    other = prepare(tmp_path / "again")
+    build(other)
+    assert outputs(other) == first  # independent of where and when the build runs
+    assert {"dataset/dataset.jsonl", "dataset/rejects.jsonl", "dataset/manifest.json"} <= set(first)
+
+
+def test_stored_raw_pages_match_their_hashes(tmp_path):
+    root = prepare(tmp_path)
+    build(root)
+    folder = root / "dataset" / "pending" / "raw" / REPO.replace("/", "__")
+    assert acquire.load_pages(folder, "comments", "comments-1-")  # raises on a hash mismatch
+    assert bd.tree_hash(folder) == build(root)["source_hashes"][f"raw/{REPO}"]
+
+
+def test_outputs_have_one_final_newline_no_trailing_spaces_and_ordered_keys(tmp_path):
+    root = prepare(tmp_path, issues=[issue(2), issue(1)])
+    build(root)
+    for name, data in outputs(root).items():
+        if not data:  # an empty ledger is an empty file
+            continue
+        assert data.endswith(b"\n") and not data.endswith(b"\n\n"), name
+        assert all(not line.endswith((b" ", b"\t")) for line in data.split(b"\n")), name
+    lines = (root / "dataset/pending/dataset.jsonl").read_text().splitlines()
+    rows = [json.loads(ln) for ln in lines]
+    assert [r["record_key"] for r in rows] == sorted(r["record_key"] for r in rows)
+    assert list(rows[0]) == list(records.FIELDS)
+    assert '"elapsed_hours":14.000000' in lines[0]
+
+
+def test_decimals_print_as_plain_numbers_and_a_float_is_refused():
+    assert bd.dumps({"a": Decimal("14.000000"), "b": Decimal("0.5")}) == '{"a":14.000000,"b":0.5}'
+    with pytest.raises(bd.BuildError):
+        bd.dumps({"a": 1.5})
+
+
+def test_the_manifest_holds_policy_rule_thresholds_hashes_counts_and_a_null_snapshot_id(tmp_path):
+    root = prepare(tmp_path)
+    manifest = build(root)
+    on_disk = json.loads((root / "dataset/pending/manifest.json").read_text())
+    assert on_disk == manifest
+    policy = json.loads(POLICY_SRC.read_text())
+    assert manifest["policy_sha256"] == bd.sha256_bytes(POLICY_SRC.read_bytes())
+    assert manifest["gap_rule"] == "min(gap, T)" and manifest["idle_thresholds_seconds"] == [300, 900, 1800]
+    assert manifest["idle_thresholds_seconds"] == policy["idle_thresholds_seconds"]["illustration"]
+    assert manifest["snapshot_id"] is None and manifest["extractor_version"] == bd.EXTRACTOR_VERSION
+    assert manifest["included"] == 1 and manifest["excluded"] == 1 and manifest["raw_data_captured"] == "2026-11-30"
+    assert set(manifest["source_hashes"]) == {"survey.json", f"raw/{REPO}"}
+    assert manifest["transcript_interval_sha256"] is None and manifest["registry_sha256"] is None
+    assert not any(k in manifest for k in ("built_at", "created_at", "run_time", "timestamp"))
+
+
+def test_the_summary_files_a_record_cross_checks_are_in_the_source_hashes(tmp_path):
+    root = prepare(tmp_path)
+    summaries = tmp_path / "issues"
+    (summaries / "1").mkdir(parents=True)
+    summary = summaries / "1" / "issue-summary.md"
+    summary.write_text("- Effort estimate: 8 hours\n")
+    first = bd.run(root, summary_dir=summaries)
+    key = f"issue-summaries/{REPO}"
+    assert key in first["source_hashes"]
+    summary.write_text("- Effort estimate: 6 hours\n")  # an edited summary changes the records, so it must change the hashes
+    second = bd.run(root, summary_dir=summaries)
+    assert second["source_hashes"][key] != first["source_hashes"][key]
+    ids = [bd.snapshot_id(m["policy_line"], m["source_hashes"]) for m in (first, second)]
+    assert ids[0] != ids[1]
+    assert key not in build(root)["source_hashes"]  # no summary read, no entry
+
+
+def test_the_builder_refuses_without_policy_json(tmp_path):
+    root = prepare(tmp_path)
+    (root / "policy.json").unlink()
+    with pytest.raises(bd.PolicyMismatch, match="missing"):
+        build(root)
+    assert "dataset/dataset.jsonl" not in outputs(root)
+
+
+def test_the_builder_refuses_after_an_edit_and_runs_after_a_line_with_a_reason_is_appended(tmp_path):
+    root = prepare(tmp_path)
+    build(root)
+    policy = json.loads((root / "policy.json").read_text())
+    policy["acquisition_retry_bound"]["illustration"] = 4
+    (root / "policy.json").write_text(json.dumps(policy, indent=2) + "\n")
+    with pytest.raises(bd.PolicyMismatch, match="differs from the last line"):
+        build(root)
+    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
+    with (root / "policy-hash.txt").open("a") as fh:
+        fh.write(f"{digest} retry bound changed to 4\n")
+    assert build(root)["policy_sha256"] == digest
+
+
+def test_the_snapshot_identifier_depends_on_every_input():
+    base = dict(policy_line="aaa initial freeze", source_hashes={"survey.json": "s1", "raw/x": "r1"})
+    one = bd.snapshot_id(**base)
+    assert len(one) == 12 and all(c in "0123456789abcdef" for c in one)
+    assert bd.snapshot_id(**base) == one
+    assert bd.snapshot_id(**base, registry_hash="reg1") != one                       # a changed registry hash
+    assert bd.snapshot_id(**base, registry_hash="reg1") != bd.snapshot_id(**base, registry_hash="reg2")
+    assert bd.snapshot_id(**base, interval_hash="iv1") != one                        # a transcript interval file
+    assert bd.snapshot_id(**base, interval_hash="iv1") != bd.snapshot_id(**base, interval_hash="iv2")
+    assert bd.snapshot_id(**{**base, "policy_line": "aaa changed the floor"}) != one  # last policy-hash.txt line
+    assert bd.snapshot_id(**{**base, "source_hashes": {"survey.json": "s1", "raw/x": "r2"}}) != one
+
+
+def test_a_manifest_carries_the_inputs_the_snapshot_identifier_is_computed_from(tmp_path):
+    root = prepare(tmp_path)
+    interval = tmp_path / "intervals.jsonl"
+    interval.write_text('{"issue_key": "x/y#1"}\n')
+    registry = tmp_path / "subsystems.json"
+    registry.write_text("{}\n")
+    plain = build(root)
+    full = build(root, interval_path=interval, registry_path=registry)
+    assert full["transcript_interval_sha256"] == bd.file_hash(interval) and full["registry_sha256"] == bd.file_hash(registry)
+    ids = {bd.snapshot_id(m["policy_line"], m["source_hashes"], m["transcript_interval_sha256"], m["registry_sha256"])
+           for m in (plain, full)}
+    assert len(ids) == 2
+
+
+def test_a_non_public_repository_writes_its_records_under_local_and_the_committed_manifest_holds_counts_only(tmp_path):
+    root = prepare(tmp_path, visibility="non_public")
+    manifest = build(root)
+    local_rows = (root / "local/pending/dataset.jsonl").read_text().splitlines()
+    assert len(local_rows) == 1 and json.loads(local_rows[0])["issue_number"] == 1
+    assert (root / "dataset/pending/dataset.jsonl").read_text() == ""
+    assert (root / "dataset/pending/rejects.jsonl").read_text() == ""
+    assert "no-claim-comment" in (root / "local/pending/rejects.jsonl").read_text()
+    committed = (root / "dataset/pending/manifest.json").read_text()
+    assert manifest["repositories"] == [{"repository": REPO, "visibility": "non_public", "included": 1, "excluded": 1,
+                                         "claimed_acquired_not_listed": 0}]
+    assert "claim-comment" not in committed and manifest["queries"] == {}
+
+
+def interval_file(tmp_path, rows):
+    path = tmp_path / "transcript-intervals.jsonl"
+    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
+    return path
+
+
+def intervals_for_issue_1():
+    # the claim is at 2026-01-01T10:00:00Z and the pull request merges at 2026-01-02T00:00:00Z (14 h)
+    def one(start, end):
+        return adapters.make_interval("transcript", REPO.lower() + "#1", start, end, "s1", "main", "user", "assistant")
+    return [one("2026-01-01T10:00:00Z", "2026-01-01T10:10:00Z"), one("2026-01-01T23:50:00Z", "2026-01-02T00:00:00Z")]
+
+
+def test_records_carry_active_hours_for_every_policy_threshold_and_a_coverage_value(tmp_path):
+    root = prepare(tmp_path)
+    manifest = build(root, interval_path=interval_file(tmp_path, intervals_for_issue_1()))
+    rows = [json.loads(ln) for ln in (root / "dataset/pending/dataset.jsonl").read_text().splitlines()]
+    assert rows
+    for row in rows:
+        assert [e["idle_seconds"] for e in row["active_hours_by_threshold"]] == manifest["idle_thresholds_seconds"]
+        assert row["active_coverage"] in ("complete", "partial", "unavailable")
+    assert rows[0]["active_coverage"] == "complete" and rows[0]["event_span_hours"] == 14.0
+    assert len(manifest["transcript_interval_sha256"]) == 64
+
+
+def test_the_rebuild_with_an_interval_file_is_byte_identical(tmp_path):
+    root = prepare(tmp_path)
+    intervals = interval_file(tmp_path, intervals_for_issue_1())
+    build(root, interval_path=intervals)
+    first = outputs(root)
+    build(root, interval_path=intervals)
+    assert outputs(root) == first
+
+
+def test_finalize_moves_both_pending_roots_into_folders_named_by_the_identifier(tmp_path):
+    root = prepare(tmp_path)
+    intervals = root / "local" / "pending" / "transcript-intervals.jsonl"
+    intervals.parent.mkdir(parents=True, exist_ok=True)
+    intervals.write_text("".join(json.dumps(r) + "\n" for r in intervals_for_issue_1()))
+    manifest = build(root, interval_path=intervals)
+    expected = bd.snapshot_id(manifest["policy_line"], manifest["source_hashes"], manifest["transcript_interval_sha256"],
+                              manifest["registry_sha256"])
+    sid = bd.finalize(root)
+    assert sid == expected and len(sid) == 12
+    assert not (root / "dataset" / "pending").exists() and not (root / "local" / "pending").exists()
+    stored = json.loads((root / "dataset" / sid / "manifest.json").read_text())
+    assert stored["snapshot_id"] == sid
+    assert (root / "local" / sid / "transcript-intervals.jsonl").is_file()  # the interval file moves with the snapshot
+    assert json.loads((root / "local" / sid / "manifest-local.json").read_text())["snapshot_id"] == sid
+
+
+def test_an_identifier_folder_that_exists_is_never_overwritten(tmp_path):
+    root = prepare(tmp_path)
+    build(root)
+    sid = bd.finalize(root)
+    again = prepare(tmp_path / "again")
+    build(again)
+    (again / "dataset" / sid).mkdir()
+    with pytest.raises(Exception, match="already exists"):
+        bd.finalize(again)
+
+
+def test_an_empty_population_stops_the_run(tmp_path):
+    root = tmp_path / "estimation"
+    store = acquire.Store(root, {REPO: "public"})
+    for kind, name, data in (("issues", "issues-p001", []), ("pulls", "pulls-list-p001", []),
+                             ("index", "index", {"closed_issues": [], "claimed_issues": {}, "pull_requests": {}})):
+        store.put(REPO, kind, name, data)
+    shutil.copy(POLICY_SRC, root / "policy.json")
+    (root / "policy-hash.txt").write_text(f"{bd.sha256_bytes(POLICY_SRC.read_bytes())} initial freeze\n")
+    survey = {"in_scope": [REPO], "repositories": [{"repository": REPO, "visibility": "public", "claim_issue_numbers": []}]}
+    (root / "dataset/pending/survey.json").write_text(json.dumps(survey))
+    with pytest.raises(records.PopulationGuardError):
+        build(root)
+
+
+def test_postprocess_is_applied_before_the_records_are_written(tmp_path):
+    root = prepare(tmp_path)
+
+    def fill(rec, repo, vis):
+        rec["subsystems"] = ["demo"]
+
+    build(root, postprocess=fill)
+    row = json.loads((root / "dataset/pending/dataset.jsonl").read_text().splitlines()[0])
+    assert row["subsystems"] == ["demo"]
+
+
+def test_inputs_can_come_from_another_folder_for_a_rebuild(tmp_path):
+    root = prepare(tmp_path)
+    snapshot = root / "dataset" / "first"
+    shutil.copytree(root / "dataset" / "pending", snapshot)
+    shutil.rmtree(root / "dataset" / "pending")
+    out = bd.run(root, public_in=snapshot, local_in=root / "local" / "first", summary_dir=None)
+    assert out["included"] == 1 and (root / "dataset/pending/dataset.jsonl").is_file()
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t8-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t8-test.log
new file mode 100644
index 000000000..8e43975bb
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t8-test.log
@@ -0,0 +1,20 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 179 items
+
+.dev/estimation/tools/test_acquire.py ......................             [ 12%]
+.dev/estimation/tools/test_active_time.py .....................          [ 24%]
+.dev/estimation/tools/test_build_dataset.py ..................           [ 34%]
+.dev/estimation/tools/test_gh_calls.py ..........................        [ 48%]
+.dev/estimation/tools/test_records.py .................................. [ 67%]
+..                                                                       [ 68%]
+.dev/estimation/tools/test_survey.py ...........                         [ 74%]
+.dev/estimation/tools/test_transcripts.py ...................            [ 85%]
+.dev/estimation/tools/test_visibility.py ..........................      [100%]
+
+============================= 179 passed in 1.69s ==============================
+All checks passed!
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t8-live-build.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t8-live-build.log
new file mode 100644
index 000000000..bfa3bb035
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t8-live-build.log
@@ -0,0 +1,3 @@
+included 62, excluded 229; manifest policy 449217e2938f
+snapshot 4af79006e845
+identity checked 21 failures 0
diff --git a/.dev/estimation/dataset/4af79006e845/manifest.json b/.dev/estimation/dataset/4af79006e845/manifest.json
new file mode 100644
index 000000000..94f5752ba
--- /dev/null
+++ b/.dev/estimation/dataset/4af79006e845/manifest.json
@@ -0,0 +1,77 @@
+{
+  "excluded": 229,
+  "extractor_version": "build_dataset-1/records-1",
+  "gap_rule": "min(gap, T)",
+  "idle_thresholds_seconds": [
+    300,
+    900,
+    1800
+  ],
+  "included": 62,
+  "policy_line": "449217e2938f42861f2bdaddd2d27a6ea727891c6227e606f7707f12fa3be780 initial freeze",
+  "policy_sha256": "449217e2938f42861f2bdaddd2d27a6ea727891c6227e606f7707f12fa3be780",
+  "queries": {
+    "IronbellyOrg/IronClaude": {
+      "claim_edits": [
+        "gh api graphql -f query=query { repository(owner: \"IronbellyOrg\", name: \"IronClaude\") { nameWithOwner } node(id: \"<id>\") { ... on IssueComment { databaseId userContentEdits(first: 100) { nodes { createdAt editedAt deletedAt diff } pageInfo { hasNextPage endCursor } } } } }"
+      ],
+      "comments": [
+        "gh api repos/<repo>/issues/<n>/comments --method GET -f per_page=100 -f page=<p>"
+      ],
+      "issues": [
+        "gh api repos/<repo>/issues --method GET -f per_page=100 -f page=<p> -f state=closed"
+      ],
+      "pull_commits": [
+        "gh api repos/<repo>/pulls/<n>/commits --method GET -f per_page=100 -f page=<p>"
+      ],
+      "pull_detail": [
+        "gh api repos/<repo>/pulls/<n> --method GET"
+      ],
+      "pull_files": [
+        "gh api repos/<repo>/pulls/<n>/files --method GET -f per_page=100 -f page=<p>"
+      ],
+      "pulls": [
+        "gh api repos/<repo>/pulls --method GET -f per_page=100 -f page=<p> -f state=closed"
+      ],
+      "timeline": [
+        "gh api repos/<repo>/issues/<n>/timeline --method GET -f per_page=100 -f page=<p>"
+      ]
+    }
+  },
+  "raw_data_captured": "2026-11-30",
+  "registry_sha256": null,
+  "repositories": [
+    {
+      "claimed_acquired_not_listed": 0,
+      "excluded": 85,
+      "included": 7,
+      "repository": "<non-public repository>",
+      "visibility": "non_public"
+    },
+    {
+      "claimed_acquired_not_listed": 0,
+      "excluded": 143,
+      "included": 55,
+      "repository": "IronbellyOrg/IronClaude",
+      "visibility": "public"
+    },
+    {
+      "claimed_acquired_not_listed": 0,
+      "excluded": 1,
+      "included": 0,
+      "repository": "<non-public repository>",
+      "visibility": "non_public"
+    }
+  ],
+  "schema_version": "1",
+  "snapshot_id": "4af79006e845",
+  "source_hashes": {
+    "issue-summaries/IronbellyOrg/IronClaude": "7df0f3cafc4a3c31072b83fa32c62d4239ac75a068ae4e8ca09a64b2e0e5391c",
+    "raw/<non-public repository>": "d77e64566e5b53e729e75e93f60d0a34054abf1fb56b8f6bc569c84d58935208",
+    "raw/IronbellyOrg/IronClaude": "966c00563dff35efe5b03c57b96338dd13195c3b3b6a6b188dff783d58d65ab1",
+    "raw/<non-public repository>": "70c20868ac5dc4a1f224ff11234979a4708ab716db84c5d0d158afe0d2ae7f6b",
+    "survey-local.json": "1ae0fc77fb5330db96a391bc43ac61a9154c64662850d712c141f753fff80130",
+    "survey.json": "7edd4a3bb6ecd3b2bcb42a06541b20224d7331653c7939790b65a0259bd70a1c"
+  },
+  "transcript_interval_sha256": "46db00f5b1d75ceb8deb39e363d21d87ac5ece2198d02221aaf2da78df2848ff"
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
