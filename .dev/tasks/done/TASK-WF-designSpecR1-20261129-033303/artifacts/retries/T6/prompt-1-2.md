b00d066d8f8bcc00f0a7b90dd2bd47190aec5471
Review one task for spec compliance.

Task brief: ## Task 6: Make the build reproducible and write the manifest

Depends on: Task 5

Create `.dev/estimation/tools/build_dataset.py` and `.dev/estimation/tools/test_build_dataset.py`. The entry point reads `policy.json`, runs the acquisition output through `records.py`, and writes `dataset.jsonl`, `rejects.jsonl` and `manifest.json` into the pending folder. Serialisation is deterministic: fixed key order, sorted records, numbers printed from `decimal.Decimal`, no run timestamp in any output file, one final newline and no trailing spaces. The manifest lists the policy SHA-256, the gap rule and every idle threshold copied from the policy, the source file hashes, the query texts, the extractor version, the included and excluded counts and the date the raw data was captured, and has a `snapshot_id` field that stays null until a task finalizes the snapshot. The snapshot identifier is the first 12 hexadecimal characters of the SHA-256 of the policy hash joined with the source hashes, the hash of the transcript interval file when it exists, and the registry hash (or the word `none`); Tasks 8 and 11 finalize snapshots with it (N-1) (C-003). This task builds records only; Task 8 adds the transcript intervals and finalizes the first snapshot.

Acceptance criteria:
- T6.AC1: A test that builds the same recorded inputs twice produces byte-identical `dataset.jsonl`, `rejects.jsonl` and `manifest.json`, and the stored raw JSON matches its stored hash.
- T6.AC2: `manifest.json` holds the SHA-256 of `policy.json`, the gap rule and the idle thresholds, and the builder (also used by Tasks 8 and 11) refuses to run, and says why, when `.dev/estimation/policy.json` is missing or its SHA-256 differs from the last line of `.dev/estimation/policy-hash.txt` (N-4); a test edits `policy.json` and the build refuses, and a test appends a line with a reason and the build runs (C-004).
- T6.AC3: A test shows that a changed registry hash gives a different snapshot identifier and that a changed transcript interval file gives a different one, and that two builds whose last `policy-hash.txt` lines differ give different ones (N-4).
- T6.AC4: Running the builder on the live data writes a pending folder under `.dev/estimation/dataset/` (public repositories) or `.dev/estimation/local/` (non-public ones).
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
Start sha: b00d066d8f8bcc00f0a7b90dd2bd47190aec5471
Diff against the start snapshot: diff --git a/.dev/estimation/tools/build_dataset.py b/.dev/estimation/tools/build_dataset.py
new file mode 100644
index 000000000..471dd3117
--- /dev/null
+++ b/.dev/estimation/tools/build_dataset.py
@@ -0,0 +1,185 @@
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
+    from tools import records, visibility
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import records, visibility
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
+    (default: the pending folders). ``postprocess(record, repo, vis)`` may fill fields (Task 8, Task 11).
+    """
+    root = Path(root)
+    policy, policy_sha, policy_line = check_policy(root)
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
+        if postprocess is not None:
+            for rec in out["records"]:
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
+if __name__ == "__main__":
+    result = run()
+    print(f"included {result['included']}, excluded {result['excluded']}; manifest policy {result['policy_sha256'][:12]}")
diff --git a/.dev/estimation/tools/test_build_dataset.py b/.dev/estimation/tools/test_build_dataset.py
new file mode 100644
index 000000000..48c6d0159
--- /dev/null
+++ b/.dev/estimation/tools/test_build_dataset.py
@@ -0,0 +1,222 @@
+import json
+import shutil
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+
+from tools import acquire, records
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
+    interval.write_text("{}\n")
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
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-test.log
new file mode 100644
index 000000000..9ee9e4fb8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-test.log
@@ -0,0 +1,18 @@
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.1.0
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.1.0
+collected 135 items
+
+.dev/estimation/tools/test_acquire.py ......................             [ 16%]
+.dev/estimation/tools/test_build_dataset.py ..............               [ 26%]
+.dev/estimation/tools/test_gh_calls.py ..........................        [ 45%]
+.dev/estimation/tools/test_records.py .................................. [ 71%]
+..                                                                       [ 72%]
+.dev/estimation/tools/test_survey.py ...........                         [ 80%]
+.dev/estimation/tools/test_visibility.py ..........................      [100%]
+
+============================= 135 passed in 1.91s ==============================
+All checks passed!
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-live-build.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-live-build.log
new file mode 100644
index 000000000..da276b134
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-live-build.log
@@ -0,0 +1,12 @@
+included 62, excluded 229; manifest policy 449217e2938f
+99a0abf0124f886c3d2d305700fff569f875c7e1651018bd1eb598a9bbfbd28b  .dev/estimation/dataset/pending/dataset.jsonl
+c680fe05d4cf297228fc5a006272aba36d82200bdfb1346da1c331cc7cf6a924  .dev/estimation/dataset/pending/rejects.jsonl
+553d6262ffadeedea65473d9371e8a9a4d2048921d56e6d99769dcd5967e7f1b  .dev/estimation/dataset/pending/manifest.json
+9a30dd3be921e1102d95565b15dac20fa12cd1d80e4564471edbb7573cf92c93  .dev/estimation/local/pending/dataset.jsonl
+401269790aba896c19499a77675ee063bcc27eefd84bc66a8800a45748ac5aba  .dev/estimation/local/pending/rejects.jsonl
+included 62, excluded 229; manifest policy 449217e2938f
+99a0abf0124f886c3d2d305700fff569f875c7e1651018bd1eb598a9bbfbd28b  .dev/estimation/dataset/pending/dataset.jsonl
+c680fe05d4cf297228fc5a006272aba36d82200bdfb1346da1c331cc7cf6a924  .dev/estimation/dataset/pending/rejects.jsonl
+553d6262ffadeedea65473d9371e8a9a4d2048921d56e6d99769dcd5967e7f1b  .dev/estimation/dataset/pending/manifest.json
+9a30dd3be921e1102d95565b15dac20fa12cd1d80e4564471edbb7573cf92c93  .dev/estimation/local/pending/dataset.jsonl
+401269790aba896c19499a77675ee063bcc27eefd84bc66a8800a45748ac5aba  .dev/estimation/local/pending/rejects.jsonl
diff --git a/.dev/estimation/dataset/pending/manifest.json b/.dev/estimation/dataset/pending/manifest.json
new file mode 100644
index 000000000..9048ec716
--- /dev/null
+++ b/.dev/estimation/dataset/pending/manifest.json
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
+  "snapshot_id": null,
+  "source_hashes": {
+    "issue-summaries/IronbellyOrg/IronClaude": "7df0f3cafc4a3c31072b83fa32c62d4239ac75a068ae4e8ca09a64b2e0e5391c",
+    "raw/<non-public repository>": "d77e64566e5b53e729e75e93f60d0a34054abf1fb56b8f6bc569c84d58935208",
+    "raw/IronbellyOrg/IronClaude": "966c00563dff35efe5b03c57b96338dd13195c3b3b6a6b188dff783d58d65ab1",
+    "raw/<non-public repository>": "70c20868ac5dc4a1f224ff11234979a4708ab716db84c5d0d158afe0d2ae7f6b",
+    "survey-local.json": "1ae0fc77fb5330db96a391bc43ac61a9154c64662850d712c141f753fff80130",
+    "survey.json": "7edd4a3bb6ecd3b2bcb42a06541b20224d7331653c7939790b65a0259bd70a1c"
+  },
+  "transcript_interval_sha256": null
+}

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/estimation/dataset/pending/manifest.json b/.dev/estimation/dataset/pending/manifest.json
deleted file mode 100644
index d5ee5cafa..000000000
--- a/.dev/estimation/dataset/pending/manifest.json
+++ /dev/null
@@ -1,76 +0,0 @@
-{
-  "excluded": 229,
-  "extractor_version": "build_dataset-1/records-1",
-  "gap_rule": "min(gap, T)",
-  "idle_thresholds_seconds": [
-    300,
-    900,
-    1800
-  ],
-  "included": 62,
-  "policy_line": "449217e2938f42861f2bdaddd2d27a6ea727891c6227e606f7707f12fa3be780 initial freeze",
-  "policy_sha256": "449217e2938f42861f2bdaddd2d27a6ea727891c6227e606f7707f12fa3be780",
-  "queries": {
-    "IronbellyOrg/IronClaude": {
-      "claim_edits": [
-        "gh api graphql -f query=query { repository(owner: \"IronbellyOrg\", name: \"IronClaude\") { nameWithOwner } node(id: \"<id>\") { ... on IssueComment { databaseId userContentEdits(first: 100) { nodes { createdAt editedAt deletedAt diff } pageInfo { hasNextPage endCursor } } } } }"
-      ],
-      "comments": [
-        "gh api repos/<repo>/issues/<n>/comments --method GET -f per_page=100 -f page=<p>"
-      ],
-      "issues": [
-        "gh api repos/<repo>/issues --method GET -f per_page=100 -f page=<p> -f state=closed"
-      ],
-      "pull_commits": [
-        "gh api repos/<repo>/pulls/<n>/commits --method GET -f per_page=100 -f page=<p>"
-      ],
-      "pull_detail": [
-        "gh api repos/<repo>/pulls/<n> --method GET"
-      ],
-      "pull_files": [
-        "gh api repos/<repo>/pulls/<n>/files --method GET -f per_page=100 -f page=<p>"
-      ],
-      "pulls": [
-        "gh api repos/<repo>/pulls --method GET -f per_page=100 -f page=<p> -f state=closed"
-      ],
-      "timeline": [
-        "gh api repos/<repo>/issues/<n>/timeline --method GET -f per_page=100 -f page=<p>"
-      ]
-    }
-  },
-  "raw_data_captured": "2026-11-30",
-  "registry_sha256": null,
-  "repositories": [
-    {
-      "claimed_acquired_not_listed": 0,
-      "excluded": 85,
-      "included": 7,
-      "repository": "<non-public repository>",
-      "visibility": "non_public"
-    },
-    {
-      "claimed_acquired_not_listed": 0,
-      "excluded": 143,
-      "included": 55,
-      "repository": "IronbellyOrg/IronClaude",
-      "visibility": "public"
-    },
-    {
-      "claimed_acquired_not_listed": 0,
-      "excluded": 1,
-      "included": 0,
-      "repository": "<non-public repository>",
-      "visibility": "non_public"
-    }
-  ],
-  "schema_version": "1",
-  "snapshot_id": null,
-  "source_hashes": {
-    "raw/<non-public repository>": "d77e64566e5b53e729e75e93f60d0a34054abf1fb56b8f6bc569c84d58935208",
-    "raw/IronbellyOrg/IronClaude": "966c00563dff35efe5b03c57b96338dd13195c3b3b6a6b188dff783d58d65ab1",
-    "raw/<non-public repository>": "70c20868ac5dc4a1f224ff11234979a4708ab716db84c5d0d158afe0d2ae7f6b",
-    "survey-local.json": "1ae0fc77fb5330db96a391bc43ac61a9154c64662850d712c141f753fff80130",
-    "survey.json": "7edd4a3bb6ecd3b2bcb42a06541b20224d7331653c7939790b65a0259bd70a1c"
-  },
-  "transcript_interval_sha256": null
-}
diff --git a/.dev/estimation/tools/build_dataset.py b/.dev/estimation/tools/build_dataset.py
deleted file mode 100644
index 58fb8b9b0..000000000
--- a/.dev/estimation/tools/build_dataset.py
+++ /dev/null
@@ -1,181 +0,0 @@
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
index cfb2ff124..000000000
--- a/.dev/estimation/tools/test_build_dataset.py
+++ /dev/null
@@ -1,205 +0,0 @@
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
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-live-build.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-live-build.log
deleted file mode 100644
index 0eabd737e..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-live-build.log
+++ /dev/null
@@ -1,12 +0,0 @@
-included 62, excluded 229; manifest policy 449217e2938f
-99a0abf0124f886c3d2d305700fff569f875c7e1651018bd1eb598a9bbfbd28b  .dev/estimation/dataset/pending/dataset.jsonl
-c680fe05d4cf297228fc5a006272aba36d82200bdfb1346da1c331cc7cf6a924  .dev/estimation/dataset/pending/rejects.jsonl
-57f5125ac169dedfd3947781d45081477f341c8e2b0ba19b2273ef254bf9f2eb  .dev/estimation/dataset/pending/manifest.json
-9a30dd3be921e1102d95565b15dac20fa12cd1d80e4564471edbb7573cf92c93  .dev/estimation/local/pending/dataset.jsonl
-401269790aba896c19499a77675ee063bcc27eefd84bc66a8800a45748ac5aba  .dev/estimation/local/pending/rejects.jsonl
-included 62, excluded 229; manifest policy 449217e2938f
-99a0abf0124f886c3d2d305700fff569f875c7e1651018bd1eb598a9bbfbd28b  .dev/estimation/dataset/pending/dataset.jsonl
-c680fe05d4cf297228fc5a006272aba36d82200bdfb1346da1c331cc7cf6a924  .dev/estimation/dataset/pending/rejects.jsonl
-57f5125ac169dedfd3947781d45081477f341c8e2b0ba19b2273ef254bf9f2eb  .dev/estimation/dataset/pending/manifest.json
-9a30dd3be921e1102d95565b15dac20fa12cd1d80e4564471edbb7573cf92c93  .dev/estimation/local/pending/dataset.jsonl
-401269790aba896c19499a77675ee063bcc27eefd84bc66a8800a45748ac5aba  .dev/estimation/local/pending/rejects.jsonl
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-test.log
deleted file mode 100644
index 28a4567a0..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t6-test.log
+++ /dev/null
@@ -1,18 +0,0 @@
-============================= test session starts ==============================
-platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
-SuperClaude: 6.1.0
-rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-721
-configfile: pyproject.toml
-plugins: anyio-4.16.0, superclaude-6.1.0
-collected 134 items
-
-.dev/estimation/tools/test_acquire.py ......................             [ 16%]
-.dev/estimation/tools/test_build_dataset.py .............                [ 26%]
-.dev/estimation/tools/test_gh_calls.py ..........................        [ 45%]
-.dev/estimation/tools/test_records.py .................................. [ 70%]
-..                                                                       [ 72%]
-.dev/estimation/tools/test_survey.py ...........                         [ 80%]
-.dev/estimation/tools/test_visibility.py ..........................      [100%]
-
-============================= 134 passed in 1.67s ==============================
-All checks passed!

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/estimation/tools/build_dataset.py:125 anchor="The manifest lists the policy SHA-256, the gap rule and every idle threshold copied from the policy, the source file hashes" chk=n,n,n,y family=manifest-source-hashes fix=add a hash of every issue-summary.md that records.build reads to source_hashes so the snapshot identifier covers them covers="the source file hashes" first=A1 origin=new: summary files are read (build_dataset.py:110,133) and their hashes enter records but not source_hashes, so editing one changes dataset.jsonl without changing the manifest hashes or the snapshot id

Saved-probe re-check hit locations (may be empty): probe-1-1 manifest-source-hashes:
tools/build_dataset.py:103:def snapshot_id(policy_line, source_hashes, interval_hash=None, registry_hash=None):
tools/build_dataset.py:105:    parts = [policy_line, *[f"{k}={v}" for k, v in sorted(source_hashes.items())],
tools/build_dataset.py:110:def run(root=visibility.ROOT, public_in=None, local_in=None, postprocess=None, summary_dir=".dev/issues",
tools/build_dataset.py:125:    repo_rows, source_hashes = [], {"survey.json": file_hash(survey_path)}
tools/build_dataset.py:127:        source_hashes["survey-local.json"] = file_hash(local_survey)
tools/build_dataset.py:133:                            summary_dir=summary_dir if repo == CHECKOUT_REPO else None)
tools/build_dataset.py:142:        source_hashes[f"raw/{repo}"] = tree_hash(folder)
tools/build_dataset.py:144:                           for s in rec["sources"] if s["kind"] == "issue_summary_file")
tools/build_dataset.py:146:            source_hashes[f"issue-summaries/{repo}"] = sha256_bytes(("\n".join(summaries) + "\n").encode("utf-8"))
tools/build_dataset.py:161:        "source_hashes": dict(sorted(source_hashes.items())), "transcript_interval_sha256": interval_hash,
tools/records.py:153:def build(repo, folder, survey_numbers, policy, summary_dir=None):
tools/records.py:174:        rec = build_record(repo, folder, issue, claimed_ids[number], merged, index, policy, summary_dir, ledger)
tools/records.py:190:def build_record(repo, folder, issue, claim_ids, merged, index, policy, summary_dir, ledger):
tools/records.py:270:    summary = cross_check_summary(summary_dir, number, hours)
tools/records.py:328:def cross_check_summary(summary_dir, number, hours):
tools/records.py:330:    if summary_dir is None:
tools/records.py:332:    path = Path(summary_dir) / str(number) / "issue-summary.md"
tools/records.py:338:    return {"differs": differs, "source": {"kind": "issue_summary_file", "locator": f".dev/issues/{number}/issue-summary.md",
tools/test_build_dataset.py:51:    return bd.run(root, summary_dir=None, **kw)
tools/test_build_dataset.py:71:    assert bd.tree_hash(folder) == build(root)["source_hashes"][f"raw/{REPO}"]
tools/test_build_dataset.py:106:    assert set(manifest["source_hashes"]) == {"survey.json", f"raw/{REPO}"}
tools/test_build_dataset.py:111:def test_the_summary_files_a_record_cross_checks_are_in_the_source_hashes(tmp_path):
tools/test_build_dataset.py:117:    first = bd.run(root, summary_dir=summaries)
tools/test_build_dataset.py:119:    assert key in first["source_hashes"]
tools/test_build_dataset.py:121:    second = bd.run(root, summary_dir=summaries)
tools/test_build_dataset.py:122:    assert second["source_hashes"][key] != first["source_hashes"][key]
tools/test_build_dataset.py:123:    ids = [bd.snapshot_id(m["policy_line"], m["source_hashes"]) for m in (first, second)]
tools/test_build_dataset.py:125:    assert key not in build(root)["source_hashes"]  # no summary read, no entry
tools/test_build_dataset.py:151:    base = dict(policy_line="aaa initial freeze", source_hashes={"survey.json": "s1", "raw/x": "r1"})
tools/test_build_dataset.py:160:    assert bd.snapshot_id(**{**base, "source_hashes": {"survey.json": "s1", "raw/x": "r2"}}) != one
tools/test_build_dataset.py:172:    ids = {bd.snapshot_id(m["policy_line"], m["source_hashes"], m["transcript_interval_sha256"], m["registry_sha256"])
tools/test_build_dataset.py:221:    out = bd.run(root, public_in=snapshot, local_in=root / "local" / "first", summary_dir=None)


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
