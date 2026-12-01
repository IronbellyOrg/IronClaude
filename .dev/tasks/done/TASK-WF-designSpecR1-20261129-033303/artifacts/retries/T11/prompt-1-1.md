05a134f92d5b9c1afaa080fc9e83d5cde821ed0c
Review one task for spec compliance.

Task brief: ## Task 11: Draft the subsystem registry, the classifier and the per-claim table

Depends on: Task 10

Create `.dev/estimation/subsystems.json` (a draft for the repository `IronbellyOrg/IronClaude`: entries with a name, a one-line capability, the contract or state boundary it owns and path prefixes, an `ignore` list of `.dev/` and `.claude/`, and `restates` links for documents that restate a source), `.dev/estimation/tools/classify_paths.py`, `.dev/estimation/tools/test_classify_paths.py` and `.dev/estimation/evidence/registry-per-claim.md`. `classify_paths.py` is the one and only path classifier. It applies the `ignore` list, matches each path to the longest prefix, counts distinct entries, lists unmatched paths as `unmapped:<top folder>`, and counts a `restates` path as 0 only when the change also touches a listed source and as 1 otherwise. For each pull request it also returns the mapped, ignored and unmapped paths as three accounting outputs and checks that their count equals the acquired paths of that pull request; a pull request flagged `files_truncated` is counted separately and does not count as passing that check (X-001). The structural word is `complex` when two or more entries are touched or the security or data-migration flag is set, else `not-complex`; the flag is read from the issue labels `security` and `data-migration` acquired in Task 4, a record with neither label is not flagged, and the source of the flag is listed in the per-claim file as UNVERIFIED until the label names are confirmed. The task then extends `table.py` to call `classify_paths.py` for the rows keyed by issue type plus `complex` or `not-complex`, rebuilds the dataset with the registry so that every record carries `subsystems` (a new snapshot identifier, because the registry hash is an input; the first snapshot is kept), reading raw, the survey files (`survey.json` and `survey-local.json`, N-2) and the interval file from the input folder of the build (Task 5), here the first snapshot's folders (M-2), writing into a new pending folder and running no acquisition (C-003), computes the new identifier, calls `finalize` so that the rebuilt dataset sits under it (N-1), and re-runs the table on the new snapshot, so that the new rows carry the same complexity and overhead figures (R2-1, R2-2). `registry-per-claim.md` lists, for every completed claim of a public repository in the dataset with a linked merged pull request, its entry count, its recorded complexity word, the complexity word the structural rule would give, the launch level and chain row the recorded word gives today (from `refs/claim.md` Wave 5 step 3 and `refs/chains.md` of the issue protocol skill), and the ones the structural word would give, and a fixed list of the completed complex claims of public repositories whose paths map to one entry; for each non-public repository the file holds counts only (the number of claims and the number of mapped, ignored and unmapped paths), and its per-claim rows go to `.dev/estimation/local/evidence/registry-per-claim-local.md`, which the `local/` rule of Task 1 keeps out of git (M-1).

Acceptance criteria:
- T11.AC1: Tests pass for: one folder under one entry counts 1; a source, its test, its sync copy and its plugin mirror count 1; two entries in one folder count 2; an unmatched path is listed as `unmapped:<top folder>`; a `restates` path counts 0 with a listed source and 1 without; an entry with an empty name, capability, boundary or prefix list fails validation; a record with the label `security` is `complex` with one entry.
- T11.AC2: A dataset-wide test fails when any path of any dataset pull request is neither mapped, ignored nor listed as unmapped, or when for any pull request mapped plus ignored plus unmapped paths differ from the acquired paths; removing one path from all three accounting outputs after classification makes it fail, and a `files_truncated` pull request is counted separately, not as passing (X-001).
- T11.AC3: After the rebuild, the new snapshot sits in a folder named by its own identifier, which differs from the first snapshot's, and its manifest holds it (N-1); every record of the new snapshot carries `subsystems`, `table.json` and `table-report.md` contain the rows keyed by issue type plus `complex` or `not-complex` with n for each, and two builds of the two files are byte-identical.
- T11.AC4: The population guard of the rebuild reads the list from the first snapshot's folder and does not stop with a missing-list error (M-2).
- T11.AC5: The per-claim table covers every completed claim of a public repository with a linked merged pull request, holds counts only for a non-public repository, and states the share of paths that were mapped, ignored or unmapped; it flags, but does not hide, the claims where the structural word differs from the recorded word (M-1).
- T11.AC6: A test with a non-public repository in the fixture shows that the committed `registry-per-claim.md` holds no per-claim row of it and `registry-per-claim-local.md` does (M-1).
- T11.AC7: The draft carries a header saying it is a proposal that Clay reviews and that the granularity of the registry decides routes; no complexity cutoff, band or floor is chosen in it.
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
Start sha: 05a134f92d5b9c1afaa080fc9e83d5cde821ed0c
Diff against the start snapshot: diff --git a/.dev/estimation/tools/build_dataset.py b/.dev/estimation/tools/build_dataset.py
deleted file mode 100644
index ea3e347bc..000000000
--- a/.dev/estimation/tools/build_dataset.py
+++ /dev/null
@@ -1,213 +0,0 @@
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
-    from tools import active_time, records, visibility
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import active_time, records, visibility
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
-    (default: the pending folders). ``interval_path`` is the transcript interval file (its hash is a snapshot source);
-    every record gets its start resolved and its active-time fields filled from it (``unavailable`` when it has no
-    intervals for the record). ``postprocess(record, repo, vis)`` may fill more fields (Task 11).
-    """
-    root = Path(root)
-    policy, policy_sha, policy_line = check_policy(root)
-    has_intervals = bool(interval_path) and Path(interval_path).is_file()
-    intervals_by_issue = active_time.load_intervals(interval_path) if has_intervals else {}
-    interval_path = interval_path if has_intervals else None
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
-        for rec in out["records"]:
-            active_time.apply(rec, intervals_by_issue.get(rec["record_key"], []), policy)
-            if postprocess is not None:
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
-def finalize(root=visibility.ROOT):
-    """Compute the snapshot identifier, write it into the manifests and move both pending roots to folders named by it."""
-    root = Path(root)
-    public_pending = visibility.pending_root(visibility.PUBLIC, root)
-    local_pending = visibility.pending_root(visibility.NON_PUBLIC, root)
-    manifest = json.loads((public_pending / "manifest.json").read_text(encoding="utf-8"))
-    sid = snapshot_id(manifest["policy_line"], manifest["source_hashes"], manifest["transcript_interval_sha256"],
-                      manifest["registry_sha256"])
-    manifest["snapshot_id"] = sid
-    visibility.write_record(visibility.PUBLIC, public_pending / "manifest.json",
-                            json.dumps(manifest, indent=2, sort_keys=True) + "\n", root)
-    local_path = local_pending / "manifest-local.json"
-    if local_path.is_file():
-        local = json.loads(local_path.read_text(encoding="utf-8"))
-        local["snapshot_id"] = sid
-        visibility.write_record(visibility.NON_PUBLIC, local_path, json.dumps(local, indent=2, sort_keys=True) + "\n", root)
-    visibility.finalize(sid, root)
-    return sid
-
-
-if __name__ == "__main__":
-    interval = visibility.pending_root(visibility.NON_PUBLIC, visibility.ROOT) / "transcript-intervals.jsonl"
-    result = run(interval_path=interval)
-    print(f"included {result['included']}, excluded {result['excluded']}; manifest policy {result['policy_sha256'][:12]}")
-    print(f"snapshot {finalize()}")
diff --git a/.dev/estimation/tools/table.py b/.dev/estimation/tools/table.py
deleted file mode 100644
index fa73fa264..000000000
--- a/.dev/estimation/tools/table.py
+++ /dev/null
@@ -1,369 +0,0 @@
-"""Write ``table.json`` and ``table-report.md`` into a snapshot folder from its ``dataset.jsonl``.
-
-Run from the repository root: ``uv run python -I .dev/estimation/tools/table.py .dev/estimation/dataset/<id>``.
-
-The tables hold public records only (the folder under ``dataset/``): a quantile of a class that holds one
-non-public record would expose that record, so non-public figures are never built into a committed file.
-Per class (a class key is a pair, issue type plus a complexity word) it holds n, p25, p50, p75, minimum and maximum
-(nearest rank: element ``floor((n-1)p)`` of the sorted list) of:
-
-- elapsed hours at the merge end (start to the merge of the last linked pull request) and at the close end (start
-  to the close of the issue);
-- per idle threshold T, for records with ``active_coverage`` ``complete`` only: active hours (the union of
-  sessions), each overhead component (human wait, interruption, downtime), the overhead (their sum) and the shares
-  of each of them in active hours (hours divided by active hours, computed in whole seconds).
-
-``FAMILIES`` lists the class-key families. Task 11 adds the family ``draft_registry`` (issue type plus ``complex`` or
-``not-complex``) by appending one entry; every table and report section loops over the families.
-
-The output holds no issue number, no record key and no run timestamp, and is byte-stable: rows and keys are in a
-fixed order and Decimals print as plain numbers (``build_dataset.dumps``).
-"""
-from __future__ import annotations
-
-import json
-import sys
-from decimal import ROUND_HALF_UP, Decimal
-from pathlib import Path
-
-try:
-    from tools import active_time, build_dataset, records
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import active_time, build_dataset, records
-
-Q = Decimal("0.000001")
-SHOW = Decimal("0.001")  # the report rounds to three decimals; table.json holds six
-QUANTILES = (("p25", 25), ("p50", 50), ("p75", 75))
-N_ONLY = 2  # a class with n of 2 or less is named "n only" and gets no quantiles in the report
-MIN_ILLUSTRATION = 5  # policy.json standard_allowance.illustration_rule: no illustration when fewer than 5 records qualify
-NO_ILLUSTRATION = "no illustration: fewer than 5 records"
-COMPONENTS = ("human_wait", "interruption", "downtime")
-OVERHEAD_FIGURES = ("human_wait_hours", "interruption_hours", "downtime_hours", "overhead_hours", "overhead_share")
-FIGURES = ("active_hours", *OVERHEAD_FIGURES, "human_wait_share", "interruption_share", "downtime_share")
-LABELS = {
-    "elapsed_merge_hours": "elapsed hours at merge", "elapsed_close_hours": "elapsed hours at close",
-    "active_hours": "active hours", "human_wait_hours": "human wait hours", "interruption_hours": "interruption hours",
-    "downtime_hours": "downtime hours", "overhead_hours": "overhead hours",
-    "overhead_share": "overhead share (overhead / active hours)",
-}
-FAMILIES = (
-    {"name": "evidence_only", "words": ("simple", "medium", "complex"),
-     "class_of": lambda r: (r["issue_type"], r["claim_complexity"])},
-)
-
-
-class TableError(Exception):
-    """A snapshot the table tool refuses to summarise."""
-
-
-# ---- numbers ----
-
-def stats(values):
-    """n, minimum, maximum and the policy quantiles of a list of numbers (nearest rank: element floor((n-1)p))."""
-    v = sorted(values)
-    n = len(v)
-    out = {"n": n, "min": v[0] if n else None, "max": v[-1] if n else None}
-    for name, pct in QUANTILES:
-        out[name] = v[(n - 1) * pct // 100] if n else None
-    return out
-
-
-def share(part, active):
-    """Hours divided by active hours, computed in whole seconds; None when active time is zero."""
-    denominator = active_time.to_seconds(active)
-    return (Decimal(active_time.to_seconds(part)) / Decimal(denominator)).quantize(Q) if denominator else None
-
-
-def round_percent(fraction):
-    """A fraction as a whole percent rounded to the nearest 5 percentage points (halves go up)."""
-    return int((Decimal(fraction) * 100 / 5).quantize(Decimal(1), rounding=ROUND_HALF_UP)) * 5
-
-
-def entry(entries, idle):
-    return next(e for e in entries if e["idle_seconds"] == idle)
-
-
-def figures(rec, thresholds):
-    """The numbers one record contributes: two elapsed hours and, when coverage is complete, one dict per threshold."""
-    merge = (Decimal(rec["elapsed_hours"]).quantize(Q)
-             if rec["end_kind"] == "last-linked-pr-merge" and rec["elapsed_hours"] is not None else None)
-    close = records.hours_between(rec["start_at"], rec["closed_at"]) if rec["closed_at"] else None
-    by_threshold = {}
-    if rec["active_coverage"] == "complete":
-        for idle in thresholds:
-            active = entry(rec["active_hours_by_threshold"], idle)["union_hours"]
-            parts = {c: Decimal(entry(rec[f"{c}_hours_by_threshold"], idle)["hours"]) for c in COMPONENTS}
-            overhead = sum(parts.values(), Decimal(0))
-            cell = {"active_hours": Decimal(active), **{f"{c}_hours": h for c, h in parts.items()},
-                    "overhead_hours": overhead}
-            if active_time.to_seconds(active):
-                cell.update({f"{c}_share": share(h, active) for c, h in parts.items()})
-                cell["overhead_share"] = share(overhead, active)
-            by_threshold[idle] = cell
-    return {"merge": merge, "close": close, "by_threshold": by_threshold}
-
-
-# ---- the table ----
-
-def class_entry(issue_type, word, recs, thresholds):
-    fig = [figures(r, thresholds) for r in recs]
-    return {
-        "issue_type": issue_type, "complexity": word, "n_records": len(recs),
-        "elapsed_merge_hours": stats([f["merge"] for f in fig if f["merge"] is not None]),
-        "elapsed_close_hours": stats([f["close"] for f in fig if f["close"] is not None]),
-        "by_threshold": [{"idle_seconds": idle, **{
-            name: stats([f["by_threshold"][idle][name] for f in fig
-                         if name in f["by_threshold"].get(idle, {})]) for name in FIGURES}} for idle in thresholds],
-    }
-
-
-def figure_rows(c):
-    """(figure name, idle seconds or None, stats) of a class entry, in report order."""
-    return ([("elapsed_merge_hours", None, c["elapsed_merge_hours"]), ("elapsed_close_hours", None, c["elapsed_close_hours"])]
-            + [("active_hours", e["idle_seconds"], e["active_hours"]) for e in c["by_threshold"]])
-
-
-def ratios(classes, words):
-    """p50 of each class over the p50 of the next-lower complexity class of the same issue type, with both n."""
-    by_key = {(c["issue_type"], c["complexity"]): c for c in classes}
-    out = []
-    for c in classes:
-        if c["complexity"] not in words or words.index(c["complexity"]) == 0:
-            continue
-        lower = words[words.index(c["complexity"]) - 1]
-        low = by_key.get((c["issue_type"], lower))
-        if low is None:
-            continue
-        for (name, idle, a), (_, _, b) in zip(figure_rows(c), figure_rows(low)):
-            ok = a["p50"] is not None and b["p50"] is not None and b["p50"] != 0
-            out.append({"issue_type": c["issue_type"], "complexity": c["complexity"], "lower_complexity": lower,
-                        "figure": name, "idle_seconds": idle, "n": a["n"], "n_lower": b["n"],
-                        "ratio": (Decimal(a["p50"]) / Decimal(b["p50"])).quantize(Q) if ok else None})
-    return out
-
-
-def family_table(family, recs, thresholds):
-    groups = {}
-    for r in recs:
-        groups.setdefault(family["class_of"](r), []).append(r)
-    words = family["words"]
-
-    def order(key):
-        issue_type, word = key
-        return (issue_type is None, issue_type or "", words.index(word) if word in words else len(words), word or "")
-
-    classes = [class_entry(t, w, groups[(t, w)], thresholds) for t, w in sorted(groups, key=order)]
-    return classes, ratios(classes, words)
-
-
-def allowance(recs, thresholds, rule):
-    """The computed illustration of the standard allowance (A-5) by the rule stored in policy.json."""
-    idle = sorted(thresholds)[len(thresholds) // 2]
-    cells = [c for c in (figures(r, thresholds)["by_threshold"].get(idle) for r in recs) if c and "overhead_share" in c]
-    out = {"idle_seconds": idle, "n": len(cells), "rule": rule}
-    if len(cells) < MIN_ILLUSTRATION:
-        return {**out, "text": NO_ILLUSTRATION}
-    medians = {name: stats([c[f"{name}_share"] for c in cells])["p50"] for name in (*COMPONENTS, "overhead")}
-    return {**out, "median_share": medians, "percent": {k: round_percent(v) for k, v in medians.items()}}
-
-
-def build_table(recs, policy, manifest, families=FAMILIES):
-    if [q for q, _ in QUANTILES] != policy["range_quantiles"]["illustration"]:
-        raise TableError("policy.json range quantiles differ from the quantiles of this tool")
-    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
-    figs = [figures(r, thresholds) for r in recs]
-    complete = sum(r["active_coverage"] == "complete" for r in recs)
-    only = sum(r["active_coverage"] != "complete" and (f["merge"] is not None or f["close"] is not None)
-               for r, f in zip(recs, figs))
-    out_families = []
-    for family in families:
-        classes, ratio_rows = family_table(family, recs, thresholds)
-        out_families.append({"name": family["name"], "class_key": policy["class_keys"][family["name"]],
-                             "words": list(family["words"]), "classes": classes, "ratios": ratio_rows})
-    return {
-        "schema_version": "1", "snapshot_id": manifest["snapshot_id"], "population": "public repositories only",
-        "idle_thresholds_seconds": thresholds, "floors": list(policy["sample_floor"]["illustration"]),
-        "quantiles": [q for q, _ in QUANTILES],
-        "counts": {"records": len(recs), "active_authoritative": complete, "elapsed_only": only,
-                   "elapsed_merge": sum(f["merge"] is not None for f in figs),
-                   "elapsed_close": sum(f["close"] is not None for f in figs),
-                   "non_public_records_not_included": sum(
-                       r["included"] for r in manifest["repositories"] if r["visibility"] != "public")},
-        "allowance_illustration": allowance(recs, thresholds, policy["standard_allowance"]["illustration_rule"]),
-        "families": out_families,
-    }
-
-
-# ---- the report ----
-
-def fmt(value):
-    return "-" if value is None else format(Decimal(value).quantize(SHOW), "f")
-
-
-def cells(s):
-    """n only (or no data) for a small n; else p25, p50, p75, minimum, maximum."""
-    if s["n"] <= N_ONLY:
-        return ["n only", "-", "-", "-", "-"]
-    return [fmt(s["p25"]), fmt(s["p50"]), fmt(s["p75"]), fmt(s["min"]), fmt(s["max"])]
-
-
-def flag(n, floors):
-    if n <= N_ONLY:
-        return "n only"
-    below = [str(f) for f in floors if n < f]
-    return "thin at " + ", ".join(below) if below else "not thin"
-
-
-def label(c):
-    return f"{c['issue_type'] or 'no type'} / {c['complexity'] or 'none'}"
-
-
-def figure_label(name, idle):
-    return LABELS[name] + (f", idle {idle} s" if idle else "")
-
-
-def md(headers, rows):
-    return ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |",
-            *("| " + " | ".join(str(x) for x in row) + " |" for row in rows)]
-
-
-def family_label(f):
-    return " plus ".join(k.replace("_", " ") for k in f["class_key"])
-
-
-def sample_section(table, floors):
-    lines = ["## Sample sizes and thin classes", ""]
-    for f in table["families"]:
-        classes = f["classes"]
-        measures = (("active hours (complete coverage)", lambda c: c["by_threshold"][0]["active_hours"]["n"]),
-                    ("elapsed hours at merge", lambda c: c["elapsed_merge_hours"]["n"]),
-                    ("elapsed hours at close", lambda c: c["elapsed_close_hours"]["n"]))
-        lines += [f"### {family_label(f)}", "", *md(
-            ["Class", "Records", "n active hours", "n elapsed at merge", "n elapsed at close"],
-            [[label(c), c["n_records"], *(m(c) for _, m in measures)] for c in classes]), ""]
-        for floor in floors:
-            lines.append(f"- Thin at floor {floor} (illustration of owner value O-3; thin means n below the floor):")
-            lines += [f"  - by n of {name}: " + ("; ".join(label(c) for c in classes if m(c) < floor) or "none") for name, m in measures]
-        lines.append(f"- Classes named `n only` (n of {N_ONLY} or less; no quantiles are printed for them):")
-        lines += [f"  - by n of {name}: " + ("; ".join(f"{label(c)} (n {m(c)})" for c in classes if m(c) <= N_ONLY) or "none")
-                  for name, m in measures]
-        lines.append("")
-    return lines
-
-
-def figures_section(table):
-    lines = ["## Elapsed hours and active hours per class", ""]
-    for f in table["families"]:
-        rows = [[label(c), figure_label(n, idle), s["n"], *cells(s)] for c in f["classes"] for n, idle, s in figure_rows(c)]
-        lines += [f"### {family_label(f)}", "", *md(["Class", "Figure", "n", "p25", "p50", "p75", "min", "max"], rows), ""]
-    return lines
-
-
-def complexity_section(table):
-    floors = table["floors"]
-    lines = ["## How time varies with complexity", "",
-             "Each row gives the p50 and p75 of one figure of a complexity class beside n, and the ratio of its p50 to the p50 of "
-             "the next-lower complexity class of the same issue type, with both n. A row is thin at a floor when the smaller of "
-             "its two n is below it.", ""]
-    for f in table["families"]:
-        lines += [f"### {family_label(f)}", ""]
-        looked_up = {(r["issue_type"], r["complexity"], r["figure"], r["idle_seconds"]): r for r in f["ratios"]}
-        for issue_type in dict.fromkeys(c["issue_type"] for c in f["classes"]):
-            rows = []
-            for c in (c for c in f["classes"] if c["issue_type"] == issue_type):
-                for name, idle, s in figure_rows(c):
-                    r = looked_up.get((issue_type, c["complexity"], name, idle))
-                    small = s["n"] if r is None else min(r["n"], r["n_lower"])
-                    show = "n only" if s["n"] <= N_ONLY else fmt(s["p50"])
-                    ratio = "-" if r is None else "n only" if small <= N_ONLY else fmt(r["ratio"])
-                    rows.append([c["complexity"] or "none", figure_label(name, idle), s["n"], show,
-                                 "n only" if s["n"] <= N_ONLY else fmt(s["p75"]),
-                                 "-" if r is None else r["lower_complexity"], "-" if r is None else r["n_lower"], ratio,
-                                 flag(small, floors)])
-            lines += [f"#### {issue_type or 'no type'}", "", *md(
-                ["Complexity", "Figure", "n", "p50", "p75", "Lower class", "n of lower class", "Ratio p50 / lower p50", "Thin"],
-                rows), ""]
-    return lines
-
-
-def overhead_section(table):
-    a = table["allowance_illustration"]
-    lines = ["## Overhead on top of working time", "",
-             "Overhead is time outside active time: waiting for a human reply, interruptions and downtime between sessions. It is "
-             "measured only for records with complete coverage, never folded into active hours, and n is given beside each figure. "
-             "Other idle time is not overhead and is not in this table. UNVERIFIED: a long wait for a tool can be counted as a "
-             "human wait, because message content may not be read. A share is the overhead hours divided by the active hours "
-             "of the same record, so a record with zero active hours has no share (its n is lower).", ""]
-    for f in table["families"]:
-        lines += [f"### {family_label(f)}", ""]
-        rows, empty = [], []
-        for c in f["classes"]:
-            if c["by_threshold"][0]["active_hours"]["n"] == 0:
-                empty.append(label(c))
-                continue
-            for e in c["by_threshold"]:
-                rows += [[label(c), e["idle_seconds"], LABELS[name], e[name]["n"], *cells(e[name])] for name in OVERHEAD_FIGURES]
-        if rows:
-            lines += [*md(["Class", "Idle seconds", "Figure", "n", "p25", "p50", "p75", "min", "max"], rows), ""]
-        if empty:
-            lines += ["No record with complete coverage (n 0): " + "; ".join(empty), ""]
-    lines += ["### Illustration of the standard allowance (owner value A-5)", "",
-              f"Rule stored in policy.json: {a['rule']}.", ""]
-    if "text" in a:
-        lines.append(f"{a['text']} (n {a['n']} qualifying records at idle {a['idle_seconds']} s).")
-    else:
-        pct = a["percent"]
-        lines.append(
-            f"Computed, not chosen: at idle {a['idle_seconds']} s, over n {a['n']} records with complete coverage, the median share "
-            f"of active hours is, rounded to the nearest 5 percentage points: human wait {pct['human_wait']} percent, "
-            f"interruption {pct['interruption']} percent, downtime {pct['downtime']} percent, all overhead {pct['overhead']} "
-            "percent. Each is its own median, so the parts need not add up to the total.")
-    return [*lines, ""]
-
-
-def render(table):
-    n = k = table["counts"]
-    floors = table["floors"]
-    head = [
-        f"# Class table of snapshot {table['snapshot_id']}", "",
-        f"This table is built from the {n['records']} records of public repositories of the snapshot; {k['non_public_records_not_included']} "
-        "records of non-public repositories are not in it, because a quantile of a class with one non-public record would expose that "
-        f"record, and their figures stay in local files that are never committed. {n['active_authoritative']} records have "
-        f"authoritative active hours (transcript coverage complete) and {n['elapsed_only']} have elapsed time only. Elapsed hours are "
-        f"reported at both clock ends: at merge (start to the merge of the last linked pull request, n {n['elapsed_merge']}) and at "
-        f"close (start to the close of the issue, n {n['elapsed_close']}).", "",
-        "Every quantile is the nearest-rank element floor((n-1)p) of the sorted list, for p25, p50 and p75, beside the minimum and "
-        f"maximum. Idle thresholds ({', '.join(str(t) for t in table['idle_thresholds_seconds'])} s) are illustrations of owner value "
-        f"O-1, shown side by side and not chosen. The floors {', '.join(str(f) for f in floors)} are an illustration of owner value "
-        "O-3; no floor is applied. A class with n of 2 or less is printed as `n only`. Report figures are rounded to three decimals; "
-        "table.json holds six.", ""]
-    return "\n".join([*head, *sample_section(table, floors), *figures_section(table), *complexity_section(table),
-                      *overhead_section(table)]).rstrip("\n") + "\n"
-
-
-# ---- files ----
-
-def load(path):
-    return [json.loads(line, parse_float=Decimal) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
-
-
-def run(folder, families=FAMILIES):
-    """Build both files in a finalized snapshot folder (``<estimation root>/dataset/<id>``)."""
-    folder = Path(folder)
-    policy, policy_sha, _ = build_dataset.check_policy(folder.resolve().parents[1])
-    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
-    if manifest["policy_sha256"] != policy_sha or manifest["snapshot_id"] != folder.name:
-        raise TableError(f"{folder}: the manifest does not match policy.json or the folder name")
-    table = build_table(load(folder / "dataset.jsonl"), policy, manifest, families)
-    (folder / "table.json").write_text(build_dataset.dumps(table) + "\n", encoding="utf-8")
-    (folder / "table-report.md").write_text(render(table), encoding="utf-8")
-    return table
-
-
-if __name__ == "__main__":
-    if len(sys.argv) != 2:
-        sys.exit("usage: table.py <snapshot folder>")
-    result = run(sys.argv[1])
-    print(f"table of snapshot {result['snapshot_id']}: {result['counts']['records']} records, "
-          f"{result['counts']['active_authoritative']} with authoritative active hours")
diff --git a/.dev/estimation/tools/test_build_dataset.py b/.dev/estimation/tools/test_build_dataset.py
deleted file mode 100644
index 7acd10bca..000000000
--- a/.dev/estimation/tools/test_build_dataset.py
+++ /dev/null
@@ -1,284 +0,0 @@
-import json
-import shutil
-from decimal import Decimal
-from pathlib import Path
-
-import pytest
-
-from tools import acquire, adapters, records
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
-    interval.write_text('{"issue_key": "x/y#1"}\n')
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
-def interval_file(tmp_path, rows):
-    path = tmp_path / "transcript-intervals.jsonl"
-    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
-    return path
-
-
-def intervals_for_issue_1():
-    # the claim is at 2026-01-01T10:00:00Z and the pull request merges at 2026-01-02T00:00:00Z (14 h)
-    def one(start, end):
-        return adapters.make_interval("transcript", REPO.lower() + "#1", start, end, "s1", "main", "user", "assistant")
-    return [one("2026-01-01T10:00:00Z", "2026-01-01T10:10:00Z"), one("2026-01-01T23:50:00Z", "2026-01-02T00:00:00Z")]
-
-
-def test_records_carry_active_hours_for_every_policy_threshold_and_a_coverage_value(tmp_path):
-    root = prepare(tmp_path)
-    manifest = build(root, interval_path=interval_file(tmp_path, intervals_for_issue_1()))
-    rows = [json.loads(ln) for ln in (root / "dataset/pending/dataset.jsonl").read_text().splitlines()]
-    assert rows
-    for row in rows:
-        assert [e["idle_seconds"] for e in row["active_hours_by_threshold"]] == manifest["idle_thresholds_seconds"]
-        assert row["active_coverage"] in ("complete", "partial", "unavailable")
-    assert rows[0]["active_coverage"] == "complete" and rows[0]["event_span_hours"] == 14.0
-    assert len(manifest["transcript_interval_sha256"]) == 64
-
-
-def test_the_rebuild_with_an_interval_file_is_byte_identical(tmp_path):
-    root = prepare(tmp_path)
-    intervals = interval_file(tmp_path, intervals_for_issue_1())
-    build(root, interval_path=intervals)
-    first = outputs(root)
-    build(root, interval_path=intervals)
-    assert outputs(root) == first
-
-
-def test_finalize_moves_both_pending_roots_into_folders_named_by_the_identifier(tmp_path):
-    root = prepare(tmp_path)
-    intervals = root / "local" / "pending" / "transcript-intervals.jsonl"
-    intervals.parent.mkdir(parents=True, exist_ok=True)
-    intervals.write_text("".join(json.dumps(r) + "\n" for r in intervals_for_issue_1()))
-    manifest = build(root, interval_path=intervals)
-    expected = bd.snapshot_id(manifest["policy_line"], manifest["source_hashes"], manifest["transcript_interval_sha256"],
-                              manifest["registry_sha256"])
-    sid = bd.finalize(root)
-    assert sid == expected and len(sid) == 12
-    assert not (root / "dataset" / "pending").exists() and not (root / "local" / "pending").exists()
-    stored = json.loads((root / "dataset" / sid / "manifest.json").read_text())
-    assert stored["snapshot_id"] == sid
-    assert (root / "local" / sid / "transcript-intervals.jsonl").is_file()  # the interval file moves with the snapshot
-    assert json.loads((root / "local" / sid / "manifest-local.json").read_text())["snapshot_id"] == sid
-
-
-def test_an_identifier_folder_that_exists_is_never_overwritten(tmp_path):
-    root = prepare(tmp_path)
-    build(root)
-    sid = bd.finalize(root)
-    again = prepare(tmp_path / "again")
-    build(again)
-    (again / "dataset" / sid).mkdir()
-    with pytest.raises(Exception, match="already exists"):
-        bd.finalize(again)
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
diff --git a/.dev/estimation/tools/test_table.py b/.dev/estimation/tools/test_table.py
deleted file mode 100644
index e098802ed..000000000
--- a/.dev/estimation/tools/test_table.py
+++ /dev/null
@@ -1,346 +0,0 @@
-import json
-import re
-import shutil
-from datetime import datetime, timedelta
-from decimal import Decimal
-from pathlib import Path
-
-import pytest
-
-from tools import build_dataset as bd
-from tools import table as tb
-
-ESTIMATION = Path(__file__).resolve().parents[1]
-POLICY = json.loads((ESTIMATION / "policy.json").read_text())
-THRESHOLDS = POLICY["idle_thresholds_seconds"]["illustration"]
-SID = "abc123def456"
-
-
-def dec(x):
-    return Decimal(x).quantize(tb.Q)
-
-
-def stamp(hours):
-    return (datetime(2026, 1, 1) + timedelta(hours=float(hours))).strftime("%Y-%m-%dT%H:%M:%SZ")
-
-
-def rec(n, itype="Feature", word="simple", merge=None, close=1, active=None, wait=0, intr=0, down=0):
-    """A record that starts at hour 0; ``merge`` None makes it a close-only record; ``active`` None is partial coverage."""
-    complete = active is not None
-
-    def per(field, value):
-        return [{"idle_seconds": T, field: dec(value) if complete else None} for T in THRESHOLDS]
-
-    return {
-        "record_key": f"ironbellyorg/ironclaude#{n}", "issue_url": f"https://github.com/IronbellyOrg/IronClaude/issues/{n}",
-        "issue_number": n, "issue_type": itype, "claim_complexity": word, "start_at": stamp(0), "closed_at": stamp(close),
-        "end_at": stamp(close if merge is None else merge), "end_kind": "close" if merge is None else "last-linked-pr-merge",
-        "elapsed_hours": dec(close if merge is None else merge), "active_coverage": "complete" if complete else "partial",
-        "active_hours_by_threshold": [{"idle_seconds": T, "union_hours": dec(active) if complete else None,
-                                       "summed_hours": dec(active) if complete else None} for T in THRESHOLDS],
-        "human_wait_hours_by_threshold": per("hours", wait), "interruption_hours_by_threshold": per("hours", intr),
-        "downtime_hours_by_threshold": per("hours", down),
-    }
-
-
-def population():
-    """Five simple and five medium Feature records with complete coverage (hand-computed below), three others."""
-    recs = []
-    for i in range(1, 6):  # simple: merge i, close i + 0.5, active i, wait 25 %, interruption 10 %, downtime 5 %
-        recs.append(rec(i, word="simple", merge=i, close=i + 0.5, active=i, wait=0.25 * i, intr=0.1 * i, down=0.05 * i))
-    for i in range(1, 6):  # medium: merge 2i, close 2i + 1, active 3i, wait 50 %, interruption 10 %, downtime 0
-        recs.append(rec(5 + i, word="medium", merge=2 * i, close=2 * i + 1, active=3 * i, wait=1.5 * i, intr=0.3 * i))
-    recs.append(rec(11, "Bug", "simple", merge=7, close=8))
-    recs.append(rec(12, None, "complex", merge=None, close=9))
-    recs.append(rec(13, "Feature", "complex", merge=3, close=4))
-    return recs
-
-
-def snapshot(tmp_path, recs, non_public=4):
-    root = tmp_path / "estimation"
-    folder = root / "dataset" / SID
-    folder.mkdir(parents=True)
-    shutil.copy(ESTIMATION / "policy.json", root / "policy.json")
-    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
-    (root / "policy-hash.txt").write_text(f"{digest} initial freeze\n")
-    manifest = {"snapshot_id": SID, "policy_sha256": digest, "repositories": [
-        {"repository": "o/pub", "visibility": "public", "included": len(recs)},
-        {"repository": "o/priv", "visibility": "non_public", "included": non_public}]}
-    (folder / "manifest.json").write_text(json.dumps(manifest))
-    (folder / "dataset.jsonl").write_text(bd.jsonl(recs))
-    return folder
-
-
-def built(tmp_path, recs=None, **kw):
-    folder = snapshot(tmp_path, recs if recs is not None else population())
-    return folder, tb.run(folder, **kw)
-
-
-def classes(table, family=0):
-    return {(c["issue_type"], c["complexity"]): c for c in table["families"][family]["classes"]}
-
-
-def at_idle(c, idle):
-    return next(e for e in c["by_threshold"] if e["idle_seconds"] == idle)
-
-
-def section(text, heading):
-    body = text.split(f"\n{heading}\n", 1)[1]
-    return re.split(r"\n## ", body, 1)[0]
-
-
-def rows(text):
-    return [[c.strip() for c in ln.strip("|").split("|")] for ln in text.splitlines()
-            if ln.startswith("| ") and not ln.startswith("| ---") and not ln.startswith("| Class") and not ln.startswith("| Complexity")]
-
-
-# ---- quantiles ----
-
-def test_quantiles_are_the_nearest_rank_elements_of_a_fixed_list():
-    s = tb.stats([17, 3, 9, 1, 13, 5, 11, 7, 15])  # sorted 1, 3, ..., 17; indices floor(8 * 0.25), floor(8 * 0.5), floor(8 * 0.75)
-    assert s == {"n": 9, "min": 1, "p25": 5, "p50": 9, "p75": 13, "max": 17}
-    s = tb.stats([60, 10, 50, 20, 40, 30])  # n 6: indices floor(5 * 0.25) = 1, floor(2.5) = 2, floor(3.75) = 3
-    assert (s["p25"], s["p50"], s["p75"]) == (20, 30, 40)
-
-
-def test_n_of_zero_one_and_two():
-    assert tb.stats([]) == {"n": 0, "min": None, "max": None, "p25": None, "p50": None, "p75": None}
-    assert tb.stats([8]) == {"n": 1, "min": 8, "max": 8, "p25": 8, "p50": 8, "p75": 8}
-    # n 2: floor(0.25) = floor(0.5) = floor(0.75) = 0, so every quantile is the smaller value
-    assert tb.stats([8, 4]) == {"n": 2, "min": 4, "max": 8, "p25": 4, "p50": 4, "p75": 4}
-
-
-def test_a_class_with_all_values_equal():
-    s = tb.stats([Decimal("2.500000")] * 7)
-    assert s["n"] == 7 and {s["min"], s["p25"], s["p50"], s["p75"], s["max"]} == {Decimal("2.500000")}
-
-
-def test_the_quantile_names_come_from_the_policy():
-    assert [q for q, _ in tb.QUANTILES] == POLICY["range_quantiles"]["illustration"]
-    changed = json.loads(json.dumps(POLICY))
-    changed["range_quantiles"]["illustration"] = ["p10", "p50"]
-    with pytest.raises(tb.TableError):
-        tb.build_table([], changed, {"snapshot_id": SID, "repositories": []})
-
-
-# ---- figures per class ----
-
-def test_class_figures_equal_hand_computed_values(tmp_path):
-    _, table = built(tmp_path)
-    simple, medium = classes(table)[("Feature", "simple")], classes(table)[("Feature", "medium")]
-    assert simple["n_records"] == 5
-    assert simple["elapsed_merge_hours"] == {"n": 5, "min": dec(1), "p25": dec(2), "p50": dec(3), "p75": dec(4), "max": dec(5)}
-    assert simple["elapsed_close_hours"]["p50"] == dec("3.5") and medium["elapsed_close_hours"]["p50"] == dec(7)
-    assert at_idle(simple, 900)["active_hours"] == {"n": 5, "min": dec(1), "p25": dec(2), "p50": dec(3), "p75": dec(4), "max": dec(5)}
-    assert at_idle(medium, 900)["active_hours"]["p50"] == dec(9)
-
-
-def test_the_class_to_class_p50_ratio_with_both_n(tmp_path):
-    _, table = built(tmp_path)
-    found = {(r["complexity"], r["figure"], r["idle_seconds"]): r for r in table["families"][0]["ratios"]
-             if r["issue_type"] == "Feature"}
-    merge = found[("medium", "elapsed_merge_hours", None)]  # 6 / 3
-    assert merge["ratio"] == dec(2) and (merge["n"], merge["n_lower"], merge["lower_complexity"]) == (5, 5, "simple")
-    assert found[("medium", "elapsed_close_hours", None)]["ratio"] == dec(2)  # 7 / 3.5
-    for idle in THRESHOLDS:
-        assert found[("medium", "active_hours", idle)]["ratio"] == dec(3)  # 9 / 3
-    top = found[("complex", "elapsed_merge_hours", None)]  # Feature / complex holds one record: 3 / 6, with n 1 beside n 5
-    assert top["ratio"] == dec("0.5") and (top["n"], top["n_lower"], top["lower_complexity"]) == (1, 5, "medium")
-    assert not any(r["complexity"] == "simple" for r in table["families"][0]["ratios"])  # the lowest word has no lower class
-
-
-def test_a_ratio_to_an_empty_or_zero_lower_p50_is_null(tmp_path):
-    recs = [rec(1, word="simple", merge=0, close=1), rec(2, word="medium", merge=4, close=5)]
-    _, table = built(tmp_path, recs)
-    merge = next(r for r in table["families"][0]["ratios"] if r["figure"] == "elapsed_merge_hours")
-    assert merge["ratio"] is None and (merge["n"], merge["n_lower"]) == (1, 1)
-    active = next(r for r in table["families"][0]["ratios"] if r["figure"] == "active_hours")
-    assert active["ratio"] is None and (active["n"], active["n_lower"]) == (0, 0)
-
-
-def test_overhead_share_is_overhead_hours_over_active_hours(tmp_path):
-    _, table = built(tmp_path)
-    simple, medium = classes(table)[("Feature", "simple")], classes(table)[("Feature", "medium")]
-    e = at_idle(simple, 1800)
-    assert e["overhead_hours"]["p50"] == dec("1.2")  # (0.75 + 0.3 + 0.15) for the record with 3 active hours
-    assert e["overhead_share"] == {"n": 5, "min": dec("0.4"), "p25": dec("0.4"), "p50": dec("0.4"), "p75": dec("0.4"), "max": dec("0.4")}
-    assert (e["human_wait_share"]["p50"], e["interruption_share"]["p50"], e["downtime_share"]["p50"]) == (dec("0.25"), dec("0.1"), dec("0.05"))
-    assert at_idle(medium, 300)["overhead_share"]["p50"] == dec("0.6") and at_idle(medium, 300)["downtime_hours"]["p50"] == 0
-
-
-def test_share_is_computed_in_whole_seconds_and_a_zero_active_record_has_none():
-    assert tb.share(dec("0.333333"), dec(1)) == dec("0.333333")
-    assert tb.share(dec(1), dec(0)) is None
-    zero = tb.figures(rec(1, merge=1, close=1, active=0, wait=0), THRESHOLDS)["by_threshold"][900]
-    assert "overhead_share" not in zero and zero["overhead_hours"] == 0 and zero["active_hours"] == 0
-
-
-def test_only_complete_records_enter_the_active_and_overhead_figures(tmp_path):
-    _, table = built(tmp_path)
-    bug = classes(table)[("Bug", "simple")]
-    assert bug["n_records"] == 1 and bug["elapsed_merge_hours"]["n"] == 1 and at_idle(bug, 900)["active_hours"]["n"] == 0
-    assert at_idle(bug, 900)["overhead_share"]["p50"] is None
-
-
-def test_close_only_records_have_the_close_end_but_not_the_merge_end(tmp_path):
-    _, table = built(tmp_path)
-    c = classes(table)[(None, "complex")]
-    assert c["elapsed_merge_hours"]["n"] == 0 and c["elapsed_close_hours"]["p50"] == dec(9)
-    assert table["counts"] == {"records": 13, "active_authoritative": 10, "elapsed_only": 3, "elapsed_merge": 12,
-                               "elapsed_close": 13, "non_public_records_not_included": 4}
-
-
-def test_class_order_is_fixed_with_no_type_last_and_complexity_words_in_order(tmp_path):
-    recs = [rec(1, None, "simple"), rec(2, "Feature", "complex"), rec(3, "Bug", "medium"), rec(4, "Feature", "simple"),
-            rec(5, "Bug", "simple"), rec(6, "Feature", None)]
-    _, table = built(tmp_path, recs)
-    assert [(c["issue_type"], c["complexity"]) for c in table["families"][0]["classes"]] == [
-        ("Bug", "simple"), ("Bug", "medium"), ("Feature", "simple"), ("Feature", "complex"), ("Feature", None), (None, "simple")]
-
-
-# ---- the allowance illustration ----
-
-def test_the_allowance_illustration_follows_the_stored_rule(tmp_path):
-    _, table = built(tmp_path)
-    a = table["allowance_illustration"]
-    # 10 complete records at the middle threshold; sorted shares, element floor(9 * 0.5) = 4
-    assert (a["idle_seconds"], a["n"]) == (900, 10) and a["rule"] == POLICY["standard_allowance"]["illustration_rule"]
-    assert a["percent"] == {"human_wait": 25, "interruption": 10, "downtime": 0, "overhead": 40}
-    assert a["median_share"]["overhead"] == dec("0.4")
-
-
-def test_fewer_than_five_qualifying_records_give_no_illustration(tmp_path):
-    folder, table = built(tmp_path, population()[:4] + population()[10:])
-    assert table["allowance_illustration"]["text"] == "no illustration: fewer than 5 records"
-    assert "percent" not in table["allowance_illustration"]
-    assert "no illustration: fewer than 5 records" in section((folder / "table-report.md").read_text(), "## Overhead on top of working time")
-
-
-def test_the_constants_match_the_stored_rule():
-    assert f"fewer than {tb.MIN_ILLUSTRATION} records" in POLICY["standard_allowance"]["illustration_rule"]
-    assert tb.NO_ILLUSTRATION == f"no illustration: fewer than {tb.MIN_ILLUSTRATION} records"
-
-
-def test_percent_rounds_to_the_nearest_five_points_halves_up():
-    assert [tb.round_percent(Decimal(x)) for x in ("0.12", "0.125", "0.13", "0", "1.2", "0.024", "0.026")] == [10, 15, 15, 0, 120, 0, 5]
-
-
-# ---- files ----
-
-def test_table_json_holds_no_issue_number_and_no_record_key(tmp_path):
-    folder, _ = built(tmp_path)
-    text = (folder / "table.json").read_text()
-    assert not re.search(r"#\d", text) and "record_key" not in text and "issues/" not in text
-    assert '"thin"' not in text
-    assert text.endswith("}\n") and text.count("\n") == 1
-
-
-def test_two_builds_are_byte_identical(tmp_path):
-    folder, _ = built(tmp_path)
-    first = {n: (folder / n).read_bytes() for n in ("table.json", "table-report.md")}
-    for n in first:
-        (folder / n).unlink()
-    tb.run(folder)
-    assert {n: (folder / n).read_bytes() for n in first} == first
-    assert first["table-report.md"].endswith(b"\n") and not first["table-report.md"].endswith(b"\n\n")
-    assert not any(line != line.rstrip() for line in first["table-report.md"].decode().splitlines())
-    assert not re.search(r"20\d\d-\d\d-\d\dT", first["table.json"].decode())  # no run timestamp
-
-
-def test_the_first_paragraph_states_the_counts_and_the_public_only_rule(tmp_path):
-    folder, _ = built(tmp_path)
-    first = (folder / "table-report.md").read_text().split("\n\n")[1]
-    assert "13 records of public repositories" in first and "4 records of non-public repositories are not in it" in first
-    assert "10 records have authoritative active hours" in first and "3 have elapsed time only" in first
-    assert "at merge" in first and "at close" in first and "n 12" in first and "n 13" in first
-
-
-def test_the_report_states_n_for_every_class_and_both_clock_ends(tmp_path):
-    folder, table = built(tmp_path)
-    text = (folder / "table-report.md").read_text()
-    sizes = rows(section(text, "## Sample sizes and thin classes"))
-    assert len(sizes) == len(table["families"][0]["classes"]) and all(r[1].isdigit() for r in sizes)
-    figs = rows(section(text, "## Elapsed hours and active hours per class"))
-    assert all(r[2].isdigit() for r in figs)
-    names = {r[1] for r in figs}
-    assert {"elapsed hours at merge", "elapsed hours at close", "active hours, idle 900 s"} <= names
-
-
-def test_thin_lists_for_each_floor_and_n_only(tmp_path):
-    folder, _ = built(tmp_path)
-    text = section((folder / "table-report.md").read_text(), "## Sample sizes and thin classes")
-    lines = text.splitlines()
-
-    def active_line(header):
-        return next(lines[i + 1] for i, ln in enumerate(lines) if ln.startswith(header))
-
-    t5, t10, t15 = (active_line(f"- Thin at floor {f}") for f in (5, 10, 15))
-    assert "Feature / simple" not in t5 and "Bug / simple" in t5 and "Feature / complex" in t5  # n 5 is not below 5
-    assert "Feature / simple" in t10 and "Feature / medium" in t15
-    only = active_line("- Classes named `n only`")
-    assert "Bug / simple (n 0)" in only and "Feature / simple" not in only
-    merge_only = next(ln for ln in lines if ln.startswith("  - by n of elapsed hours at merge") and "n 1" in ln)
-    assert "Bug / simple (n 1)" in merge_only and "Feature / complex (n 1)" in merge_only
-
-
-def test_how_time_varies_with_complexity_states_n_ratio_and_thin_flags(tmp_path):
-    folder, _ = built(tmp_path)
-    text = section((folder / "table-report.md").read_text(), "## How time varies with complexity")
-    table_rows = rows(text)
-    assert table_rows and all(r[2].isdigit() for r in table_rows)
-    feature = text.split("#### Feature\n", 1)[1].split("\n#### ", 1)[0]
-    medium = next(r for r in rows(feature) if r[0] == "medium" and r[1] == "active hours, idle 900 s")
-    assert medium[2:] == ["5", "9.000", "12.000", "simple", "5", "3.000", "thin at 10, 15"]
-    merge = next(r for r in rows(feature) if r[0] == "medium" and r[1] == "elapsed hours at merge")
-    assert merge[3:8] == ["6.000", "8.000", "simple", "5", "2.000"]
-    complex_row = next(r for r in rows(feature) if r[0] == "complex" and r[1] == "elapsed hours at merge")
-    assert complex_row[3] == "n only" and complex_row[5:8] == ["medium", "5", "n only"]  # n 1 beside a lower class with n 5
-    assert "#### no type" in text and "#### Bug" in text
-
-
-def test_the_overhead_section_states_n_beside_each_figure_and_the_illustration(tmp_path):
-    folder, _ = built(tmp_path)
-    text = section((folder / "table-report.md").read_text(), "## Overhead on top of working time")
-    body = rows(text.split("### Illustration")[0])
-    assert body and all(r[3].isdigit() for r in body)
-    assert {r[2] for r in body} >= {"human wait hours", "interruption hours", "downtime hours", "overhead hours",
-                                    "overhead share (overhead / active hours)"}
-    share_row = next(r for r in body if r[0] == "Feature / simple" and r[1] == "900" and r[2].startswith("overhead share"))
-    assert share_row[3:7] == ["5", "0.400", "0.400", "0.400"]
-    assert "No record with complete coverage (n 0): Bug / simple; " in text
-    assert "human wait 25 percent, interruption 10 percent, downtime 0 percent, all overhead 40 percent" in text
-    assert POLICY["standard_allowance"]["illustration_rule"] in text
-
-
-def test_a_second_class_key_family_gets_the_same_figures_and_sections(tmp_path):
-    def word(r):
-        return "complex" if r["claim_complexity"] == "complex" or r["issue_number"] % 2 == 0 else "not-complex"
-
-    registry = {"name": "draft_registry", "words": ("not-complex", "complex"), "class_of": lambda r: (r["issue_type"], word(r))}
-    folder, table = built(tmp_path, families=(*tb.FAMILIES, registry))
-    assert [f["name"] for f in table["families"]] == ["evidence_only", "draft_registry"]
-    second = classes(table, 1)
-    assert second[("Feature", "complex")]["n_records"] + second[("Feature", "not-complex")]["n_records"] == 11
-    assert at_idle(second[("Feature", "complex")], 900)["overhead_share"]["n"] > 0
-    ratio = next(r for r in table["families"][1]["ratios"] if r["figure"] == "elapsed_merge_hours")
-    assert (ratio["complexity"], ratio["lower_complexity"]) == ("complex", "not-complex")
-    text = (folder / "table-report.md").read_text()
-    assert text.count("### issue type plus complex or not complex") == 4  # one per section
-    assert not re.search(r"#\d", (folder / "table.json").read_text())
-
-
-def test_a_manifest_that_does_not_match_the_folder_or_the_policy_is_refused(tmp_path):
-    folder = snapshot(tmp_path, population())
-    manifest = json.loads((folder / "manifest.json").read_text())
-    (folder / "manifest.json").write_text(json.dumps({**manifest, "snapshot_id": "other"}))
-    with pytest.raises(tb.TableError):
-        tb.run(folder)
-    (folder / "manifest.json").write_text(json.dumps({**manifest, "policy_sha256": "0" * 64}))
-    with pytest.raises(tb.TableError):
-        tb.run(folder)
-
-
-def test_floors_and_thresholds_come_from_the_policy(tmp_path):
-    _, table = built(tmp_path)
-    assert table["floors"] == POLICY["sample_floor"]["illustration"] == [5, 10, 15]
-    assert table["idle_thresholds_seconds"] == THRESHOLDS
diff --git a/.dev/estimation/subsystems.json b/.dev/estimation/subsystems.json
new file mode 100644
index 000000000..5de4b6a57
--- /dev/null
+++ b/.dev/estimation/subsystems.json
@@ -0,0 +1,483 @@
+{
+  "draft_notice": "DRAFT PROPOSAL for the repository IronbellyOrg/IronClaude. Clay reviews this file; nothing here is approved. The granularity of the registry decides routes: the structural word of a claim is complex when two or more entries are touched, so merging two entries into one makes fewer claims complex and splitting one makes more. No complexity cutoff, band or floor is chosen in this file; the entries below follow the layout of the repository as it is today and were not tuned to any figure.",
+  "repository": "IronbellyOrg/IronClaude",
+  "ignore": [
+    ".dev/",
+    ".claude/"
+  ],
+  "entries": [
+    {
+      "name": "issue-claims",
+      "capability": "Claims, creates and closes out GitHub issues (/sc:issue and /sc:closeout) and writes the issue summary and the launch prompt.",
+      "boundary": "The claim comment marker sc:issue:claim, the files under .dev/issues/<N>/ and the Orca worktree launch call.",
+      "prefixes": [
+        "src/superclaude/skills/sc-issue-protocol/",
+        "src/superclaude/skills/sc-closeout-protocol/",
+        "src/superclaude/commands/issue.md",
+        "src/superclaude/commands/closeout.md",
+        "src/superclaude/agents/issue-worker-",
+        "src/superclaude/cli/issue_pipeline/",
+        "tests/issue_pipeline/",
+        "tests/skills/test_issue_",
+        "tests/skills/test_closeout_protocol.py",
+        "tests/skills/test_clickup_claim.py",
+        "tests/commands/test_issue_command.py",
+        "tests/commands/test_closeout_command.py"
+      ]
+    },
+    {
+      "name": "issue-watcher",
+      "capability": "Watches issues for the trigger label and launches the claim pipeline per Project Status stage.",
+      "boundary": "The watcher audit records (approved_at, launched, claimed events) and the per-stage prompts.",
+      "prefixes": [
+        "src/superclaude/cli/issue_watch/",
+        "tests/issue_watch/"
+      ]
+    },
+    {
+      "name": "pr-review-monitor",
+      "capability": "Opens a pull request on the fork and runs the review auto-remediation monitor (/sc:pr-submit).",
+      "boundary": "The pull request monitor log and the review reply and resolve calls.",
+      "prefixes": [
+        "src/superclaude/pr_submit/",
+        "src/superclaude/skills/sc-pr-submit-protocol/",
+        "src/superclaude/commands/pr-submit.md",
+        "tests/pr_submit/"
+      ]
+    },
+    {
+      "name": "reflect-audit",
+      "capability": "Tiered reflection of a plan or finished work against its spec, with reviewer ensemble and write-back (/sc:reflect).",
+      "boundary": "The reflect verdict and contract files and the reviewer isolation rules.",
+      "prefixes": [
+        "src/superclaude/cli/reflect/",
+        "src/superclaude/skills/sc-reflect-protocol/",
+        "src/superclaude/commands/reflect.md",
+        "src/superclaude/agents/reflect-reviewer.md",
+        "tests/cli/reflect/",
+        "tests/skills/test_reflect_",
+        "scripts/reflect_"
+      ]
+    },
+    {
+      "name": "troubleshooting",
+      "capability": "Tiered debugging with hypothesis cards, calibration and an evidence validator (/sc:troubleshoot).",
+      "boundary": "The troubleshoot report and hypothesis card files.",
+      "prefixes": [
+        "src/superclaude/skills/sc-troubleshoot-protocol/",
+        "src/superclaude/commands/troubleshoot.md",
+        "src/superclaude/agents/troubleshoot-analyst.md",
+        "src/superclaude/agents/confidence-calibrator.md",
+        "src/superclaude/agents/evidence-validator.md",
+        "tests/troubleshoot/"
+      ]
+    },
+    {
+      "name": "workflow-and-implementation",
+      "capability": "Turns a spec into a phased plan and executes it (/sc:workflow, /sc:implement, /sc:task, tasklists and roadmaps).",
+      "boundary": "The plan package under .dev/tasks/, its progress ledger and the per-task acceptance criteria.",
+      "prefixes": [
+        "src/superclaude/skills/sc-workflow-protocol/",
+        "src/superclaude/skills/sc-implement-protocol/",
+        "src/superclaude/skills/sc-task-protocol/",
+        "src/superclaude/skills/sc-tasklist-protocol/",
+        "src/superclaude/skills/sc-roadmap-protocol/",
+        "src/superclaude/skills/sc-validate-roadmap-protocol/",
+        "src/superclaude/commands/workflow.md",
+        "src/superclaude/commands/implement.md",
+        "src/superclaude/commands/task.md",
+        "src/superclaude/agents/implement-retry-adviser.md",
+        "src/superclaude/agents/workflow-reviser.md",
+        "src/superclaude/templates/workflow/",
+        "plugins/superclaude/skills/sc-workflow-protocol/",
+        "plugins/superclaude/skills/sc-implement-protocol/",
+        "plugins/superclaude/agents/implement-retry-adviser.md",
+        "plugins/superclaude/agents/workflow-reviser.md",
+        "tests/skills/test_implement_",
+        "tests/skills/test_workflow_",
+        "tests/skills/test_task_workspace_",
+        "tests/commands/test_workflow_command.py"
+      ]
+    },
+    {
+      "name": "pipeline-engine",
+      "capability": "The shared step executor and the analysis passes (guards, invariants, data flow, conflicts) that CLI pipelines run on.",
+      "boundary": "The step, gate and deliverable models in src/superclaude/cli/pipeline/.",
+      "prefixes": [
+        "src/superclaude/cli/pipeline/",
+        "tests/pipeline/"
+      ]
+    },
+    {
+      "name": "repo-audit",
+      "capability": "Multi-pass read-only repository audit that produces cleanup recommendations (/sc:cleanup-audit).",
+      "boundary": "The audit batch reports and the final audit report.",
+      "prefixes": [
+        "src/superclaude/cli/audit/",
+        "src/superclaude/skills/sc-cleanup-audit-protocol/",
+        "src/superclaude/commands/cleanup-audit.md",
+        "src/superclaude/agents/audit-",
+        "tests/audit/",
+        "tests/audit-trail/"
+      ]
+    },
+    {
+      "name": "cli-eval",
+      "capability": "Authors and runs cliEval suites that exercise the CLI in isolated homes (/sc:cli-eval).",
+      "boundary": "The suite manifests, the isolated HOME rules and the run summary schema.",
+      "prefixes": [
+        "src/superclaude/cli/eval/",
+        "src/superclaude/skills/sc-cli-eval-protocol/",
+        "src/superclaude/commands/cli-eval.md",
+        "src/superclaude/agents/eval-",
+        "tests/cli/eval/"
+      ]
+    },
+    {
+      "name": "review-and-swarm",
+      "capability": "Multi-model code review: the swarm CLI and wizard, bare reviews and the Auggie review.",
+      "boundary": "The review brief, the severity rule and the swarm run artefacts.",
+      "prefixes": [
+        "src/superclaude/cli/swarm/",
+        "src/superclaude/cli/review/",
+        "src/superclaude/skills/sc-swarm-wizard-protocol/",
+        "src/superclaude/skills/sc-bare-review/",
+        "src/superclaude/skills/sc-auggie-review-protocol/",
+        "src/superclaude/commands/swarm-wizard.md",
+        "src/superclaude/commands/auggie-review.md",
+        "src/superclaude/agents/auggie-reviewer.md",
+        "tests/swarm/",
+        "tests/review/",
+        "tests/skills/test_review_",
+        "tests/commands/test_auggie_review_",
+        "scripts/swarm_env_readiness.sh",
+        "scripts/run_swarm_real_e2e.sh"
+      ]
+    },
+    {
+      "name": "observe-and-sweep",
+      "capability": "Reads Orca runs and sessions and reports their state (the observer, the sweep and the run ledger).",
+      "boundary": "The observer snapshot schema and the sweep report.",
+      "prefixes": [
+        "src/superclaude/cli/observe/",
+        "src/superclaude/cli/sweep/",
+        "src/superclaude/skills/sc-sweep-protocol/",
+        "src/superclaude/commands/sweep.md",
+        "tests/observe/",
+        "tests/sweep/",
+        "tests/run_ledger/",
+        "tests/commands/test_sweep_command.py"
+      ]
+    },
+    {
+      "name": "recommend-routing",
+      "capability": "Chooses which command, skill or agent a goal should go to (/sc:recommend and the routing guide).",
+      "boundary": "The routing table in HOW-WE-WORK.md and the recommend prompt contract.",
+      "prefixes": [
+        "src/superclaude/cli/recommend/",
+        "src/superclaude/skills/sc-recommend/",
+        "plugins/superclaude/skills/sc-recommend/",
+        "src/superclaude/commands/recommend.md",
+        "src/superclaude/core/HOW-WE-WORK.md",
+        "tests/recommend/",
+        "tests/core/test_how_we_work_",
+        "tests/skills/test_sc_recommend_",
+        "tests/commands/test_routing_plugin_parity.py"
+      ]
+    },
+    {
+      "name": "code-graph",
+      "capability": "Code graph readiness, dependents and impact reports (/sc:graph, /sc:impact) and the codegraph installer.",
+      "boundary": "The code graph index state and the CODEGRAPH guide.",
+      "prefixes": [
+        "src/superclaude/skills/sc-graph-protocol/",
+        "src/superclaude/skills/sc-impact-protocol/",
+        "src/superclaude/commands/graph.md",
+        "src/superclaude/commands/impact.md",
+        "src/superclaude/cli/install_codegraph.py",
+        "src/superclaude/core/CODEGRAPH.md",
+        "tests/cli/test_install_codegraph.py",
+        "tests/cli/test_codegraph_",
+        "tests/core/test_codegraph_guide.py",
+        "tests/commands/test_graph_command.py",
+        "tests/commands/test_impact_command.py",
+        "tests/skills/test_codegraph_adoption.py"
+      ]
+    },
+    {
+      "name": "git-guards",
+      "capability": "Git commit and push guards and the git protocol (/sc:git, pre-commit checks, the vcs helper).",
+      "boundary": "The commit message check, the hook refusal contract and the branch rules.",
+      "prefixes": [
+        "src/superclaude/skills/sc-git-protocol/",
+        "plugins/superclaude/skills/sc-git-protocol/",
+        "src/superclaude/commands/git.md",
+        "commands/sc-git.md",
+        "scripts/precommit_",
+        "tests/vcs/",
+        "tests/test_precommit_evidence_exclusions.py",
+        "tests/skills/test_git_protocol.py",
+        "tests/commands/test_git_command.py"
+      ]
+    },
+    {
+      "name": "worktree-cleanup",
+      "capability": "Lists worktrees, saves finished work and removes the ones that are safe to remove (/sc:worktrees).",
+      "boundary": "The worktree keep-or-remove verdicts and the evidence copy.",
+      "prefixes": [
+        "scripts/worktree_cleanup",
+        "src/superclaude/commands/worktrees.md",
+        "tests/worktree_cleanup/"
+      ]
+    },
+    {
+      "name": "merged-pr-log",
+      "capability": "Writes the log of merged pull requests.",
+      "boundary": "The merged pull request log file and its Orca automation.",
+      "prefixes": [
+        "scripts/merged_pr_log",
+        "tests/merged_pr_log/"
+      ]
+    },
+    {
+      "name": "repo-governance",
+      "capability": "Branch protection rulesets, CI workflows, and the issue and pull request templates of the repository.",
+      "boundary": "The ruleset JSON files, the workflow files and the templates under .github/.",
+      "prefixes": [
+        ".github/",
+        "scripts/apply_org_rulesets.py",
+        "tests/org_rulesets/",
+        "tests/docs/test_branch_protection_rulesets.py"
+      ]
+    },
+    {
+      "name": "session-hooks",
+      "capability": "Hooks that run inside a Claude Code session (freshness, launch level guard, bare python block, Auggie first).",
+      "boundary": "The hooks.json registration and each hook's stdin and stdout contract.",
+      "prefixes": [
+        "src/superclaude/hooks/",
+        "plugins/superclaude/hooks/",
+        "src/superclaude/cli/install_hooks.py",
+        "tests/hooks/",
+        "tests/cli/test_install_hooks.py"
+      ]
+    },
+    {
+      "name": "pm-agent-library",
+      "capability": "The Python library and pytest plugin: confidence check, self check, reflexion, token budget and parallel execution.",
+      "boundary": "The public functions of pm_agent and execution and the pytest plugin entry point.",
+      "prefixes": [
+        "src/superclaude/pm_agent/",
+        "src/superclaude/execution/",
+        "src/superclaude/contracts/",
+        "src/superclaude/tools/",
+        "src/superclaude/pytest_plugin.py",
+        "src/superclaude/skills/confidence-check/",
+        "plugins/superclaude/skills/confidence-check/",
+        "skills/confidence-check/",
+        "tests/unit/test_confidence.py",
+        "tests/unit/test_reflexion",
+        "tests/unit/test_self_check.py",
+        "tests/unit/test_token_budget.py",
+        "tests/contracts/",
+        "tests/integration/"
+      ]
+    },
+    {
+      "name": "installer-and-cli",
+      "capability": "The superclaude command line, the installer of core files, commands, agents, skills and the packaging of the plugin.",
+      "boundary": "The CLI groups, the install targets under ~/.claude/ and pyproject.toml.",
+      "prefixes": [
+        "src/superclaude/cli/",
+        "src/superclaude/__init__.py",
+        "src/superclaude/__version__.py",
+        "src/superclaude/scripts/",
+        "plugins/superclaude/scripts/",
+        "plugins/superclaude/__init__.py",
+        "scripts/build_superclaude_plugin.py",
+        "scripts/verify_deps.py",
+        "scripts/dependency_baseline.txt",
+        "scripts/cleanup.sh",
+        "scripts/githubhttps.sh",
+        "scripts/gen_retired_install_data.py",
+        "tests/cli/",
+        "tests/unit/",
+        "tests/conftest.py",
+        "tests/__init__.py",
+        "pyproject.toml",
+        "uv.lock",
+        "Makefile",
+        "update.sh",
+        "VERSION",
+        "package.json",
+        ".mcp.json"
+      ]
+    },
+    {
+      "name": "skill-and-command-library",
+      "capability": "The remaining skills, slash commands and agent definitions that no entry above owns.",
+      "boundary": "One SKILL.md, command file or agent file each, installed to ~/.claude/.",
+      "prefixes": [
+        "src/superclaude/skills/",
+        "src/superclaude/commands/",
+        "src/superclaude/agents/",
+        "src/superclaude/templates/",
+        "plugins/superclaude/skills/",
+        "plugins/superclaude/commands/",
+        "plugins/superclaude/agents/",
+        "skills/",
+        "commands/",
+        "agents/",
+        "tests/skills/",
+        "tests/commands/",
+        "tests/agents/"
+      ]
+    },
+    {
+      "name": "framework-core-docs",
+      "capability": "The framework text that is installed into every session: core rules, modes, MCP guides, output styles and examples.",
+      "boundary": "The files that superclaude install copies to ~/.claude/ as core files.",
+      "prefixes": [
+        "src/superclaude/core/",
+        "src/superclaude/rules/",
+        "src/superclaude/modes/",
+        "src/superclaude/mcp/",
+        "src/superclaude/output-styles/",
+        "src/superclaude/examples/",
+        "plugins/superclaude/core/",
+        "plugins/superclaude/rules/",
+        "plugins/superclaude/modes/",
+        "plugins/superclaude/mcp/",
+        "plugins/superclaude/examples/",
+        "tests/core/",
+        "CLAUDE.md",
+        "AGENTS.md",
+        "KNOWLEDGE.md"
+      ]
+    },
+    {
+      "name": "documentation",
+      "capability": "User guides, developer guides, design notes, references and the release notes.",
+      "boundary": "Prose under docs/ and the top-level project documents.",
+      "prefixes": [
+        "docs/",
+        "tests/docs/",
+        "README.md",
+        "CONTRIBUTING.md",
+        "SECURITY.md",
+        "NOTICE",
+        "LICENSE",
+        "PROJECT_INDEX"
+      ]
+    }
+  ],
+  "restates": [
+    {
+      "prefix": "CHANGELOG.md",
+      "sources": [
+        "src/superclaude/",
+        "plugins/superclaude/",
+        "scripts/"
+      ],
+      "entry": "documentation"
+    },
+    {
+      "prefix": "docs/user-guide/commands.md",
+      "sources": [
+        "src/superclaude/commands/",
+        "src/superclaude/skills/"
+      ],
+      "entry": "skill-and-command-library"
+    },
+    {
+      "prefix": "docs/user-guide/flags.md",
+      "sources": [
+        "src/superclaude/commands/",
+        "src/superclaude/core/"
+      ],
+      "entry": "skill-and-command-library"
+    },
+    {
+      "prefix": "docs/user-guide/agents.md",
+      "sources": [
+        "src/superclaude/agents/"
+      ],
+      "entry": "skill-and-command-library"
+    },
+    {
+      "prefix": "docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md",
+      "sources": [
+        "src/superclaude/commands/",
+        "src/superclaude/skills/",
+        "src/superclaude/agents/"
+      ],
+      "entry": "skill-and-command-library"
+    },
+    {
+      "prefix": "docs/reference/model-aliases.md",
+      "sources": [
+        "src/superclaude/cli/"
+      ],
+      "entry": "installer-and-cli"
+    },
+    {
+      "prefix": "docs/designs/sc-issue",
+      "sources": [
+        "src/superclaude/skills/sc-issue-protocol/",
+        "src/superclaude/cli/issue_pipeline/"
+      ],
+      "entry": "issue-claims"
+    },
+    {
+      "prefix": "docs/designs/sc-closeout.md",
+      "sources": [
+        "src/superclaude/skills/sc-closeout-protocol/"
+      ],
+      "entry": "issue-claims"
+    },
+    {
+      "prefix": "docs/designs/issue-pipeline",
+      "sources": [
+        "src/superclaude/cli/issue_pipeline/",
+        "src/superclaude/skills/sc-issue-protocol/"
+      ],
+      "entry": "issue-claims"
+    },
+    {
+      "prefix": "docs/designs/issue-watcher",
+      "sources": [
+        "src/superclaude/cli/issue_watch/"
+      ],
+      "entry": "issue-watcher"
+    },
+    {
+      "prefix": "docs/memory/reflect/",
+      "sources": [
+        "src/superclaude/cli/reflect/",
+        "src/superclaude/skills/sc-reflect-protocol/"
+      ],
+      "entry": "reflect-audit"
+    },
+    {
+      "prefix": "docs/guides/reflect-cli-tools-guide.md",
+      "sources": [
+        "src/superclaude/cli/reflect/"
+      ],
+      "entry": "reflect-audit"
+    },
+    {
+      "prefix": "docs/user-guide/eval-pipeline.md",
+      "sources": [
+        "src/superclaude/cli/eval/"
+      ],
+      "entry": "cli-eval"
+    },
+    {
+      "prefix": "docs/user-guide/observer.md",
+      "sources": [
+        "src/superclaude/cli/observe/"
+      ],
+      "entry": "observe-and-sweep"
+    }
+  ]
+}
diff --git a/.dev/estimation/tools/classify_paths.py b/.dev/estimation/tools/classify_paths.py
new file mode 100644
index 000000000..f82a30ce1
--- /dev/null
+++ b/.dev/estimation/tools/classify_paths.py
@@ -0,0 +1,222 @@
+"""The one path classifier: changed paths to registry entries, plus the structural complexity word.
+
+The registry is ``.dev/estimation/subsystems.json`` (a draft proposal for Clay). Rules, in order:
+
+1. A path under an ``ignore`` prefix is ignored (counts 0 and is its own accounting bucket).
+2. Any other path is matched to the entry (or ``restates`` link) with the longest matching prefix, by string prefix.
+3. A path no prefix matches is listed as ``unmapped:<top folder>`` (``unmapped:.`` for a file at the repository root).
+4. Distinct entries are counted. A ``restates`` path is mapped; it adds its link's entry only when the change touches
+   none of the link's listed sources (it counts 1), and nothing when it touches one (it counts 0).
+
+Per pull request three accounting outputs (mapped, ignored, unmapped paths) are returned, and their total must equal the
+acquired paths of that pull request. A pull request flagged ``files_truncated`` is counted separately and never counts as
+passing that check (X-001).
+
+The structural word is ``complex`` when two or more entries are touched or an issue label of ``FLAG_LABELS`` is set,
+else ``not-complex``. The issue labels ``security`` and ``data-migration`` are the source of the flag; whether the
+repository really uses those label names is UNVERIFIED (see ``registry-per-claim.md``). No cutoff, band or floor
+is chosen here beyond the two-entry rule of the issue protocol's complexity table.
+
+Standard library only; no other tool module is imported.
+"""
+from __future__ import annotations
+
+import json
+from pathlib import Path
+
+FLAG_LABELS = ("security", "data-migration")
+COMPLEX = "complex"
+NOT_COMPLEX = "not-complex"
+MIN_ENTRIES_FOR_COMPLEX = 2
+MAPPED, IGNORED, UNMAPPED = "mapped", "ignored", "unmapped"
+PASS, FAIL, TRUNCATED = "pass", "fail", "truncated"
+REQUIRED_IGNORE = (".dev/", ".claude/")
+ENTRY_FIELDS = ("name", "capability", "boundary")
+
+
+class RegistryError(Exception):
+    """The registry file does not meet the rules of the draft."""
+
+
+class AccountingError(Exception):
+    """mapped plus ignored plus unmapped paths differ from the acquired paths of a pull request."""
+
+
+def _text(value):
+    return isinstance(value, str) and bool(value.strip())
+
+
+def _text_list(value):
+    return isinstance(value, list) and bool(value) and all(_text(v) for v in value)
+
+
+class Registry:
+    """A validated registry. ``rules`` is the list of ``(prefix, entry name, restates link or None)``."""
+
+    def __init__(self, data):
+        self.data = validate(data)
+        self.ignore = tuple(data["ignore"])
+        self.rules = [(p, e["name"], None) for e in data["entries"] for p in e["prefixes"]]
+        self.rules += [(r["prefix"], r["entry"], r) for r in data.get("restates", [])]
+        self.names = [e["name"] for e in data["entries"]]
+
+    def bucket(self, path):
+        """``(ignored, None, None)``, ``(mapped, entry name, restates link or None)`` or ``(unmapped, label, None)``."""
+        if path.startswith(self.ignore):
+            return (IGNORED, None, None)
+        best = None
+        for prefix, name, link in self.rules:
+            if path.startswith(prefix) and (best is None or len(prefix) > len(best[0])):
+                best = (prefix, name, link)
+        if best is None:
+            top = path.split("/", 1)[0] if "/" in path else "."
+            return (UNMAPPED, f"unmapped:{top}", None)
+        return (MAPPED, best[1], best[2])
+
+
+def validate(data):
+    """Raise RegistryError unless ``data`` is a registry this classifier accepts; return it."""
+    if not isinstance(data, dict):
+        raise RegistryError("the registry is not a JSON object")
+    if not _text(data.get("draft_notice")):
+        raise RegistryError("the registry has no draft_notice header")
+    ignore = data.get("ignore")
+    if not _text_list(ignore) or any(r not in ignore for r in REQUIRED_IGNORE):
+        raise RegistryError(f"ignore must be a list that holds {list(REQUIRED_IGNORE)}")
+    entries = data.get("entries")
+    if not isinstance(entries, list) or not entries:
+        raise RegistryError("the registry has no entries")
+    names, seen = [], {}
+    for i, entry in enumerate(entries):
+        if not isinstance(entry, dict):
+            raise RegistryError(f"entry {i} is not an object")
+        for field in ENTRY_FIELDS:
+            if not _text(entry.get(field)):
+                raise RegistryError(f"entry {i} ({entry.get('name')!r}) has an empty {field}")
+        if not _text_list(entry.get("prefixes")):
+            raise RegistryError(f"entry {i} ({entry['name']!r}) has an empty prefix list")
+        names.append(entry["name"])
+        for prefix in entry["prefixes"]:
+            _claim_prefix(seen, prefix, entry["name"], ignore)
+    if len(set(names)) != len(names):
+        raise RegistryError("entry names are not unique")
+    for i, link in enumerate(data.get("restates", [])):
+        if not isinstance(link, dict) or not _text(link.get("prefix")) or not _text_list(link.get("sources")):
+            raise RegistryError(f"restates link {i} needs a prefix and a non-empty list of sources")
+        if link.get("entry") not in names:
+            raise RegistryError(f"restates link {i} names an unknown entry {link.get('entry')!r}")
+        _claim_prefix(seen, link["prefix"], f"restates {link['prefix']}", ignore)
+        if any(s.startswith(tuple(ignore)) for s in link["sources"]):
+            raise RegistryError(f"restates link {i} lists an ignored path as a source")
+    return data
+
+
+def _claim_prefix(seen, prefix, owner, ignore):
+    if prefix.startswith(tuple(ignore)):
+        raise RegistryError(f"prefix {prefix!r} of {owner} lies under an ignored folder")
+    if prefix in seen:
+        raise RegistryError(f"prefix {prefix!r} is held by both {seen[prefix]} and {owner}")
+    seen[prefix] = owner
+
+
+def load_registry(path):
+    try:
+        data = json.loads(Path(path).read_text(encoding="utf-8"))
+    except (OSError, ValueError) as err:
+        raise RegistryError(f"cannot read the registry {path}: {err}") from err
+    return Registry(data)
+
+
+# ---- classification ----
+
+def classify(paths, registry, change_paths=None):
+    """Classify ``paths`` (one pull request, or a whole change when ``change_paths`` is None).
+
+    ``change_paths`` is every path of the change (all linked pull requests); it decides whether a ``restates`` path
+    touches a source. Returns the three accounting lists, the distinct entries and the unmapped labels.
+    """
+    paths = list(paths)
+    touched = paths if change_paths is None else list(change_paths)
+    mapped, ignored, unmapped, labels, entries, restated = [], [], [], set(), set(), []
+    for path in paths:
+        kind, name, link = registry.bucket(path)
+        if kind == IGNORED:
+            ignored.append(path)
+        elif kind == UNMAPPED:
+            unmapped.append(path)
+            labels.add(name)
+        else:
+            mapped.append(path)
+            if link is None:
+                entries.add(name)
+            else:
+                counts = not any(t.startswith(tuple(link["sources"])) for t in touched)
+                restated.append({"path": path, "entry": name, "counts": 1 if counts else 0})
+                if counts:
+                    entries.add(name)
+    return {"entries": sorted(entries), "entry_count": len(entries), "mapped": mapped, "ignored": ignored,
+            "unmapped": unmapped, "unmapped_labels": sorted(labels), "restates": restated}
+
+
+def accounting(result, acquired):
+    """The three bucket counts against the acquired paths: ``ok`` needs equal counts and equal path lists."""
+    acquired = list(acquired)
+    held = result["mapped"] + result["ignored"] + result["unmapped"]
+    return {"acquired": len(acquired), "mapped": len(result["mapped"]), "ignored": len(result["ignored"]),
+            "unmapped": len(result["unmapped"]), "ok": len(held) == len(acquired) and sorted(held) == sorted(acquired)}
+
+
+def check_accounting(result, acquired):
+    """Raise AccountingError unless mapped plus ignored plus unmapped equal the acquired paths."""
+    acc = accounting(result, acquired)
+    if not acc["ok"]:
+        raise AccountingError(
+            f"mapped {acc['mapped']} + ignored {acc['ignored']} + unmapped {acc['unmapped']} differ from "
+            f"{acc['acquired']} acquired paths")
+    return acc
+
+
+def structural_word(entry_count, flagged):
+    """``complex`` for two or more entries or a security or data-migration flag, else ``not-complex``."""
+    return COMPLEX if entry_count >= MIN_ENTRIES_FOR_COMPLEX or flagged else NOT_COMPLEX
+
+
+def flag_labels(labels):
+    """The labels of ``FLAG_LABELS`` found among issue labels (case-insensitive), sorted."""
+    return sorted({str(label).strip().lower() for label in labels or []} & set(FLAG_LABELS))
+
+
+def classify_change(prs, registry, labels=()):
+    """Classify the change of one claim.
+
+    ``prs`` is a list of ``{"number", "paths", "files_truncated"}``, one per linked merged pull request.
+    A pull request with ``files_truncated`` is counted separately: its check is ``truncated``, never ``pass``.
+    """
+    every = [p for pr in prs for p in pr["paths"]]
+    whole = classify(every, registry)
+    flags = flag_labels(labels)
+    rows, labels_seen = [], set()
+    for pr in prs:
+        part = classify(pr["paths"], registry, every)
+        acc = accounting(part, pr["paths"])
+        status = TRUNCATED if pr.get("files_truncated") else PASS if acc["ok"] else FAIL
+        rows.append({"number": pr["number"], "acquired": acc["acquired"], "mapped": acc["mapped"],
+                     "ignored": acc["ignored"], "unmapped": acc["unmapped"],
+                     "files_truncated": bool(pr.get("files_truncated")), "check": status})
+        labels_seen.update(part["unmapped_labels"])
+    if not prs:
+        basis, word = "no-linked-pr", (COMPLEX if flags else None)
+    else:
+        basis = "files-truncated" if any(r["files_truncated"] for r in rows) else "paths"
+        word = structural_word(whole["entry_count"], bool(flags))
+    return {"entries": whole["entries"], "entry_count": whole["entry_count"], "flag_labels": flags,
+            "structural": word, "basis": basis, "unmapped_labels": sorted(labels_seen), "prs": rows,
+            "paths": {"acquired": sum(r["acquired"] for r in rows), "mapped": sum(r["mapped"] for r in rows),
+                      "ignored": sum(r["ignored"] for r in rows), "unmapped": sum(r["unmapped"] for r in rows)}}
+
+
+def structural_of(sub):
+    """The structural word a stored ``subsystems`` value implies (the same rule as ``classify_change``)."""
+    if sub["basis"] == "no-linked-pr":
+        return COMPLEX if sub["flag_labels"] else None
+    return structural_word(sub["entry_count"], bool(sub["flag_labels"]))
diff --git a/.dev/estimation/tools/rebuild.py b/.dev/estimation/tools/rebuild.py
new file mode 100644
index 000000000..35e229052
--- /dev/null
+++ b/.dev/estimation/tools/rebuild.py
@@ -0,0 +1,101 @@
+"""Rebuild a finished snapshot with the draft subsystem registry so every record carries ``subsystems`` (no network).
+
+Run from the repository root: ``uv run python -I .dev/estimation/tools/rebuild.py <first snapshot id>``.
+
+The rebuild reads raw pages, the survey files and the transcript interval file from the folders of the first snapshot
+(``dataset/<id>/`` and ``local/<id>/``), runs no acquisition, writes the rebuilt records into the pending folders,
+computes the new identifier (the registry hash is one of its inputs), finalizes so the new records sit under it, and runs
+the table on the new snapshot. It copies none of its inputs: the new manifest names the first snapshot in
+``input_snapshot`` and holds the same raw hashes, so the 69 MB raw folder stays in one place. The first snapshot is never
+written to.
+"""
+from __future__ import annotations
+
+import json
+import shutil
+import sys
+from pathlib import Path
+
+try:
+    from tools import acquire, build_dataset, classify_paths, table, visibility
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import acquire, build_dataset, classify_paths, table, visibility
+
+
+class RebuildError(build_dataset.BuildError):
+    """A rebuild that stops before it publishes anything."""
+
+
+def raw_folder(repo, vis, public_in, local_in):
+    return (Path(public_in) if vis == visibility.PUBLIC else Path(local_in)) / "raw" / repo.replace("/", "__")
+
+
+def issue_labels(folder):
+    """``{issue number: [label names]}`` of the stored issue pages of one repository."""
+    out = {}
+    for issue in acquire.load_pages(folder, "issues"):
+        if "pull_request" not in issue:
+            out[issue["number"]] = [lab["name"] if isinstance(lab, dict) else lab for lab in issue.get("labels") or []]
+    return out
+
+
+def truncated_pull_requests(folder):
+    """``{pull request number: files_truncated}`` from the stored index of one repository."""
+    index = acquire.load_pages(folder, "index")[0]
+    return {int(n): bool(v["files_truncated"]) for n, v in index["pull_requests"].items()}
+
+
+def make_postprocess(registry, public_in, local_in):
+    """The ``postprocess(record, repo, vis)`` hook that fills ``subsystems`` with the result of ``classify_paths``."""
+    cache = {}
+
+    def inputs(repo, vis):
+        if repo not in cache:
+            folder = raw_folder(repo, vis, public_in, local_in)
+            cache[repo] = (issue_labels(folder), truncated_pull_requests(folder))
+        return cache[repo]
+
+    def fill(rec, repo, vis):
+        labels, truncated = inputs(repo, vis)
+        prs = [{"number": p["number"], "paths": p["changed_paths"], "files_truncated": truncated.get(p["number"], False)}
+               for p in rec["merged_prs"]]
+        rec["subsystems"] = classify_paths.classify_change(prs, registry, labels.get(rec["issue_number"], []))
+
+    return fill
+
+
+def rebuild(first_id, root=visibility.ROOT, registry_path=None, summary_dir=".dev/issues"):
+    """Rebuild snapshot ``first_id`` with the registry; return the new snapshot identifier."""
+    root = Path(root)
+    public_in, local_in = root / "dataset" / first_id, root / "local" / first_id
+    if not (public_in / "manifest.json").is_file() or not (public_in / "survey.json").is_file():
+        raise RebuildError(f"{public_in} is not a finished snapshot (manifest.json or survey.json missing)")
+    for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
+        if visibility.pending_root(side, root).exists():
+            raise RebuildError(f"{visibility.pending_root(side, root)} exists; a rebuild never overwrites a pending folder")
+    registry_path = Path(registry_path or root / "subsystems.json")
+    registry = classify_paths.load_registry(registry_path)
+    first = json.loads((public_in / "manifest.json").read_text(encoding="utf-8"))
+    interval = local_in / "transcript-intervals.jsonl"
+    try:
+        manifest = build_dataset.run(
+            root, public_in=public_in, local_in=local_in, postprocess=make_postprocess(registry, public_in, local_in),
+            summary_dir=summary_dir, interval_path=interval, registry_path=registry_path, input_snapshot=first_id)
+        same = (manifest["source_hashes"] == first["source_hashes"]
+                and manifest["transcript_interval_sha256"] == first["transcript_interval_sha256"])
+        if not same:
+            raise RebuildError("the inputs read for the rebuild differ from the hashes of the first snapshot")
+    except BaseException:  # nothing is published: remove the half-written pending folders this call made
+        for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
+            shutil.rmtree(visibility.pending_root(side, root), ignore_errors=True)
+        raise
+    sid = build_dataset.finalize(root)
+    table.run(root / "dataset" / sid)
+    return sid
+
+
+if __name__ == "__main__":
+    if len(sys.argv) != 2:
+        sys.exit("usage: rebuild.py <first snapshot id>")
+    print(f"new snapshot {rebuild(sys.argv[1])}")
diff --git a/.dev/estimation/tools/per_claim.py b/.dev/estimation/tools/per_claim.py
new file mode 100644
index 000000000..7d9d71252
--- /dev/null
+++ b/.dev/estimation/tools/per_claim.py
@@ -0,0 +1,340 @@
+"""Write ``evidence/registry-per-claim.md`` and its local twin from a snapshot built with the draft registry.
+
+Run from the repository root: ``uv run python -I .dev/estimation/tools/per_claim.py <snapshot id>``.
+
+The committed file lists, for every completed claim of a public repository with a linked merged pull request, the
+entry count, the recorded complexity word, the structural word (``classify_paths.py``), and the launch level and chain
+row each word gives today. For a non-public repository it holds counts only; its per-claim rows go to
+``local/evidence/registry-per-claim-local.md`` (never committed). Every number in either file is computed here from the
+snapshot; none is typed. The launch level and chain rows are taken from the installed issue protocol skill
+(``refs/claim.md`` Wave 5 step 3 and ``refs/chains.md``), which the file quotes; a mapping the skill does not give is
+labelled as such in the output.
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
+    from tools import build_dataset, classify_paths, rebuild, table, visibility
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import build_dataset, classify_paths, rebuild, table, visibility
+
+SKILL_REFS = Path.home() / ".claude" / "skills" / "sc-issue-protocol" / "refs"
+RECORDED_WORDS = ("simple", "medium", "complex")
+TYPES = ("feature", "bug")
+HOURS_LIMIT = Decimal(16)  # claim.md Wave 5 step 3: "effort is 16 hours or less"
+NOT_COMPLEX_ROW = "simple or medium (the skill has no row for not-complex)"
+SHARE = Decimal("0.01")
+
+
+class PerClaimError(Exception):
+    """A snapshot the per-claim writer refuses."""
+
+
+# ---- the skill's rules ----
+
+def launch_level(issue_type, word, hours):
+    """``(level, reason)`` by claim.md Wave 5 step 3 for a type, a complexity word and an effort in hours.
+
+    ``not-complex`` stands for ``simple`` or ``medium``: the rule treats both alike (the skill has no word not-complex).
+    """
+    kind = (issue_type or "").lower()
+    readable = kind in TYPES and word in (*RECORDED_WORDS, classify_paths.NOT_COMPLEX) and hours is not None
+    if not readable:
+        return "worktree", "could not read type, complexity or hours"
+    if kind == "bug":
+        return "full", "bug"
+    if word == "complex":
+        return "worktree", "complex feature"
+    if hours > HOURS_LIMIT:
+        return "worktree", "feature over 16 hours"
+    return "full", "simple or medium feature of 16 hours or less"
+
+
+def chain_row(issue_type, word):
+    """The chains.md default row for a type and a word (rows exist for Feature and Bug and for simple, medium, complex)."""
+    kind = (issue_type or "").lower()
+    if kind not in TYPES:
+        return f"no row (type {issue_type or 'none'})"
+    name = kind.capitalize()
+    if word in RECORDED_WORDS:
+        return f"{name}, {word}"
+    if word == classify_paths.NOT_COMPLEX:
+        return f"{name}, {NOT_COMPLEX_ROW}"
+    return "no row (word not readable)"
+
+
+def quotes(skill_dir):
+    """Verbatim lines the file quotes from the skill, with the sha256 of each source file; None when unreadable."""
+    skill_dir = Path(skill_dir)
+    try:
+        claim = (skill_dir / "claim.md").read_bytes()
+        chains = (skill_dir / "chains.md").read_bytes()
+    except OSError:
+        return None
+    claim_lines = claim.decode("utf-8").splitlines()
+    chain_lines = chains.decode("utf-8").splitlines()
+
+    def pick(lines, start):
+        return [ln.rstrip() for ln in lines if ln.startswith(start)]
+
+    return {"rubric": pick(claim_lines, "| complex |"), "level": pick(claim_lines, "3. Resolve the level"),
+            "rows": [ln.rstrip() for ln in chain_lines if ln.startswith(("| Feature, ", "| Bug, "))],
+            "claim_sha256": hashlib.sha256(claim).hexdigest(), "chains_sha256": hashlib.sha256(chains).hexdigest(),
+            "claim_path": shown(skill_dir / "claim.md"), "chains_path": shown(skill_dir / "chains.md")}
+
+
+def shown(path):
+    """A path with the home folder written as ``~`` so the committed text does not depend on the host."""
+    return str(path).replace(str(Path.home()), "~", 1)
+
+
+# ---- rows ----
+
+def differs(recorded, structural):
+    """True when the recorded word and the structural word disagree (complex against complex, simple or medium against not-complex)."""
+    return (recorded == "complex") != (structural == classify_paths.COMPLEX)
+
+
+def claim_row(rec):
+    """One per-claim row (a dict) of a record with a linked merged pull request, or None."""
+    sub = rec.get("subsystems")
+    if not sub or sub["basis"] == "no-linked-pr":
+        return None
+    hours = rec["claim_estimate_hours"]
+    recorded, structural = rec["claim_complexity"], sub["structural"]
+    return {
+        "claim": rec["record_key"], "repo": rec["repo"], "number": rec["issue_number"], "type": rec["issue_type"],
+        "entry_count": sub["entry_count"], "entries": sub["entries"], "recorded": recorded, "structural": structural,
+        "differs": differs(recorded, structural), "truncated": sub["basis"] == "files-truncated",
+        "level_recorded": launch_level(rec["issue_type"], recorded, hours),
+        "level_structural": launch_level(rec["issue_type"], structural, hours),
+        "row_recorded": chain_row(rec["issue_type"], recorded), "row_structural": chain_row(rec["issue_type"], structural),
+        "paths": sub["paths"], "checks": [p["check"] for p in sub["prs"]], "unmapped_labels": sub["unmapped_labels"],
+        "flag_labels": sub["flag_labels"],
+    }
+
+
+def percent(part, total):
+    return "n/a" if not total else f"{(Decimal(part) * 100 / Decimal(total)).quantize(SHARE)} percent"
+
+
+def md(headers, rows):
+    return table.md(headers, rows)
+
+
+def label_counts(raw_folders):
+    """``{label name: number of issues}`` over every stored issue of the given raw folders, and the issue total."""
+    counts, total = {}, 0
+    for folder in raw_folders:
+        for labels in rebuild.issue_labels(folder).values():
+            total += 1
+            for name in set(labels):
+                counts[name] = counts.get(name, 0) + 1
+    return counts, total
+
+
+# ---- text ----
+
+def repo_totals(rows):
+    paths = {k: sum(r["paths"][k] for r in rows) for k in ("acquired", "mapped", "ignored", "unmapped")}
+    checks = [c for r in rows for c in r["checks"]]
+    return paths, {k: checks.count(k) for k in (classify_paths.PASS, classify_paths.FAIL, classify_paths.TRUNCATED)}
+
+
+def level_text(pair):
+    return f"{pair[0]} ({pair[1]})"
+
+
+def claim_table(rows):
+    body = [[r["claim"], r["type"] or "none", r["entry_count"], r["recorded"] or "none", r["structural"],
+             "DIFFERS" if r["differs"] else "same", level_text(r["level_recorded"]), level_text(r["level_structural"]),
+             r["row_recorded"], r["row_structural"]] for r in sorted(rows, key=lambda x: (x["repo"], x["number"]))]
+    return md(["Claim", "Type", "Entries", "Recorded word", "Structural word", "Words", "Launch level, recorded word",
+               "Launch level, structural word", "Chain row, recorded word", "Chain row, structural word"], body)
+
+
+def skill_section(q, skill_dir):
+    lines = ["## Where the launch level, the chain row and the flag come from", ""]
+    if q is None:
+        return lines + [f"UNVERIFIED: the installed skill files under {skill_dir} could not be read, so nothing is quoted. "
+                        "The mapping coded in per_claim.py is used as it stands.", ""]
+    lines += [f"Read from `{q['claim_path']}` (sha256 {q['claim_sha256']}) and `{q['chains_path']}` (sha256 {q['chains_sha256']}). "
+              "The recorded complexity word is the word the claim comment holds (`simple`, `medium` or `complex`). "
+              "The skill's rubric row for it, verbatim:", ""]
+    lines += [f"> {ln}" for ln in q["rubric"]] or ["> UNVERIFIED: the rubric row was not found in the file."]
+    lines += ["", "The rule that turns the type, the complexity word and the effort estimate into a launch level (Wave 5 step 3), verbatim:", ""]
+    lines += [f"> {ln}" for ln in q["level"]] or ["> UNVERIFIED: step 3 was not found in the file."]
+    lines += ["", "The default chain rows (`refs/chains.md`), verbatim (the chain column is cut to the row name and tier line here; "
+              "the file has the full chains):", ""]
+    lines += [f"> {ln.split('|')[1].strip()} | {ln.split('|')[2].strip()}" for ln in q["rows"]] or ["> UNVERIFIED: no row found."]
+    return lines + ["", "How the structural word is mapped onto these rules, and where the skill gives no mapping:", "",
+                    "- The skill's launch rule reads the type, the complexity word and the hours. A launch level for the structural "
+                    "word uses the same rule with the structural word in place of the recorded word. The skill has no word "
+                    "`not-complex`; it is treated as `simple` or `medium`, which the launch rule treats alike.",
+                    "- Chain rows exist for the types Feature and Bug and the words simple, medium and complex. The structural word "
+                    "`complex` gives the row of that word. The word `not-complex` gives no single row: it stands for two rows, "
+                    "simple or medium, and the file says so instead of picking one. This mapping cannot be taken from the skill.",
+                    "- A type other than Feature or Bug (Task, or no type) is not one of the allowed words, so the rule gives "
+                    "`worktree` and there is no chain row. A claim whose effort is a range has no single number of hours and "
+                    "also gives `worktree`.",
+                    "- The effort in hours is the claim-time estimate in the record, and the type is the GitHub issue type in the record. "
+                    "The skill's rule reads both from the issue summary, which the dataset does not hold, so an issue with no GitHub "
+                    "issue type shows type none here and gets `worktree`, which can differ from the level the skill gave at the time.", ""]
+
+
+def flag_section(counts, total, flagged_public, flagged_nonpublic, nonpublic_claims):
+    names = ", ".join(classify_paths.FLAG_LABELS)
+    lines = ["## Source of the security and data-migration flag (UNVERIFIED)", "",
+             f"The flag is read from the issue labels {names}. UNVERIFIED: the skill's rubric says \"a security or data-migration "
+             "change\" but names no label, so these two label names are an assumption until Clay or the owner confirms them. "
+             f"The raw data of the public repositories holds {total} issues; the labels on them are:", ""]
+    lines += md(["Label", "Issues"], [[k, v] for k, v in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))]) if counts else ["No label."]
+    lines += ["", f"Issues of public repositories that carry one of the two labels: {sum(counts.get(n, 0) for n in classify_paths.FLAG_LABELS)}; "
+              f"claims in this table whose flag is set: {flagged_public}. Claims of non-public repositories whose flag is set: "
+              f"{flagged_nonpublic} of {nonpublic_claims} (counts only).", ""]
+    return lines
+
+
+def counts_section(rows):
+    paths, checks = repo_totals(rows)
+    cross = {(w, s): sum(1 for r in rows if r["recorded"] == w and r["structural"] == s)
+             for w in (*RECORDED_WORDS, None) for s in (classify_paths.NOT_COMPLEX, classify_paths.COMPLEX)}
+    differ = [r for r in rows if r["differs"]]
+    lines = ["## Counts for public repositories", "",
+             f"Claims with a linked merged pull request: {len(rows)}. Structural word `complex`: "
+             f"{sum(r['structural'] == classify_paths.COMPLEX for r in rows)}; `not-complex`: "
+             f"{sum(r['structural'] == classify_paths.NOT_COMPLEX for r in rows)}. Recorded word `complex`: "
+             f"{sum(r['recorded'] == 'complex' for r in rows)}. Claims where the two words differ: {len(differ)} "
+             "(complex against complex, and simple or medium against not-complex, count as the same word).", "",
+             *md(["Recorded word", "Structural not-complex", "Structural complex"],
+                 [[w or "none", cross[(w, classify_paths.NOT_COMPLEX)], cross[(w, classify_paths.COMPLEX)]]
+                  for w in (*RECORDED_WORDS, None) if any(cross[(w, s)] for s in (classify_paths.NOT_COMPLEX, classify_paths.COMPLEX))]),
+             "", f"Paths of these claims' pull requests: {paths['acquired']} acquired; {paths['mapped']} mapped to an entry "
+             f"({percent(paths['mapped'], paths['acquired'])}); {paths['ignored']} ignored under `.dev/` or `.claude/` "
+             f"({percent(paths['ignored'], paths['acquired'])}); {paths['unmapped']} unmapped "
+             f"({percent(paths['unmapped'], paths['acquired'])}). Accounting check per pull request (mapped plus ignored plus "
+             f"unmapped equals acquired): {checks['pass']} pass, {checks['fail']} fail, {checks['truncated']} counted separately "
+             "because their file list is truncated (not counted as passing).", ""]
+    unmapped = {}
+    for r in rows:
+        for label in r["unmapped_labels"]:
+            unmapped[label] = unmapped.get(label, 0) + 1
+    lines.append("Unmapped paths by top folder (claims that touch one): " + (
+        "; ".join(f"{k} {v}" for k, v in sorted(unmapped.items())) or "none") + ".")
+    return lines + [""]
+
+
+def one_entry_section(rows):
+    chosen = sorted((r for r in rows if r["recorded"] == "complex" and r["entry_count"] == 1), key=lambda r: (r["repo"], r["number"]))
+    lines = ["## Completed complex claims whose paths map to one entry", "",
+             f"Fixed list for this snapshot: claims of public repositories whose recorded word is `complex` and whose paths "
+             f"touch exactly one entry. n {len(chosen)} of {sum(r['recorded'] == 'complex' for r in rows)} recorded complex claims "
+             "with a linked merged pull request.", ""]
+    if chosen:
+        lines += md(["Claim", "Entry", "Structural word"], [[r["claim"], r["entries"][0], r["structural"]] for r in chosen]) + [""]
+    return lines
+
+
+def differ_section(rows):
+    differ = [r for r in rows if r["differs"]]
+    lines = ["## Claims where the structural word differs from the recorded word", "",
+             f"n {len(differ)} of {len(rows)}. Each is also marked DIFFERS in the table below; none is left out.", ""]
+    if differ:
+        lines += md(["Claim", "Entries", "Recorded word", "Structural word"],
+                    [[r["claim"], r["entry_count"], r["recorded"] or "none", r["structural"]]
+                     for r in sorted(differ, key=lambda x: (x["repo"], x["number"]))]) + [""]
+    return lines
+
+
+def nonpublic_counts(by_repo):
+    rows = []
+    for repo, recs in sorted(by_repo.items()):
+        linked = [r for r in (claim_row(x) for x in recs) if r]
+        paths, _ = repo_totals(linked)
+        rows.append([repo, len(recs), len(linked), paths["mapped"], paths["ignored"], paths["unmapped"]])
+    return rows
+
+
+def render(public, nonpublic, manifest, registry_hash, counts, total_issues, quoted, skill_dir, local=False):
+    """The text of the committed file, or of the local file when ``local`` (per-claim rows of non-public repositories)."""
+    rows = [r for r in (claim_row(x) for x in public) if r]
+    by_repo = {}
+    for rec in nonpublic:
+        by_repo.setdefault(rec["repo"], []).append(rec)
+    sid = manifest["snapshot_id"]
+    if local:
+        lines = [f"# Registry per claim, non-public repositories (local only), snapshot {sid}", "",
+                 "This file is local only and is never committed (it sits under `.dev/estimation/local/`). It holds the per-claim rows "
+                 "of non-public repositories; the committed `registry-per-claim.md` holds counts only for them. Columns are as "
+                 "in the committed file; the structural word and the launch level and chain rows follow the same rules.", ""]
+        for repo, recs in sorted(by_repo.items()):
+            linked = [r for r in (claim_row(x) for x in recs) if r]
+            lines += [f"## {repo}", "", f"Claims with a linked merged pull request: {len(linked)} of {len(recs)} records.", "",
+                      *claim_table(linked), ""]
+        return "\n".join(lines).rstrip("\n") + "\n"
+    lines = [f"# Registry per claim, snapshot {sid}", "",
+             f"This file compares, for every completed claim of a public repository with a linked merged pull request, the "
+             f"recorded complexity word with the structural word of the draft subsystem registry "
+             f"(`.dev/estimation/subsystems.json`, sha256 {registry_hash}). The registry is a draft proposal for Clay, and the "
+             "granularity of the registry decides routes: the structural word is `complex` when two or more entries are touched "
+             "or the security or data-migration flag is set. No complexity cutoff, band or floor is chosen here. The structural word "
+             "is shown beside the recorded word; it replaces nothing. Every number is computed from the dataset of the snapshot by "
+             "`.dev/estimation/tools/per_claim.py`.", "",
+             *skill_section(quoted, skill_dir),
+             *flag_section(counts, total_issues, sum(1 for r in rows if r["flag_labels"]),
+                           sum(1 for rs in by_repo.values() for x in rs if (x.get("subsystems") or {}).get("flag_labels")),
+                           sum(len(rs) for rs in by_repo.values())),
+             *counts_section(rows), *one_entry_section(rows), *differ_section(rows)]
+    if by_repo:
+        lines += ["## Non-public repositories (counts only)", "",
+                  "Per-claim rows of non-public repositories are not in this file; they are in a local file that is never committed.", "",
+                  *md(["Repository", "Records", "Claims with a linked merged pull request", "Paths mapped", "Paths ignored", "Paths unmapped"],
+                      nonpublic_counts(by_repo)), ""]
+    no_pr = sum(1 for x in public if (x.get("subsystems") or {}).get("basis") == "no-linked-pr")
+    lines += ["## Per-claim table", "",
+              f"n {len(rows)} claims of public repositories with a linked merged pull request. {no_pr} further records have no "
+              "linked merged pull request and are not listed (they have no changed paths). `Words` says DIFFERS when the structural "
+              "word differs from the recorded word.", "", *claim_table(rows)]
+    return "\n".join(lines).rstrip("\n") + "\n"
+
+
+# ---- files ----
+
+def load_side(folder):
+    path = Path(folder) / "dataset.jsonl"
+    return table.load(path) if path.is_file() else []
+
+
+def generate(root, snapshot_id, skill_dir=SKILL_REFS):
+    """Write the committed file and the local file for a finished snapshot; return both paths."""
+    root = Path(root)
+    folder, local_folder = root / "dataset" / snapshot_id, root / "local" / snapshot_id
+    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
+    registry_hash = manifest.get("registry_sha256")
+    if not registry_hash or registry_hash != build_dataset.file_hash(root / "subsystems.json"):
+        raise PerClaimError("the snapshot was not built with the current subsystems.json")
+    public, nonpublic = load_side(folder), load_side(local_folder)
+    raw_snapshot = manifest.get("input_snapshot") or snapshot_id
+    public_repos = [r["repository"] for r in manifest["repositories"] if r["visibility"] == visibility.PUBLIC]
+    counts, total = label_counts([root / "dataset" / raw_snapshot / "raw" / repo.replace("/", "__") for repo in public_repos])
+    quoted = quotes(skill_dir)
+    committed = root / "evidence" / "registry-per-claim.md"
+    local = root / "local" / "evidence" / "registry-per-claim-local.md"
+    committed.parent.mkdir(parents=True, exist_ok=True)
+    committed.write_text(render(public, nonpublic, manifest, registry_hash, counts, total, quoted, skill_dir), encoding="utf-8")
+    visibility.write_record(visibility.NON_PUBLIC, local, render(
+        public, nonpublic, manifest, registry_hash, counts, total, quoted, skill_dir, local=True), root)
+    return committed, local
+
+
+if __name__ == "__main__":
+    if len(sys.argv) != 2:
+        sys.exit("usage: per_claim.py <snapshot id>")
+    for out in generate(visibility.ROOT, sys.argv[1]):
+        print(f"wrote {out}")
diff --git a/.dev/estimation/tools/test_classify_paths.py b/.dev/estimation/tools/test_classify_paths.py
new file mode 100644
index 000000000..331c0abd2
--- /dev/null
+++ b/.dev/estimation/tools/test_classify_paths.py
@@ -0,0 +1,469 @@
+import copy
+import json
+import re
+import shutil
+import subprocess
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+
+from tools import build_dataset as bd
+from tools import classify_paths as cp
+from tools import per_claim, rebuild, records, visibility
+from tools import table as tb
+from tools.test_records import claim, issue, make_raw, pr
+
+ESTIMATION = Path(__file__).resolve().parents[1]
+REGISTRY_FILE = ESTIMATION / "subsystems.json"
+POLICY_SRC = ESTIMATION / "policy.json"
+PLAIN = {"id": 12, "created_at": "2026-01-01T01:00:00Z", "updated_at": "2026-01-01T01:00:00Z", "body": "hello",
+         "user": {"type": "User"}}
+
+SAMPLE = {
+    "draft_notice": "DRAFT proposal for Clay to review; the granularity of the registry decides routes.",
+    "repository": "IronbellyOrg/IronClaude",
+    "ignore": [".dev/", ".claude/"],
+    "entries": [
+        {"name": "skills", "capability": "skill packages", "boundary": "one SKILL.md each",
+         "prefixes": ["src/superclaude/skills/", "plugins/superclaude/skills/", "tests/skills/"]},
+        {"name": "issue", "capability": "issue claims", "boundary": "the claim marker",
+         "prefixes": ["src/superclaude/cli/issue_pipeline/"]},
+        {"name": "cli", "capability": "the command line", "boundary": "the cli groups", "prefixes": ["src/superclaude/cli/"]},
+        {"name": "docs", "capability": "documents", "boundary": "prose under docs/", "prefixes": ["docs/"]},
+    ],
+    "restates": [{"prefix": "docs/user-guide/commands.md", "sources": ["src/superclaude/skills/"], "entry": "docs"}],
+}
+
+
+def registry(**over):
+    data = copy.deepcopy(SAMPLE)
+    data.update(over)
+    return cp.Registry(data)
+
+
+REG = registry()
+
+
+# ---- the classifier rules ----
+
+def test_one_folder_under_one_entry_counts_one():
+    out = cp.classify(["src/superclaude/cli/a.py", "src/superclaude/cli/deep/b.py", "src/superclaude/cli/a.py"], REG)
+    assert out["entries"] == ["cli"] and out["entry_count"] == 1
+
+
+def test_a_source_its_test_its_sync_copy_and_its_plugin_mirror_count_one():
+    paths = ["src/superclaude/skills/x/SKILL.md", "tests/skills/test_x.py", ".claude/skills/x/SKILL.md",
+             "plugins/superclaude/skills/x/SKILL.md"]
+    out = cp.classify(paths, REG)
+    assert out["entries"] == ["skills"] and out["entry_count"] == 1
+    assert out["ignored"] == [".claude/skills/x/SKILL.md"] and len(out["mapped"]) == 3
+
+
+def test_two_entries_in_one_folder_count_two_and_the_longest_prefix_wins():
+    out = cp.classify(["src/superclaude/cli/issue_pipeline/a.py", "src/superclaude/cli/doctor.py"], REG)
+    assert out["entries"] == ["cli", "issue"] and out["entry_count"] == 2
+    assert REG.bucket("src/superclaude/cli/issue_pipeline/a.py")[1] == "issue"
+    assert REG.bucket("src/superclaude/cli/issue_watch/a.py")[1] == "cli"
+
+
+def test_an_unmatched_path_is_listed_as_unmapped_with_its_top_folder():
+    out = cp.classify(["scripts/x.py", "scripts/deep/y.py", "repro/z.py", "setup.cfg"], REG)
+    assert out["unmapped"] == ["scripts/x.py", "scripts/deep/y.py", "repro/z.py", "setup.cfg"]
+    assert out["unmapped_labels"] == ["unmapped:.", "unmapped:repro", "unmapped:scripts"]
+    assert out["entry_count"] == 0
+
+
+def test_the_ignore_list_is_applied_first():
+    assert REG.bucket(".dev/tasks/to-do/x.md")[0] == cp.IGNORED and REG.bucket(".claude/skills/a")[0] == cp.IGNORED
+    assert cp.classify([".dev/a", ".claude/b"], REG)["entry_count"] == 0
+    with pytest.raises(cp.RegistryError, match="ignored folder"):  # a prefix under an ignored folder could never match
+        registry(entries=[{**SAMPLE["entries"][0], "prefixes": [".dev/estimation/"]}])
+
+
+def test_a_restates_path_counts_zero_with_a_listed_source_and_one_without():
+    doc, source = "docs/user-guide/commands.md", "src/superclaude/skills/a/SKILL.md"
+    with_source = cp.classify([doc, source], REG)
+    assert with_source["entries"] == ["skills"] and with_source["restates"] == [{"path": doc, "entry": "docs", "counts": 0}]
+    alone = cp.classify([doc], REG)
+    assert alone["entries"] == ["docs"] and alone["restates"][0]["counts"] == 1
+    other = cp.classify([doc, "src/superclaude/cli/a.py"], REG)  # a source that is not listed does not count
+    assert other["entries"] == ["cli", "docs"]
+    assert cp.classify(["docs/other.md"], REG)["entries"] == ["docs"]  # a plain path of the same entry is not restates
+
+
+def test_the_restates_source_is_looked_up_in_the_whole_change_not_one_pull_request():
+    prs = [{"number": 1, "paths": ["docs/user-guide/commands.md"]}, {"number": 2, "paths": ["src/superclaude/skills/a.md"]}]
+    out = cp.classify_change(prs, REG)
+    assert out["entries"] == ["skills"]
+    assert out["prs"][0]["mapped"] == 1  # the restating path is still mapped in its own pull request
+
+
+@pytest.mark.parametrize("field", ["name", "capability", "boundary", "prefixes"])
+@pytest.mark.parametrize("empty", ["", "  ", None, []])
+def test_an_entry_with_an_empty_name_capability_boundary_or_prefix_list_fails_validation(field, empty):
+    data = copy.deepcopy(SAMPLE)
+    data["entries"][1][field] = empty
+    with pytest.raises(cp.RegistryError, match=field if field != "prefixes" else "prefix list"):
+        cp.Registry(data)
+
+
+def test_other_registry_defects_fail_validation():
+    for change, message in (
+        ({"draft_notice": ""}, "draft_notice"),
+        ({"ignore": [".dev/"]}, "ignore"),
+        ({"entries": []}, "no entries"),
+        ({"restates": [{"prefix": "docs/a.md", "sources": ["src/"], "entry": "nope"}]}, "unknown entry"),
+        ({"restates": [{"prefix": "docs/a.md", "sources": [], "entry": "docs"}]}, "sources"),
+        ({"restates": [{"prefix": "docs/", "sources": ["src/"], "entry": "docs"}]}, "held by both"),
+    ):
+        with pytest.raises(cp.RegistryError, match=message):
+            registry(**change)
+    twin = copy.deepcopy(SAMPLE["entries"][0])
+    with pytest.raises(cp.RegistryError, match="held by both"):
+        registry(entries=[*SAMPLE["entries"], {**twin, "name": "twin"}])
+    with pytest.raises(cp.RegistryError, match="not unique"):
+        registry(entries=[*SAMPLE["entries"], {**twin, "prefixes": ["other/"]}])
+
+
+def test_a_record_with_the_label_security_is_complex_with_one_entry():
+    prs = [{"number": 1, "paths": ["src/superclaude/cli/a.py"], "files_truncated": False}]
+    plain = cp.classify_change(prs, REG, ["enhancement"])
+    assert plain["entry_count"] == 1 and plain["structural"] == "not-complex" and plain["flag_labels"] == []
+    flagged = cp.classify_change(prs, REG, ["Security"])  # case does not matter
+    assert flagged["entry_count"] == 1 and flagged["structural"] == "complex" and flagged["flag_labels"] == ["security"]
+    assert cp.classify_change(prs, REG, ["data-migration"])["structural"] == "complex"
+    assert cp.classify_change(prs, REG, [])["structural"] == "not-complex"  # neither label: not flagged
+
+
+def test_the_structural_word_is_complex_from_two_entries():
+    one = [{"number": 1, "paths": ["src/superclaude/cli/a.py"]}]
+    two = [{"number": 1, "paths": ["src/superclaude/cli/a.py", "docs/a.md"]}]
+    assert [cp.classify_change(p, REG)["structural"] for p in (one, two)] == ["not-complex", "complex"]
+    assert cp.structural_word(2, False) == "complex" and cp.structural_word(0, False) == "not-complex"
+    assert cp.structural_word(0, True) == "complex"
+
+
+def test_a_claim_without_a_pull_request_has_no_structural_word_unless_flagged():
+    none = cp.classify_change([], REG)
+    assert none["basis"] == "no-linked-pr" and none["structural"] is None and none["entry_count"] == 0
+    assert cp.classify_change([], REG, ["security"])["structural"] == "complex"
+    assert cp.structural_of(none) is None and cp.structural_of(cp.classify_change([], REG, ["security"])) == "complex"
+
+
+# ---- accounting ----
+
+def test_three_accounting_outputs_total_the_acquired_paths():
+    paths = ["src/superclaude/cli/a.py", ".dev/x.md", "scripts/y.py", "docs/z.md"]
+    out = cp.classify(paths, REG)
+    acc = cp.accounting(out, paths)
+    assert (acc["acquired"], acc["mapped"], acc["ignored"], acc["unmapped"], acc["ok"]) == (4, 2, 1, 1, True)
+    assert cp.check_accounting(out, paths)["ok"]
+
+
+def test_removing_one_path_from_the_three_outputs_after_classification_fails_the_check():
+    paths = ["src/superclaude/cli/a.py", ".dev/x.md", "scripts/y.py"]
+    for bucket in ("mapped", "ignored", "unmapped"):
+        out = cp.classify(paths, REG)
+        out[bucket] = out[bucket][1:]  # the path is now in no output
+        assert not cp.accounting(out, paths)["ok"]
+        with pytest.raises(cp.AccountingError, match="differ"):
+            cp.check_accounting(out, paths)
+    swapped = cp.classify(paths, REG)  # the same count with a different path is also a failure
+    swapped["ignored"] = [".dev/other.md"]
+    assert not cp.accounting(swapped, paths)["ok"]
+
+
+def test_a_truncated_pull_request_is_counted_separately_and_never_passes():
+    prs = [{"number": 1, "paths": ["a.py", "b.py"], "files_truncated": True},
+           {"number": 2, "paths": ["src/superclaude/cli/a.py"], "files_truncated": False}]
+    out = cp.classify_change(prs, REG)
+    assert [p["check"] for p in out["prs"]] == [cp.TRUNCATED, cp.PASS]
+    assert out["basis"] == "files-truncated" and out["prs"][0]["files_truncated"] is True
+    assert out["prs"][0]["mapped"] + out["prs"][0]["ignored"] + out["prs"][0]["unmapped"] == out["prs"][0]["acquired"]
+    assert cp.PASS not in [p["check"] for p in out["prs"] if p["files_truncated"]]
+
+
+def test_per_pull_request_counts_add_up_in_a_change_with_two_pull_requests():
+    prs = [{"number": 1, "paths": ["src/superclaude/cli/a.py", ".dev/x"]}, {"number": 2, "paths": ["docs/a.md", "zz/y"]}]
+    out = cp.classify_change(prs, REG)
+    assert out["paths"] == {"acquired": 4, "mapped": 2, "ignored": 1, "unmapped": 1}
+    assert [(p["acquired"], p["mapped"], p["ignored"], p["unmapped"], p["check"]) for p in out["prs"]] == [
+        (2, 1, 1, 0, "pass"), (2, 1, 0, 1, "pass")]
+    assert out["unmapped_labels"] == ["unmapped:zz"]
+
+
+# ---- the draft registry file ----
+
+def test_the_draft_registry_validates_and_carries_the_proposal_header():
+    reg = cp.load_registry(REGISTRY_FILE)
+    notice = reg.data["draft_notice"]
+    assert "proposal" in notice.lower() and "Clay reviews" in notice and "granularity of the registry decides routes" in notice
+    assert reg.data["repository"] == "IronbellyOrg/IronClaude" and reg.data["ignore"] == [".dev/", ".claude/"]
+    assert len(reg.names) == len(set(reg.names)) >= 10
+    for entry in reg.data["entries"]:
+        assert all(entry[f].strip() for f in cp.ENTRY_FIELDS) and entry["prefixes"]
+    assert all(link["sources"] and link["entry"] in reg.names for link in reg.data["restates"])
+
+
+def test_the_draft_registry_chooses_no_complexity_cutoff_band_or_floor():
+    def keys(node):
+        if isinstance(node, dict):
+            for k, v in node.items():
+                yield k
+                yield from keys(v)
+        elif isinstance(node, list):
+            for v in node:
+                yield from keys(v)
+
+    banned = re.compile(r"cutoff|band|floor|threshold|hours|limit", re.I)
+    assert not [k for k in keys(json.loads(REGISTRY_FILE.read_text())) if banned.search(k)]
+    text = REGISTRY_FILE.read_text()
+    assert text.endswith("}\n") and not text.endswith("\n\n") and not any(ln != ln.rstrip() for ln in text.splitlines())
+
+
+def test_the_draft_registry_maps_the_layout_it_describes():
+    reg = cp.load_registry(REGISTRY_FILE)
+    got = {p: reg.bucket(p) for p in (
+        "src/superclaude/skills/sc-issue-protocol/SKILL.md", "tests/skills/test_issue_protocol.py",
+        "plugins/superclaude/skills/sc-workflow-protocol/SKILL.md", ".claude/skills/sc-issue-protocol/SKILL.md",
+        ".dev/tasks/to-do/x.md", "src/superclaude/cli/issue_watch/a.py", "docs/user-guide/commands.md", "CHANGELOG.md")}
+    assert got["src/superclaude/skills/sc-issue-protocol/SKILL.md"][1] == got["tests/skills/test_issue_protocol.py"][1] == "issue-claims"
+    assert got["plugins/superclaude/skills/sc-workflow-protocol/SKILL.md"][1] == "workflow-and-implementation"
+    assert got[".claude/skills/sc-issue-protocol/SKILL.md"][0] == cp.IGNORED and got[".dev/tasks/to-do/x.md"][0] == cp.IGNORED
+    assert got["src/superclaude/cli/issue_watch/a.py"][1] == "issue-watcher"
+    assert got["docs/user-guide/commands.md"][2] is not None and got["CHANGELOG.md"][2] is not None  # restates links
+    everything = cp.classify(["src/superclaude/skills/sc-issue-protocol/SKILL.md", "tests/skills/test_issue_protocol.py",
+                              ".claude/skills/sc-issue-protocol/SKILL.md"], reg)
+    assert everything["entries"] == ["issue-claims"]  # a source, its test and its sync copy count one
+
+
+# ---- dataset-wide accounting ----
+
+def dataset_problems(records, reg):
+    """Every way a record's pull requests break the accounting; also the pass, fail and truncated counts."""
+    problems, tally = [], {cp.PASS: 0, cp.FAIL: 0, cp.TRUNCATED: 0}
+    for rec in records:
+        every = [p for pr_ in rec["merged_prs"] for p in pr_["changed_paths"]]
+        stored = {p["number"]: p for p in rec["subsystems"]["prs"]}
+        for pr_ in rec["merged_prs"]:
+            paths = pr_["changed_paths"]
+            out = cp.classify(paths, reg, every)
+            held = out["mapped"] + out["ignored"] + out["unmapped"]
+            for path in set(paths) - set(held):
+                problems.append(f"{rec['record_key']}: {path} is neither mapped, ignored nor unmapped")
+            acc = cp.accounting(out, paths)
+            truncated = stored[pr_["number"]]["files_truncated"]
+            status = cp.TRUNCATED if truncated else cp.PASS if acc["ok"] else cp.FAIL
+            tally[status] += 1
+            if not acc["ok"]:
+                problems.append(f"{rec['record_key']}#{pr_['number']}: {acc}")
+            if stored[pr_["number"]]["check"] != status:
+                problems.append(f"{rec['record_key']}#{pr_['number']}: stored check {stored[pr_['number']]['check']} != {status}")
+    return problems, tally
+
+
+def synthetic_records():
+    def rec(key, prs, truncated=()):
+        classified = cp.classify_change([{"number": n, "paths": p, "files_truncated": n in truncated} for n, p in prs], REG)
+        return {"record_key": key, "merged_prs": [{"number": n, "changed_paths": p} for n, p in prs], "subsystems": classified}
+
+    return [rec("a#1", [(1, ["src/superclaude/cli/a.py", ".dev/x", "zz/y"]), (2, ["docs/a.md"])]),
+            rec("a#2", [(3, ["src/superclaude/skills/a", "docs/user-guide/commands.md"])], truncated=(3,))]
+
+
+def test_the_dataset_wide_check_passes_on_a_consistent_dataset_and_counts_truncated_apart():
+    problems, tally = dataset_problems(synthetic_records(), REG)
+    assert problems == [] and tally == {cp.PASS: 2, cp.FAIL: 0, cp.TRUNCATED: 1}
+
+
+def test_the_dataset_wide_check_fails_when_a_path_is_in_no_accounting_output(monkeypatch):
+    recs = synthetic_records()
+    assert dataset_problems(recs, REG)[0] == []
+    original = cp.classify
+
+    def drop_one(paths, reg, change_paths=None):
+        out = original(paths, reg, change_paths)
+        for bucket in ("mapped", "ignored", "unmapped"):
+            if out[bucket]:
+                out[bucket] = out[bucket][1:]  # one path removed from the three outputs after classification
+                break
+        return out
+
+    monkeypatch.setattr(cp, "classify", drop_one)
+    problems, tally = dataset_problems(recs, REG)
+    assert problems and tally[cp.FAIL] >= 1
+    assert any("neither mapped, ignored nor unmapped" in p for p in problems)
+    monkeypatch.undo()
+    assert dataset_problems(recs, REG)[0] == []  # the check passes again once the removal is gone
+
+
+def live_snapshot():
+    """The newest committed snapshot built with the current subsystems.json, or None."""
+    if not REGISTRY_FILE.is_file():
+        return None
+    digest = bd.file_hash(REGISTRY_FILE)
+    for manifest in sorted((ESTIMATION / "dataset").glob("*/manifest.json")):
+        data = json.loads(manifest.read_text())
+        if data.get("registry_sha256") == digest and (manifest.parent / "dataset.jsonl").is_file():
+            return manifest.parent, data
+    return None
+
+
+def test_live_dataset_every_path_is_mapped_ignored_or_unmapped_and_the_outputs_add_up():
+    found = live_snapshot()
+    if found is None:
+        pytest.skip("no snapshot built with the current subsystems.json is committed")
+    folder, manifest = found
+    reg = cp.load_registry(REGISTRY_FILE)
+    recs = tb.load(folder / "dataset.jsonl")
+    assert recs and all(r["subsystems"] for r in recs)
+    problems, tally = dataset_problems(recs, reg)
+    assert problems == []
+    assert tally[cp.FAIL] == 0 and tally[cp.PASS] + tally[cp.TRUNCATED] == sum(len(r["merged_prs"]) for r in recs)
+    for r in recs:  # the stored value is what the classifier gives today
+        prs = [{"number": p["number"], "paths": p["changed_paths"],
+                "files_truncated": next(s for s in r["subsystems"]["prs"] if s["number"] == p["number"])["files_truncated"]}
+               for p in r["merged_prs"]]
+        assert r["subsystems"] == cp.classify_change(prs, reg, r["subsystems"]["flag_labels"]), r["record_key"]
+    # the removal check on the real data: dropping one path from one pull request's outputs makes the check fail
+    victim = next(p for r in recs for p in r["merged_prs"] if p["changed_paths"])
+    out = cp.classify(victim["changed_paths"], reg)
+    for bucket in ("mapped", "ignored", "unmapped"):
+        if out[bucket]:
+            out[bucket] = out[bucket][:-1]
+            break
+    assert not cp.accounting(out, victim["changed_paths"])["ok"]
+
+
+# ---- helpers that build a small snapshot with the registry ----
+
+def first_snapshot(tmp_path, files=("src/superclaude/skills/a.md", "docs/a.md", "a.py"), labels=(), listed=(1,)):
+    issues = [issue(1), issue(2)]
+    issues[0]["labels"] = [{"name": n} for n in labels]
+    make_raw(tmp_path, issues, comments={1: [claim(11)], 2: [PLAIN]}, pulls=[pr(10, ref="issue-1")], files={10: list(files)})
+    root = tmp_path / "estimation"
+    shutil.copy(POLICY_SRC, root / "policy.json")
+    (root / "policy-hash.txt").write_text(f"{bd.sha256_bytes((root / 'policy.json').read_bytes())} initial freeze\n")
+    survey = {"in_scope": ["IronbellyOrg/IronClaude"], "read_time": "2026-11-30T12:00:00Z", "repositories": [
+        {"repository": "IronbellyOrg/IronClaude", "visibility": "public", "claim_issue_numbers": list(listed)}]}
+    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
+    (root / "subsystems.json").write_text(json.dumps(SAMPLE, indent=2) + "\n")
+    bd.run(root, summary_dir=None)
+    return root, bd.finalize(root)
+
+
+def skill_dir(tmp_path):
+    folder = tmp_path / "refs"
+    folder.mkdir(exist_ok=True)
+    (folder / "claim.md").write_text("| complex | over 16 hours, or more than one subsystem, or a security or data-migration change |\n"
+                                     "3. Resolve the level `<L>`. Feature complex gives worktree.\n")
+    (folder / "chains.md").write_text("| Feature, simple | `/model claude-gw-tier2` | 1. a |\n| Bug, medium | `/model claude-gw-tier1b` | 1. b |\n")
+    return folder
+
+
+# ---- the per-claim table ----
+
+def test_launch_level_and_chain_row_follow_the_skill_rules():
+    level = per_claim.launch_level
+    assert level("Bug", "complex", Decimal(40)) == ("full", "bug")
+    assert level("Feature", "simple", Decimal(4)) == ("full", "simple or medium feature of 16 hours or less")
+    assert level("Feature", "medium", Decimal(16)) == ("full", "simple or medium feature of 16 hours or less")
+    assert level("Feature", "medium", Decimal("16.5")) == ("worktree", "feature over 16 hours")
+    assert level("Feature", "complex", Decimal(2)) == ("worktree", "complex feature")
+    assert level("Feature", "not-complex", Decimal(2))[0] == "full"
+    for unreadable in (("Task", "simple", Decimal(1)), (None, "simple", Decimal(1)), ("Feature", None, Decimal(1)),
+                       ("Feature", "huge", Decimal(1)), ("Bug", "simple", None)):
+        assert level(*unreadable) == ("worktree", "could not read type, complexity or hours")
+    assert per_claim.chain_row("Feature", "medium") == "Feature, medium" and per_claim.chain_row("Bug", "complex") == "Bug, complex"
+    assert per_claim.chain_row("Feature", "not-complex").startswith("Feature, simple or medium")
+    assert per_claim.chain_row("Task", "simple").startswith("no row")
+
+
+def test_a_difference_is_complex_against_complex_and_simple_or_medium_against_not_complex():
+    assert not per_claim.differs("complex", "complex") and not per_claim.differs("simple", "not-complex")
+    assert not per_claim.differs("medium", "not-complex")
+    assert per_claim.differs("medium", "complex") and per_claim.differs("complex", "not-complex")
+
+
+def test_the_rebuild_gives_every_record_subsystems_and_the_per_claim_file_flags_a_difference(tmp_path):
+    root, first = first_snapshot(tmp_path)
+    sid = rebuild.rebuild(first, root, summary_dir=None)
+    rows = tb.load(root / "dataset" / sid / "dataset.jsonl")
+    assert [r["subsystems"]["entries"] for r in rows] == [["docs", "skills"]]  # the record is medium: its two entries differ
+    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
+    text = committed.read_text()
+    assert "DIFFERS" in text and "ironbellyorg/ironclaude#1" in text
+    assert "| ironbellyorg/ironclaude#1 | Feature | 2 | medium | complex | DIFFERS |" in text
+    assert "UNVERIFIED" in text and "security, data-migration" in text
+    assert text.endswith("\n") and not text.endswith("\n\n") and not any(ln != ln.rstrip() for ln in text.splitlines())
+
+
+def test_the_committed_file_holds_no_per_claim_row_of_a_non_public_repository_and_the_local_file_does(tmp_path):
+    root, first = first_snapshot(tmp_path)
+    sid = rebuild.rebuild(first, root, summary_dir=None)
+    public = tb.load(root / "dataset" / sid / "dataset.jsonl")[0]
+    secret = {**public, "record_key": "ironbellyorg/secretrepo#77", "repo": "IronbellyOrg/SecretRepo", "issue_number": 77,
+              "issue_url": "https://github.com/IronbellyOrg/SecretRepo/issues/77"}
+    (root / "local" / sid).mkdir(parents=True, exist_ok=True)
+    (root / "local" / sid / "dataset.jsonl").write_text(bd.jsonl([secret], records.FIELDS))
+    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
+    text, local_text = committed.read_text(), local.read_text()
+    assert "secretrepo#77" not in text and "issues/77" not in text and "ironbellyorg/secretrepo" not in text
+    assert "| IronbellyOrg/SecretRepo | 1 | 1 | 2 | 0 | 1 |" in text  # counts only: records, claims, mapped, ignored, unmapped
+    assert "| ironbellyorg/secretrepo#77 |" in local_text and "ironbellyorg/ironclaude#1 |" not in local_text
+    assert committed == root / "evidence" / "registry-per-claim.md"
+    assert local == root / "local" / "evidence" / "registry-per-claim-local.md"
+    with pytest.raises(visibility.RouteError):  # the router refuses a per-record file of a non-public repository outside local/
+        visibility.write_record(visibility.NON_PUBLIC, root / "evidence" / "x.md", "x", root)
+
+
+def test_the_local_per_claim_file_is_ignored_by_git():
+    probe = ESTIMATION / "local" / "evidence" / "registry-per-claim-local.md"
+    try:
+        done = subprocess.run(["git", "check-ignore", "-q", str(probe)], capture_output=True, cwd=ESTIMATION)
+    except OSError:
+        pytest.skip("git is not available")
+    assert done.returncode == 0
+
+
+def test_the_live_committed_per_claim_file_names_no_non_public_claim():
+    committed = ESTIMATION / "evidence" / "registry-per-claim.md"
+    found = live_snapshot()
+    if not committed.is_file() or found is None:
+        pytest.skip("no committed per-claim file for a snapshot built with the current registry")
+    manifest = found[1]
+    text = committed.read_text()
+    assert f"snapshot {manifest['snapshot_id']}" in text
+    for repo in (r["repository"] for r in manifest["repositories"] if r["visibility"] != "public"):
+        assert f"{repo.lower()}#" not in text.lower(), repo  # no claim key of a non-public repository
+        assert f"github.com/{repo}/issues" not in text
+    assert text.endswith("\n") and not text.endswith("\n\n") and not any(ln != ln.rstrip() for ln in text.splitlines())
+    assert "DIFFERS" in text or "n 0 of" in text  # a difference is flagged, never hidden
+    assert len(text.encode()) < 1000 * 1024
+
+
+def test_the_per_claim_writer_refuses_a_snapshot_built_with_another_registry(tmp_path):
+    root, first = first_snapshot(tmp_path)
+    sid = rebuild.rebuild(first, root, summary_dir=None)
+    (root / "subsystems.json").write_text(json.dumps({**SAMPLE, "repository": "x/y"}, indent=2) + "\n")
+    with pytest.raises(per_claim.PerClaimError):
+        per_claim.generate(root, sid, skill_dir(tmp_path))
+    with pytest.raises(tb.TableError, match="subsystems.json"):
+        tb.run(root / "dataset" / sid)
+
+
+def test_per_claim_reports_the_skill_as_unreadable_when_its_files_are_missing(tmp_path):
+    root, first = first_snapshot(tmp_path)
+    sid = rebuild.rebuild(first, root, summary_dir=None)
+    committed, _ = per_claim.generate(root, sid, tmp_path / "nowhere")
+    assert "UNVERIFIED: the installed skill files" in committed.read_text()
+
+
+def test_the_flag_labels_of_the_issue_reach_the_record_and_the_per_claim_file(tmp_path):
+    root, first = first_snapshot(tmp_path, files=("src/superclaude/cli/a.py",), labels=("security", "bug"))
+    sid = rebuild.rebuild(first, root, summary_dir=None)
+    row = tb.load(root / "dataset" / sid / "dataset.jsonl")[0]["subsystems"]
+    assert row["entry_count"] == 1 and row["flag_labels"] == ["security"] and row["structural"] == "complex"
+    text = per_claim.generate(root, sid, skill_dir(tmp_path))[0].read_text()
+    assert "claims in this table whose flag is set: 1" in text and "| security | 1 |" in text
diff --git a/.dev/estimation/tools/table.py b/.dev/estimation/tools/table.py
new file mode 100644
index 000000000..2ad87535f
--- /dev/null
+++ b/.dev/estimation/tools/table.py
@@ -0,0 +1,395 @@
+"""Write ``table.json`` and ``table-report.md`` into a snapshot folder from its ``dataset.jsonl``.
+
+Run from the repository root: ``uv run python -I .dev/estimation/tools/table.py .dev/estimation/dataset/<id>``.
+
+The tables hold public records only (the folder under ``dataset/``): a quantile of a class that holds one
+non-public record would expose that record, so non-public figures are never built into a committed file.
+Per class (a class key is a pair, issue type plus a complexity word) it holds n, p25, p50, p75, minimum and maximum
+(nearest rank: element ``floor((n-1)p)`` of the sorted list) of:
+
+- elapsed hours at the merge end (start to the merge of the last linked pull request) and at the close end (start
+  to the close of the issue);
+- per idle threshold T, for records with ``active_coverage`` ``complete`` only: active hours (the union of
+  sessions), each overhead component (human wait, interruption, downtime), the overhead (their sum) and the shares
+  of each of them in active hours (hours divided by active hours, computed in whole seconds).
+
+``FAMILIES`` lists the class-key families: ``evidence_only`` (issue type plus the recorded complexity word) and
+``draft_registry`` (issue type plus the structural word ``complex`` or ``not-complex`` that ``classify_paths.py`` wrote
+into each record's ``subsystems``; a claim with no linked merged pull request and no flag label is class ``no-paths``).
+A family with an ``applies`` test is skipped for a snapshot whose records lack ``subsystems``. Every table and report
+section loops over the families.
+
+The output holds no issue number, no record key and no run timestamp, and is byte-stable: rows and keys are in a
+fixed order and Decimals print as plain numbers (``build_dataset.dumps``).
+"""
+from __future__ import annotations
+
+import json
+import sys
+from decimal import ROUND_HALF_UP, Decimal
+from pathlib import Path
+
+try:
+    from tools import active_time, build_dataset, classify_paths, records
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import active_time, build_dataset, classify_paths, records
+
+Q = Decimal("0.000001")
+SHOW = Decimal("0.001")  # the report rounds to three decimals; table.json holds six
+QUANTILES = (("p25", 25), ("p50", 50), ("p75", 75))
+N_ONLY = 2  # a class with n of 2 or less is named "n only" and gets no quantiles in the report
+MIN_ILLUSTRATION = 5  # policy.json standard_allowance.illustration_rule: no illustration when fewer than 5 records qualify
+NO_ILLUSTRATION = "no illustration: fewer than 5 records"
+COMPONENTS = ("human_wait", "interruption", "downtime")
+OVERHEAD_FIGURES = ("human_wait_hours", "interruption_hours", "downtime_hours", "overhead_hours", "overhead_share")
+FIGURES = ("active_hours", *OVERHEAD_FIGURES, "human_wait_share", "interruption_share", "downtime_share")
+LABELS = {
+    "elapsed_merge_hours": "elapsed hours at merge", "elapsed_close_hours": "elapsed hours at close",
+    "active_hours": "active hours", "human_wait_hours": "human wait hours", "interruption_hours": "interruption hours",
+    "downtime_hours": "downtime hours", "overhead_hours": "overhead hours",
+    "overhead_share": "overhead share (overhead / active hours)",
+}
+NO_PATHS = "no-paths"  # a claim with no linked merged pull request and no flag label has no structural word
+
+
+def structural_class(r):
+    """Issue type plus the structural word of the stored ``subsystems`` value, recomputed by classify_paths.
+
+    A mismatch with the stored word means the record was not written by the classifier and stops the table.
+    """
+    sub = r["subsystems"]
+    word = classify_paths.structural_of(sub)
+    if word != sub["structural"]:
+        raise TableError(f"{r['record_key']}: stored structural word {sub['structural']!r} differs from the rule ({word!r})")
+    return (r["issue_type"], word or NO_PATHS)
+
+
+FAMILIES = (
+    {"name": "evidence_only", "words": ("simple", "medium", "complex"),
+     "class_of": lambda r: (r["issue_type"], r["claim_complexity"])},
+    # Task 11: issue type plus complex or not complex; it applies only to a snapshot whose records all carry ``subsystems``.
+    {"name": "draft_registry", "words": (classify_paths.NOT_COMPLEX, classify_paths.COMPLEX), "class_of": structural_class,
+     "applies": lambda recs: bool(recs) and all(r.get("subsystems") for r in recs)},
+)
+
+
+class TableError(Exception):
+    """A snapshot the table tool refuses to summarise."""
+
+
+# ---- numbers ----
+
+def stats(values):
+    """n, minimum, maximum and the policy quantiles of a list of numbers (nearest rank: element floor((n-1)p))."""
+    v = sorted(values)
+    n = len(v)
+    out = {"n": n, "min": v[0] if n else None, "max": v[-1] if n else None}
+    for name, pct in QUANTILES:
+        out[name] = v[(n - 1) * pct // 100] if n else None
+    return out
+
+
+def share(part, active):
+    """Hours divided by active hours, computed in whole seconds; None when active time is zero."""
+    denominator = active_time.to_seconds(active)
+    return (Decimal(active_time.to_seconds(part)) / Decimal(denominator)).quantize(Q) if denominator else None
+
+
+def round_percent(fraction):
+    """A fraction as a whole percent rounded to the nearest 5 percentage points (halves go up)."""
+    return int((Decimal(fraction) * 100 / 5).quantize(Decimal(1), rounding=ROUND_HALF_UP)) * 5
+
+
+def entry(entries, idle):
+    return next(e for e in entries if e["idle_seconds"] == idle)
+
+
+def figures(rec, thresholds):
+    """The numbers one record contributes: two elapsed hours and, when coverage is complete, one dict per threshold."""
+    merge = (Decimal(rec["elapsed_hours"]).quantize(Q)
+             if rec["end_kind"] == "last-linked-pr-merge" and rec["elapsed_hours"] is not None else None)
+    close = records.hours_between(rec["start_at"], rec["closed_at"]) if rec["closed_at"] else None
+    by_threshold = {}
+    if rec["active_coverage"] == "complete":
+        for idle in thresholds:
+            active = entry(rec["active_hours_by_threshold"], idle)["union_hours"]
+            parts = {c: Decimal(entry(rec[f"{c}_hours_by_threshold"], idle)["hours"]) for c in COMPONENTS}
+            overhead = sum(parts.values(), Decimal(0))
+            cell = {"active_hours": Decimal(active), **{f"{c}_hours": h for c, h in parts.items()},
+                    "overhead_hours": overhead}
+            if active_time.to_seconds(active):
+                cell.update({f"{c}_share": share(h, active) for c, h in parts.items()})
+                cell["overhead_share"] = share(overhead, active)
+            by_threshold[idle] = cell
+    return {"merge": merge, "close": close, "by_threshold": by_threshold}
+
+
+# ---- the table ----
+
+def class_entry(issue_type, word, recs, thresholds):
+    fig = [figures(r, thresholds) for r in recs]
+    return {
+        "issue_type": issue_type, "complexity": word, "n_records": len(recs),
+        "elapsed_merge_hours": stats([f["merge"] for f in fig if f["merge"] is not None]),
+        "elapsed_close_hours": stats([f["close"] for f in fig if f["close"] is not None]),
+        "by_threshold": [{"idle_seconds": idle, **{
+            name: stats([f["by_threshold"][idle][name] for f in fig
+                         if name in f["by_threshold"].get(idle, {})]) for name in FIGURES}} for idle in thresholds],
+    }
+
+
+def figure_rows(c):
+    """(figure name, idle seconds or None, stats) of a class entry, in report order."""
+    return ([("elapsed_merge_hours", None, c["elapsed_merge_hours"]), ("elapsed_close_hours", None, c["elapsed_close_hours"])]
+            + [("active_hours", e["idle_seconds"], e["active_hours"]) for e in c["by_threshold"]])
+
+
+def ratios(classes, words):
+    """p50 of each class over the p50 of the next-lower complexity class of the same issue type, with both n."""
+    by_key = {(c["issue_type"], c["complexity"]): c for c in classes}
+    out = []
+    for c in classes:
+        if c["complexity"] not in words or words.index(c["complexity"]) == 0:
+            continue
+        lower = words[words.index(c["complexity"]) - 1]
+        low = by_key.get((c["issue_type"], lower))
+        if low is None:
+            continue
+        for (name, idle, a), (_, _, b) in zip(figure_rows(c), figure_rows(low)):
+            ok = a["p50"] is not None and b["p50"] is not None and b["p50"] != 0
+            out.append({"issue_type": c["issue_type"], "complexity": c["complexity"], "lower_complexity": lower,
+                        "figure": name, "idle_seconds": idle, "n": a["n"], "n_lower": b["n"],
+                        "ratio": (Decimal(a["p50"]) / Decimal(b["p50"])).quantize(Q) if ok else None})
+    return out
+
+
+def family_table(family, recs, thresholds):
+    groups = {}
+    for r in recs:
+        groups.setdefault(family["class_of"](r), []).append(r)
+    words = family["words"]
+
+    def order(key):
+        issue_type, word = key
+        return (issue_type is None, issue_type or "", words.index(word) if word in words else len(words), word or "")
+
+    classes = [class_entry(t, w, groups[(t, w)], thresholds) for t, w in sorted(groups, key=order)]
+    return classes, ratios(classes, words)
+
+
+def allowance(recs, thresholds, rule):
+    """The computed illustration of the standard allowance (A-5) by the rule stored in policy.json."""
+    idle = sorted(thresholds)[len(thresholds) // 2]
+    cells = [c for c in (figures(r, thresholds)["by_threshold"].get(idle) for r in recs) if c and "overhead_share" in c]
+    out = {"idle_seconds": idle, "n": len(cells), "rule": rule}
+    if len(cells) < MIN_ILLUSTRATION:
+        return {**out, "text": NO_ILLUSTRATION}
+    medians = {name: stats([c[f"{name}_share"] for c in cells])["p50"] for name in (*COMPONENTS, "overhead")}
+    return {**out, "median_share": medians, "percent": {k: round_percent(v) for k, v in medians.items()}}
+
+
+def build_table(recs, policy, manifest, families=FAMILIES):
+    if [q for q, _ in QUANTILES] != policy["range_quantiles"]["illustration"]:
+        raise TableError("policy.json range quantiles differ from the quantiles of this tool")
+    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
+    figs = [figures(r, thresholds) for r in recs]
+    complete = sum(r["active_coverage"] == "complete" for r in recs)
+    only = sum(r["active_coverage"] != "complete" and (f["merge"] is not None or f["close"] is not None)
+               for r, f in zip(recs, figs))
+    out_families = []
+    for family in families:
+        if "applies" in family and not family["applies"](recs):
+            continue
+        classes, ratio_rows = family_table(family, recs, thresholds)
+        out_families.append({"name": family["name"], "class_key": policy["class_keys"][family["name"]],
+                             "words": list(family["words"]), "classes": classes, "ratios": ratio_rows})
+    return {
+        "schema_version": "1", "snapshot_id": manifest["snapshot_id"], "population": "public repositories only",
+        "idle_thresholds_seconds": thresholds, "floors": list(policy["sample_floor"]["illustration"]),
+        "quantiles": [q for q, _ in QUANTILES],
+        "counts": {"records": len(recs), "active_authoritative": complete, "elapsed_only": only,
+                   "elapsed_merge": sum(f["merge"] is not None for f in figs),
+                   "elapsed_close": sum(f["close"] is not None for f in figs),
+                   "non_public_records_not_included": sum(
+                       r["included"] for r in manifest["repositories"] if r["visibility"] != "public")},
+        "allowance_illustration": allowance(recs, thresholds, policy["standard_allowance"]["illustration_rule"]),
+        "families": out_families,
+    }
+
+
+# ---- the report ----
+
+def fmt(value):
+    return "-" if value is None else format(Decimal(value).quantize(SHOW), "f")
+
+
+def cells(s):
+    """n only (or no data) for a small n; else p25, p50, p75, minimum, maximum."""
+    if s["n"] <= N_ONLY:
+        return ["n only", "-", "-", "-", "-"]
+    return [fmt(s["p25"]), fmt(s["p50"]), fmt(s["p75"]), fmt(s["min"]), fmt(s["max"])]
+
+
+def flag(n, floors):
+    if n <= N_ONLY:
+        return "n only"
+    below = [str(f) for f in floors if n < f]
+    return "thin at " + ", ".join(below) if below else "not thin"
+
+
+def label(c):
+    return f"{c['issue_type'] or 'no type'} / {c['complexity'] or 'none'}"
+
+
+def figure_label(name, idle):
+    return LABELS[name] + (f", idle {idle} s" if idle else "")
+
+
+def md(headers, rows):
+    return ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |",
+            *("| " + " | ".join(str(x) for x in row) + " |" for row in rows)]
+
+
+def family_label(f):
+    return " plus ".join(k.replace("_", " ") for k in f["class_key"])
+
+
+def sample_section(table, floors):
+    lines = ["## Sample sizes and thin classes", ""]
+    for f in table["families"]:
+        classes = f["classes"]
+        measures = (("active hours (complete coverage)", lambda c: c["by_threshold"][0]["active_hours"]["n"]),
+                    ("elapsed hours at merge", lambda c: c["elapsed_merge_hours"]["n"]),
+                    ("elapsed hours at close", lambda c: c["elapsed_close_hours"]["n"]))
+        lines += [f"### {family_label(f)}", "", *md(
+            ["Class", "Records", "n active hours", "n elapsed at merge", "n elapsed at close"],
+            [[label(c), c["n_records"], *(m(c) for _, m in measures)] for c in classes]), ""]
+        for floor in floors:
+            lines.append(f"- Thin at floor {floor} (illustration of owner value O-3; thin means n below the floor):")
+            lines += [f"  - by n of {name}: " + ("; ".join(label(c) for c in classes if m(c) < floor) or "none") for name, m in measures]
+        lines.append(f"- Classes named `n only` (n of {N_ONLY} or less; no quantiles are printed for them):")
+        lines += [f"  - by n of {name}: " + ("; ".join(f"{label(c)} (n {m(c)})" for c in classes if m(c) <= N_ONLY) or "none")
+                  for name, m in measures]
+        lines.append("")
+    return lines
+
+
+def figures_section(table):
+    lines = ["## Elapsed hours and active hours per class", ""]
+    for f in table["families"]:
+        rows = [[label(c), figure_label(n, idle), s["n"], *cells(s)] for c in f["classes"] for n, idle, s in figure_rows(c)]
+        lines += [f"### {family_label(f)}", "", *md(["Class", "Figure", "n", "p25", "p50", "p75", "min", "max"], rows), ""]
+    return lines
+
+
+def complexity_section(table):
+    floors = table["floors"]
+    lines = ["## How time varies with complexity", "",
+             "Each row gives the p50 and p75 of one figure of a complexity class beside n, and the ratio of its p50 to the p50 of "
+             "the next-lower complexity class of the same issue type, with both n. A row is thin at a floor when the smaller of "
+             "its two n is below it.", ""]
+    for f in table["families"]:
+        lines += [f"### {family_label(f)}", ""]
+        looked_up = {(r["issue_type"], r["complexity"], r["figure"], r["idle_seconds"]): r for r in f["ratios"]}
+        for issue_type in dict.fromkeys(c["issue_type"] for c in f["classes"]):
+            rows = []
+            for c in (c for c in f["classes"] if c["issue_type"] == issue_type):
+                for name, idle, s in figure_rows(c):
+                    r = looked_up.get((issue_type, c["complexity"], name, idle))
+                    small = s["n"] if r is None else min(r["n"], r["n_lower"])
+                    show = "n only" if s["n"] <= N_ONLY else fmt(s["p50"])
+                    ratio = "-" if r is None else "n only" if small <= N_ONLY else fmt(r["ratio"])
+                    rows.append([c["complexity"] or "none", figure_label(name, idle), s["n"], show,
+                                 "n only" if s["n"] <= N_ONLY else fmt(s["p75"]),
+                                 "-" if r is None else r["lower_complexity"], "-" if r is None else r["n_lower"], ratio,
+                                 flag(small, floors)])
+            lines += [f"#### {issue_type or 'no type'}", "", *md(
+                ["Complexity", "Figure", "n", "p50", "p75", "Lower class", "n of lower class", "Ratio p50 / lower p50", "Thin"],
+                rows), ""]
+    return lines
+
+
+def overhead_section(table):
+    a = table["allowance_illustration"]
+    lines = ["## Overhead on top of working time", "",
+             "Overhead is time outside active time: waiting for a human reply, interruptions and downtime between sessions. It is "
+             "measured only for records with complete coverage, never folded into active hours, and n is given beside each figure. "
+             "Other idle time is not overhead and is not in this table. UNVERIFIED: a long wait for a tool can be counted as a "
+             "human wait, because message content may not be read. A share is the overhead hours divided by the active hours "
+             "of the same record, so a record with zero active hours has no share (its n is lower).", ""]
+    for f in table["families"]:
+        lines += [f"### {family_label(f)}", ""]
+        rows, empty = [], []
+        for c in f["classes"]:
+            if c["by_threshold"][0]["active_hours"]["n"] == 0:
+                empty.append(label(c))
+                continue
+            for e in c["by_threshold"]:
+                rows += [[label(c), e["idle_seconds"], LABELS[name], e[name]["n"], *cells(e[name])] for name in OVERHEAD_FIGURES]
+        if rows:
+            lines += [*md(["Class", "Idle seconds", "Figure", "n", "p25", "p50", "p75", "min", "max"], rows), ""]
+        if empty:
+            lines += ["No record with complete coverage (n 0): " + "; ".join(empty), ""]
+    lines += ["### Illustration of the standard allowance (owner value A-5)", "",
+              f"Rule stored in policy.json: {a['rule']}.", ""]
+    if "text" in a:
+        lines.append(f"{a['text']} (n {a['n']} qualifying records at idle {a['idle_seconds']} s).")
+    else:
+        pct = a["percent"]
+        lines.append(
+            f"Computed, not chosen: at idle {a['idle_seconds']} s, over n {a['n']} records with complete coverage, the median share "
+            f"of active hours is, rounded to the nearest 5 percentage points: human wait {pct['human_wait']} percent, "
+            f"interruption {pct['interruption']} percent, downtime {pct['downtime']} percent, all overhead {pct['overhead']} "
+            "percent. Each is its own median, so the parts need not add up to the total.")
+    return [*lines, ""]
+
+
+def render(table):
+    n = k = table["counts"]
+    floors = table["floors"]
+    head = [
+        f"# Class table of snapshot {table['snapshot_id']}", "",
+        f"This table is built from the {n['records']} records of public repositories of the snapshot; {k['non_public_records_not_included']} "
+        "records of non-public repositories are not in it, because a quantile of a class with one non-public record would expose that "
+        f"record, and their figures stay in local files that are never committed. {n['active_authoritative']} records have "
+        f"authoritative active hours (transcript coverage complete) and {n['elapsed_only']} have elapsed time only. Elapsed hours are "
+        f"reported at both clock ends: at merge (start to the merge of the last linked pull request, n {n['elapsed_merge']}) and at "
+        f"close (start to the close of the issue, n {n['elapsed_close']}).", "",
+        "Every quantile is the nearest-rank element floor((n-1)p) of the sorted list, for p25, p50 and p75, beside the minimum and "
+        f"maximum. Idle thresholds ({', '.join(str(t) for t in table['idle_thresholds_seconds'])} s) are illustrations of owner value "
+        f"O-1, shown side by side and not chosen. The floors {', '.join(str(f) for f in floors)} are an illustration of owner value "
+        "O-3; no floor is applied. A class with n of 2 or less is printed as `n only`. Report figures are rounded to three decimals; "
+        "table.json holds six.", ""]
+    return "\n".join([*head, *sample_section(table, floors), *figures_section(table), *complexity_section(table),
+                      *overhead_section(table)]).rstrip("\n") + "\n"
+
+
+# ---- files ----
+
+def load(path):
+    return [json.loads(line, parse_float=Decimal) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
+
+
+def run(folder, families=FAMILIES):
+    """Build both files in a finalized snapshot folder (``<estimation root>/dataset/<id>``)."""
+    folder = Path(folder)
+    root = folder.resolve().parents[1]
+    policy, policy_sha, _ = build_dataset.check_policy(root)
+    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
+    if manifest["policy_sha256"] != policy_sha or manifest["snapshot_id"] != folder.name:
+        raise TableError(f"{folder}: the manifest does not match policy.json or the folder name")
+    if manifest.get("registry_sha256") and manifest["registry_sha256"] != build_dataset.file_hash(root / "subsystems.json"):
+        raise TableError(f"{folder}: subsystems.json differs from the registry the snapshot was built with")
+    table = build_table(load(folder / "dataset.jsonl"), policy, manifest, families)
+    (folder / "table.json").write_text(build_dataset.dumps(table) + "\n", encoding="utf-8")
+    (folder / "table-report.md").write_text(render(table), encoding="utf-8")
+    return table
+
+
+if __name__ == "__main__":
+    if len(sys.argv) != 2:
+        sys.exit("usage: table.py <snapshot folder>")
+    result = run(sys.argv[1])
+    print(f"table of snapshot {result['snapshot_id']}: {result['counts']['records']} records, "
+          f"{result['counts']['active_authoritative']} with authoritative active hours")
diff --git a/.dev/estimation/tools/build_dataset.py b/.dev/estimation/tools/build_dataset.py
new file mode 100644
index 000000000..c37125d4b
--- /dev/null
+++ b/.dev/estimation/tools/build_dataset.py
@@ -0,0 +1,217 @@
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
+        interval_path=None, registry_path=None, input_snapshot=None):
+    """Build the pending dataset. Returns the manifest dict (public part).
+
+    ``public_in`` / ``local_in`` are the folders holding ``survey.json`` + ``raw/`` and ``survey-local.json`` + ``raw/``
+    (default: the pending folders). ``interval_path`` is the transcript interval file (its hash is a snapshot source);
+    every record gets its start resolved and its active-time fields filled from it (``unavailable`` when it has no
+    intervals for the record). ``postprocess(record, repo, vis)`` may fill more fields (Task 11). A rebuild reads its
+    inputs from a finished snapshot and copies none of them; ``input_snapshot`` names that snapshot in the manifest,
+    so the raw hashes in ``source_hashes`` can be checked against the raw folder it holds.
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
+    if input_snapshot:
+        manifest["input_snapshot"] = input_snapshot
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
diff --git a/.dev/estimation/tools/test_table.py b/.dev/estimation/tools/test_table.py
new file mode 100644
index 000000000..eb05eed81
--- /dev/null
+++ b/.dev/estimation/tools/test_table.py
@@ -0,0 +1,440 @@
+import json
+import re
+import shutil
+from datetime import datetime, timedelta
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+
+from tools import build_dataset as bd
+from tools import table as tb
+
+ESTIMATION = Path(__file__).resolve().parents[1]
+POLICY = json.loads((ESTIMATION / "policy.json").read_text())
+THRESHOLDS = POLICY["idle_thresholds_seconds"]["illustration"]
+SID = "abc123def456"
+
+
+def dec(x):
+    return Decimal(x).quantize(tb.Q)
+
+
+def stamp(hours):
+    return (datetime(2026, 1, 1) + timedelta(hours=float(hours))).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def rec(n, itype="Feature", word="simple", merge=None, close=1, active=None, wait=0, intr=0, down=0):
+    """A record that starts at hour 0; ``merge`` None makes it a close-only record; ``active`` None is partial coverage."""
+    complete = active is not None
+
+    def per(field, value):
+        return [{"idle_seconds": T, field: dec(value) if complete else None} for T in THRESHOLDS]
+
+    return {
+        "record_key": f"ironbellyorg/ironclaude#{n}", "issue_url": f"https://github.com/IronbellyOrg/IronClaude/issues/{n}",
+        "issue_number": n, "issue_type": itype, "claim_complexity": word, "start_at": stamp(0), "closed_at": stamp(close),
+        "end_at": stamp(close if merge is None else merge), "end_kind": "close" if merge is None else "last-linked-pr-merge",
+        "elapsed_hours": dec(close if merge is None else merge), "active_coverage": "complete" if complete else "partial",
+        "active_hours_by_threshold": [{"idle_seconds": T, "union_hours": dec(active) if complete else None,
+                                       "summed_hours": dec(active) if complete else None} for T in THRESHOLDS],
+        "human_wait_hours_by_threshold": per("hours", wait), "interruption_hours_by_threshold": per("hours", intr),
+        "downtime_hours_by_threshold": per("hours", down),
+    }
+
+
+def population():
+    """Five simple and five medium Feature records with complete coverage (hand-computed below), three others."""
+    recs = []
+    for i in range(1, 6):  # simple: merge i, close i + 0.5, active i, wait 25 %, interruption 10 %, downtime 5 %
+        recs.append(rec(i, word="simple", merge=i, close=i + 0.5, active=i, wait=0.25 * i, intr=0.1 * i, down=0.05 * i))
+    for i in range(1, 6):  # medium: merge 2i, close 2i + 1, active 3i, wait 50 %, interruption 10 %, downtime 0
+        recs.append(rec(5 + i, word="medium", merge=2 * i, close=2 * i + 1, active=3 * i, wait=1.5 * i, intr=0.3 * i))
+    recs.append(rec(11, "Bug", "simple", merge=7, close=8))
+    recs.append(rec(12, None, "complex", merge=None, close=9))
+    recs.append(rec(13, "Feature", "complex", merge=3, close=4))
+    return recs
+
+
+def snapshot(tmp_path, recs, non_public=4):
+    root = tmp_path / "estimation"
+    folder = root / "dataset" / SID
+    folder.mkdir(parents=True)
+    shutil.copy(ESTIMATION / "policy.json", root / "policy.json")
+    digest = bd.sha256_bytes((root / "policy.json").read_bytes())
+    (root / "policy-hash.txt").write_text(f"{digest} initial freeze\n")
+    manifest = {"snapshot_id": SID, "policy_sha256": digest, "repositories": [
+        {"repository": "o/pub", "visibility": "public", "included": len(recs)},
+        {"repository": "o/priv", "visibility": "non_public", "included": non_public}]}
+    (folder / "manifest.json").write_text(json.dumps(manifest))
+    (folder / "dataset.jsonl").write_text(bd.jsonl(recs))
+    return folder
+
+
+def built(tmp_path, recs=None, **kw):
+    folder = snapshot(tmp_path, recs if recs is not None else population())
+    return folder, tb.run(folder, **kw)
+
+
+def classes(table, family=0):
+    return {(c["issue_type"], c["complexity"]): c for c in table["families"][family]["classes"]}
+
+
+def at_idle(c, idle):
+    return next(e for e in c["by_threshold"] if e["idle_seconds"] == idle)
+
+
+def section(text, heading):
+    body = text.split(f"\n{heading}\n", 1)[1]
+    return re.split(r"\n## ", body, 1)[0]
+
+
+def rows(text):
+    return [[c.strip() for c in ln.strip("|").split("|")] for ln in text.splitlines()
+            if ln.startswith("| ") and not ln.startswith("| ---") and not ln.startswith("| Class") and not ln.startswith("| Complexity")]
+
+
+# ---- quantiles ----
+
+def test_quantiles_are_the_nearest_rank_elements_of_a_fixed_list():
+    s = tb.stats([17, 3, 9, 1, 13, 5, 11, 7, 15])  # sorted 1, 3, ..., 17; indices floor(8 * 0.25), floor(8 * 0.5), floor(8 * 0.75)
+    assert s == {"n": 9, "min": 1, "p25": 5, "p50": 9, "p75": 13, "max": 17}
+    s = tb.stats([60, 10, 50, 20, 40, 30])  # n 6: indices floor(5 * 0.25) = 1, floor(2.5) = 2, floor(3.75) = 3
+    assert (s["p25"], s["p50"], s["p75"]) == (20, 30, 40)
+
+
+def test_n_of_zero_one_and_two():
+    assert tb.stats([]) == {"n": 0, "min": None, "max": None, "p25": None, "p50": None, "p75": None}
+    assert tb.stats([8]) == {"n": 1, "min": 8, "max": 8, "p25": 8, "p50": 8, "p75": 8}
+    # n 2: floor(0.25) = floor(0.5) = floor(0.75) = 0, so every quantile is the smaller value
+    assert tb.stats([8, 4]) == {"n": 2, "min": 4, "max": 8, "p25": 4, "p50": 4, "p75": 4}
+
+
+def test_a_class_with_all_values_equal():
+    s = tb.stats([Decimal("2.500000")] * 7)
+    assert s["n"] == 7 and {s["min"], s["p25"], s["p50"], s["p75"], s["max"]} == {Decimal("2.500000")}
+
+
+def test_the_quantile_names_come_from_the_policy():
+    assert [q for q, _ in tb.QUANTILES] == POLICY["range_quantiles"]["illustration"]
+    changed = json.loads(json.dumps(POLICY))
+    changed["range_quantiles"]["illustration"] = ["p10", "p50"]
+    with pytest.raises(tb.TableError):
+        tb.build_table([], changed, {"snapshot_id": SID, "repositories": []})
+
+
+# ---- figures per class ----
+
+def test_class_figures_equal_hand_computed_values(tmp_path):
+    _, table = built(tmp_path)
+    simple, medium = classes(table)[("Feature", "simple")], classes(table)[("Feature", "medium")]
+    assert simple["n_records"] == 5
+    assert simple["elapsed_merge_hours"] == {"n": 5, "min": dec(1), "p25": dec(2), "p50": dec(3), "p75": dec(4), "max": dec(5)}
+    assert simple["elapsed_close_hours"]["p50"] == dec("3.5") and medium["elapsed_close_hours"]["p50"] == dec(7)
+    assert at_idle(simple, 900)["active_hours"] == {"n": 5, "min": dec(1), "p25": dec(2), "p50": dec(3), "p75": dec(4), "max": dec(5)}
+    assert at_idle(medium, 900)["active_hours"]["p50"] == dec(9)
+
+
+def test_the_class_to_class_p50_ratio_with_both_n(tmp_path):
+    _, table = built(tmp_path)
+    found = {(r["complexity"], r["figure"], r["idle_seconds"]): r for r in table["families"][0]["ratios"]
+             if r["issue_type"] == "Feature"}
+    merge = found[("medium", "elapsed_merge_hours", None)]  # 6 / 3
+    assert merge["ratio"] == dec(2) and (merge["n"], merge["n_lower"], merge["lower_complexity"]) == (5, 5, "simple")
+    assert found[("medium", "elapsed_close_hours", None)]["ratio"] == dec(2)  # 7 / 3.5
+    for idle in THRESHOLDS:
+        assert found[("medium", "active_hours", idle)]["ratio"] == dec(3)  # 9 / 3
+    top = found[("complex", "elapsed_merge_hours", None)]  # Feature / complex holds one record: 3 / 6, with n 1 beside n 5
+    assert top["ratio"] == dec("0.5") and (top["n"], top["n_lower"], top["lower_complexity"]) == (1, 5, "medium")
+    assert not any(r["complexity"] == "simple" for r in table["families"][0]["ratios"])  # the lowest word has no lower class
+
+
+def test_a_ratio_to_an_empty_or_zero_lower_p50_is_null(tmp_path):
+    recs = [rec(1, word="simple", merge=0, close=1), rec(2, word="medium", merge=4, close=5)]
+    _, table = built(tmp_path, recs)
+    merge = next(r for r in table["families"][0]["ratios"] if r["figure"] == "elapsed_merge_hours")
+    assert merge["ratio"] is None and (merge["n"], merge["n_lower"]) == (1, 1)
+    active = next(r for r in table["families"][0]["ratios"] if r["figure"] == "active_hours")
+    assert active["ratio"] is None and (active["n"], active["n_lower"]) == (0, 0)
+
+
+def test_overhead_share_is_overhead_hours_over_active_hours(tmp_path):
+    _, table = built(tmp_path)
+    simple, medium = classes(table)[("Feature", "simple")], classes(table)[("Feature", "medium")]
+    e = at_idle(simple, 1800)
+    assert e["overhead_hours"]["p50"] == dec("1.2")  # (0.75 + 0.3 + 0.15) for the record with 3 active hours
+    assert e["overhead_share"] == {"n": 5, "min": dec("0.4"), "p25": dec("0.4"), "p50": dec("0.4"), "p75": dec("0.4"), "max": dec("0.4")}
+    assert (e["human_wait_share"]["p50"], e["interruption_share"]["p50"], e["downtime_share"]["p50"]) == (dec("0.25"), dec("0.1"), dec("0.05"))
+    assert at_idle(medium, 300)["overhead_share"]["p50"] == dec("0.6") and at_idle(medium, 300)["downtime_hours"]["p50"] == 0
+
+
+def test_share_is_computed_in_whole_seconds_and_a_zero_active_record_has_none():
+    assert tb.share(dec("0.333333"), dec(1)) == dec("0.333333")
+    assert tb.share(dec(1), dec(0)) is None
+    zero = tb.figures(rec(1, merge=1, close=1, active=0, wait=0), THRESHOLDS)["by_threshold"][900]
+    assert "overhead_share" not in zero and zero["overhead_hours"] == 0 and zero["active_hours"] == 0
+
+
+def test_only_complete_records_enter_the_active_and_overhead_figures(tmp_path):
+    _, table = built(tmp_path)
+    bug = classes(table)[("Bug", "simple")]
+    assert bug["n_records"] == 1 and bug["elapsed_merge_hours"]["n"] == 1 and at_idle(bug, 900)["active_hours"]["n"] == 0
+    assert at_idle(bug, 900)["overhead_share"]["p50"] is None
+
+
+def test_close_only_records_have_the_close_end_but_not_the_merge_end(tmp_path):
+    _, table = built(tmp_path)
+    c = classes(table)[(None, "complex")]
+    assert c["elapsed_merge_hours"]["n"] == 0 and c["elapsed_close_hours"]["p50"] == dec(9)
+    assert table["counts"] == {"records": 13, "active_authoritative": 10, "elapsed_only": 3, "elapsed_merge": 12,
+                               "elapsed_close": 13, "non_public_records_not_included": 4}
+
+
+def test_class_order_is_fixed_with_no_type_last_and_complexity_words_in_order(tmp_path):
+    recs = [rec(1, None, "simple"), rec(2, "Feature", "complex"), rec(3, "Bug", "medium"), rec(4, "Feature", "simple"),
+            rec(5, "Bug", "simple"), rec(6, "Feature", None)]
+    _, table = built(tmp_path, recs)
+    assert [(c["issue_type"], c["complexity"]) for c in table["families"][0]["classes"]] == [
+        ("Bug", "simple"), ("Bug", "medium"), ("Feature", "simple"), ("Feature", "complex"), ("Feature", None), (None, "simple")]
+
+
+# ---- the allowance illustration ----
+
+def test_the_allowance_illustration_follows_the_stored_rule(tmp_path):
+    _, table = built(tmp_path)
+    a = table["allowance_illustration"]
+    # 10 complete records at the middle threshold; sorted shares, element floor(9 * 0.5) = 4
+    assert (a["idle_seconds"], a["n"]) == (900, 10) and a["rule"] == POLICY["standard_allowance"]["illustration_rule"]
+    assert a["percent"] == {"human_wait": 25, "interruption": 10, "downtime": 0, "overhead": 40}
+    assert a["median_share"]["overhead"] == dec("0.4")
+
+
+def test_fewer_than_five_qualifying_records_give_no_illustration(tmp_path):
+    folder, table = built(tmp_path, population()[:4] + population()[10:])
+    assert table["allowance_illustration"]["text"] == "no illustration: fewer than 5 records"
+    assert "percent" not in table["allowance_illustration"]
+    assert "no illustration: fewer than 5 records" in section((folder / "table-report.md").read_text(), "## Overhead on top of working time")
+
+
+def test_the_constants_match_the_stored_rule():
+    assert f"fewer than {tb.MIN_ILLUSTRATION} records" in POLICY["standard_allowance"]["illustration_rule"]
+    assert tb.NO_ILLUSTRATION == f"no illustration: fewer than {tb.MIN_ILLUSTRATION} records"
+
+
+def test_percent_rounds_to_the_nearest_five_points_halves_up():
+    assert [tb.round_percent(Decimal(x)) for x in ("0.12", "0.125", "0.13", "0", "1.2", "0.024", "0.026")] == [10, 15, 15, 0, 120, 0, 5]
+
+
+# ---- files ----
+
+def test_table_json_holds_no_issue_number_and_no_record_key(tmp_path):
+    folder, _ = built(tmp_path)
+    text = (folder / "table.json").read_text()
+    assert not re.search(r"#\d", text) and "record_key" not in text and "issues/" not in text
+    assert '"thin"' not in text
+    assert text.endswith("}\n") and text.count("\n") == 1
+
+
+def test_two_builds_are_byte_identical(tmp_path):
+    folder, _ = built(tmp_path)
+    first = {n: (folder / n).read_bytes() for n in ("table.json", "table-report.md")}
+    for n in first:
+        (folder / n).unlink()
+    tb.run(folder)
+    assert {n: (folder / n).read_bytes() for n in first} == first
+    assert first["table-report.md"].endswith(b"\n") and not first["table-report.md"].endswith(b"\n\n")
+    assert not any(line != line.rstrip() for line in first["table-report.md"].decode().splitlines())
+    assert not re.search(r"20\d\d-\d\d-\d\dT", first["table.json"].decode())  # no run timestamp
+
+
+def test_the_first_paragraph_states_the_counts_and_the_public_only_rule(tmp_path):
+    folder, _ = built(tmp_path)
+    first = (folder / "table-report.md").read_text().split("\n\n")[1]
+    assert "13 records of public repositories" in first and "4 records of non-public repositories are not in it" in first
+    assert "10 records have authoritative active hours" in first and "3 have elapsed time only" in first
+    assert "at merge" in first and "at close" in first and "n 12" in first and "n 13" in first
+
+
+def test_the_report_states_n_for_every_class_and_both_clock_ends(tmp_path):
+    folder, table = built(tmp_path)
+    text = (folder / "table-report.md").read_text()
+    sizes = rows(section(text, "## Sample sizes and thin classes"))
+    assert len(sizes) == len(table["families"][0]["classes"]) and all(r[1].isdigit() for r in sizes)
+    figs = rows(section(text, "## Elapsed hours and active hours per class"))
+    assert all(r[2].isdigit() for r in figs)
+    names = {r[1] for r in figs}
+    assert {"elapsed hours at merge", "elapsed hours at close", "active hours, idle 900 s"} <= names
+
+
+def test_thin_lists_for_each_floor_and_n_only(tmp_path):
+    folder, _ = built(tmp_path)
+    text = section((folder / "table-report.md").read_text(), "## Sample sizes and thin classes")
+    lines = text.splitlines()
+
+    def active_line(header):
+        return next(lines[i + 1] for i, ln in enumerate(lines) if ln.startswith(header))
+
+    t5, t10, t15 = (active_line(f"- Thin at floor {f}") for f in (5, 10, 15))
+    assert "Feature / simple" not in t5 and "Bug / simple" in t5 and "Feature / complex" in t5  # n 5 is not below 5
+    assert "Feature / simple" in t10 and "Feature / medium" in t15
+    only = active_line("- Classes named `n only`")
+    assert "Bug / simple (n 0)" in only and "Feature / simple" not in only
+    merge_only = next(ln for ln in lines if ln.startswith("  - by n of elapsed hours at merge") and "n 1" in ln)
+    assert "Bug / simple (n 1)" in merge_only and "Feature / complex (n 1)" in merge_only
+
+
+def test_how_time_varies_with_complexity_states_n_ratio_and_thin_flags(tmp_path):
+    folder, _ = built(tmp_path)
+    text = section((folder / "table-report.md").read_text(), "## How time varies with complexity")
+    table_rows = rows(text)
+    assert table_rows and all(r[2].isdigit() for r in table_rows)
+    feature = text.split("#### Feature\n", 1)[1].split("\n#### ", 1)[0]
+    medium = next(r for r in rows(feature) if r[0] == "medium" and r[1] == "active hours, idle 900 s")
+    assert medium[2:] == ["5", "9.000", "12.000", "simple", "5", "3.000", "thin at 10, 15"]
+    merge = next(r for r in rows(feature) if r[0] == "medium" and r[1] == "elapsed hours at merge")
+    assert merge[3:8] == ["6.000", "8.000", "simple", "5", "2.000"]
+    complex_row = next(r for r in rows(feature) if r[0] == "complex" and r[1] == "elapsed hours at merge")
+    assert complex_row[3] == "n only" and complex_row[5:8] == ["medium", "5", "n only"]  # n 1 beside a lower class with n 5
+    assert "#### no type" in text and "#### Bug" in text
+
+
+def test_the_overhead_section_states_n_beside_each_figure_and_the_illustration(tmp_path):
+    folder, _ = built(tmp_path)
+    text = section((folder / "table-report.md").read_text(), "## Overhead on top of working time")
+    body = rows(text.split("### Illustration")[0])
+    assert body and all(r[3].isdigit() for r in body)
+    assert {r[2] for r in body} >= {"human wait hours", "interruption hours", "downtime hours", "overhead hours",
+                                    "overhead share (overhead / active hours)"}
+    share_row = next(r for r in body if r[0] == "Feature / simple" and r[1] == "900" and r[2].startswith("overhead share"))
+    assert share_row[3:7] == ["5", "0.400", "0.400", "0.400"]
+    assert "No record with complete coverage (n 0): Bug / simple; " in text
+    assert "human wait 25 percent, interruption 10 percent, downtime 0 percent, all overhead 40 percent" in text
+    assert POLICY["standard_allowance"]["illustration_rule"] in text
+
+
+def test_a_second_class_key_family_gets_the_same_figures_and_sections(tmp_path):
+    def word(r):
+        return "complex" if r["claim_complexity"] == "complex" or r["issue_number"] % 2 == 0 else "not-complex"
+
+    registry = {"name": "draft_registry", "words": ("not-complex", "complex"), "class_of": lambda r: (r["issue_type"], word(r))}
+    folder, table = built(tmp_path, families=(*tb.FAMILIES, registry))
+    assert [f["name"] for f in table["families"]] == ["evidence_only", "draft_registry"]
+    second = classes(table, 1)
+    assert second[("Feature", "complex")]["n_records"] + second[("Feature", "not-complex")]["n_records"] == 11
+    assert at_idle(second[("Feature", "complex")], 900)["overhead_share"]["n"] > 0
+    ratio = next(r for r in table["families"][1]["ratios"] if r["figure"] == "elapsed_merge_hours")
+    assert (ratio["complexity"], ratio["lower_complexity"]) == ("complex", "not-complex")
+    text = (folder / "table-report.md").read_text()
+    assert text.count("### issue type plus complex or not complex") == 4  # one per section
+    assert not re.search(r"#\d", (folder / "table.json").read_text())
+
+
+def test_a_manifest_that_does_not_match_the_folder_or_the_policy_is_refused(tmp_path):
+    folder = snapshot(tmp_path, population())
+    manifest = json.loads((folder / "manifest.json").read_text())
+    (folder / "manifest.json").write_text(json.dumps({**manifest, "snapshot_id": "other"}))
+    with pytest.raises(tb.TableError):
+        tb.run(folder)
+    (folder / "manifest.json").write_text(json.dumps({**manifest, "policy_sha256": "0" * 64}))
+    with pytest.raises(tb.TableError):
+        tb.run(folder)
+
+
+def test_floors_and_thresholds_come_from_the_policy(tmp_path):
+    _, table = built(tmp_path)
+    assert table["floors"] == POLICY["sample_floor"]["illustration"] == [5, 10, 15]
+    assert table["idle_thresholds_seconds"] == THRESHOLDS
+
+
+# ---- Task 11: the draft_registry family (issue type plus complex or not complex) ----
+
+def sub(entries, flags=(), basis="paths"):
+    from tools import classify_paths as cp
+    word = cp.COMPLEX if flags and basis == "no-linked-pr" else None if basis == "no-linked-pr" else cp.structural_word(entries, bool(flags))
+    return {"basis": basis, "entry_count": entries, "flag_labels": list(flags), "structural": word}
+
+
+def with_subsystems(recs, plan):
+    """``plan`` gives the (entry count, flags, basis) of each record in order; a record keeps all else."""
+    return [{**r, "subsystems": sub(n, f, b)} for r, (n, f, b) in zip(recs, plan)]
+
+
+def registry_population():
+    recs = population()
+    plan = [(1, (), "paths")] * 3 + [(2, (), "paths")] * 2 + [(3, (), "paths")] * 5 + [(1, (), "paths"), (0, (), "no-linked-pr"), (1, ("security",), "paths")]
+    return with_subsystems(recs, plan)
+
+
+def test_the_registry_family_is_added_only_when_every_record_carries_subsystems(tmp_path):
+    _, plain = built(tmp_path)
+    assert [f["name"] for f in plain["families"]] == ["evidence_only"]  # the first snapshot has no subsystems
+    _, table = built(tmp_path / "again", registry_population())
+    assert [f["name"] for f in table["families"]] == ["evidence_only", "draft_registry"]
+    assert table["families"][1]["class_key"] == POLICY["class_keys"]["draft_registry"]
+    mixed = registry_population()
+    mixed[0]["subsystems"] = None
+    _, table = built(tmp_path / "mixed", mixed)
+    assert [f["name"] for f in table["families"]] == ["evidence_only"]
+
+
+def test_the_registry_rows_hold_n_and_the_same_figures_as_the_other_family(tmp_path):
+    folder, table = built(tmp_path, registry_population())
+    by = classes(table, 1)
+    assert set(by) == {("Feature", "not-complex"), ("Feature", "complex"), ("Bug", "not-complex"), (None, "no-paths")}
+    simple = by[("Feature", "not-complex")]  # records 1 to 3 (merge 1, 2, 3) have one entry
+    assert simple["n_records"] == 3 and simple["elapsed_merge_hours"] == {
+        "n": 3, "min": dec(1), "p25": dec(1), "p50": dec(2), "p75": dec(2), "max": dec(3)}
+    assert at_idle(simple, 900)["active_hours"]["n"] == 3 and at_idle(simple, 900)["overhead_share"]["p50"] == dec("0.4")
+    assert at_idle(by[("Feature", "complex")], 900)["downtime_hours"]["n"] > 0
+    text = (folder / "table-report.md").read_text()
+    assert text.count("### issue type plus complex or not complex") == 4  # one per section
+    assert not re.search(r"#\d", (folder / "table.json").read_text()) and "record_key" not in (folder / "table.json").read_text()
+
+
+def test_a_claim_with_no_pull_request_and_no_flag_is_its_own_class_and_a_flag_alone_is_complex(tmp_path):
+    _, table = built(tmp_path, registry_population())
+    by = classes(table, 1)
+    assert by[(None, "no-paths")]["n_records"] == 1  # record 12: no linked pull request, no flag
+    assert by[("Feature", "complex")]["n_records"] == 8  # records 4 to 10 by two or more entries, record 13 by the flag alone
+    ratios = {(r["issue_type"], r["complexity"]) for r in table["families"][1]["ratios"]}
+    assert (None, "no-paths") not in ratios and ("Feature", "complex") in ratios  # the extra class takes no ratio
+    flagged = registry_population()
+    flagged[11]["subsystems"] = sub(0, ("security",), "no-linked-pr")  # a flag alone is complex even with no pull request
+    _, table = built(tmp_path / "other", flagged)
+    assert classes(table, 1)[(None, "complex")]["n_records"] == 1 and (None, "no-paths") not in classes(table, 1)
+
+
+def test_a_stored_structural_word_that_the_rule_does_not_give_stops_the_table(tmp_path):
+    recs = registry_population()
+    recs[0]["subsystems"]["structural"] = "complex"  # one entry and no flag cannot be complex
+    folder = snapshot(tmp_path, recs)
+    with pytest.raises(tb.TableError, match="differs from the rule"):
+        tb.run(folder)
+
+
+def test_the_registry_class_order_puts_not_complex_before_complex_with_a_ratio(tmp_path):
+    _, table = built(tmp_path, registry_population())
+    ratio = next(r for r in table["families"][1]["ratios"] if r["issue_type"] == "Feature" and r["figure"] == "elapsed_merge_hours")
+    assert (ratio["complexity"], ratio["lower_complexity"], ratio["n"], ratio["n_lower"]) == ("complex", "not-complex", 8, 3)
+    assert [c["complexity"] for c in table["families"][1]["classes"] if c["issue_type"] == "Feature"] == ["not-complex", "complex"]
+
+
+def test_the_table_refuses_a_snapshot_whose_registry_file_changed(tmp_path):
+    folder = snapshot(tmp_path, registry_population())
+    root = folder.parents[1]
+    (root / "subsystems.json").write_text("{}\n")
+    manifest = json.loads((folder / "manifest.json").read_text())
+    (folder / "manifest.json").write_text(json.dumps({**manifest, "registry_sha256": "0" * 64}))
+    with pytest.raises(tb.TableError, match="subsystems.json"):
+        tb.run(folder)
+    (folder / "manifest.json").write_text(json.dumps({**manifest, "registry_sha256": bd.file_hash(root / "subsystems.json")}))
+    assert tb.run(folder)["families"][1]["name"] == "draft_registry"
+
+
+def test_two_builds_of_a_registry_table_are_byte_identical(tmp_path):
+    folder, _ = built(tmp_path, registry_population())
+    first = {n: (folder / n).read_bytes() for n in ("table.json", "table-report.md")}
+    for n in first:
+        (folder / n).unlink()
+    tb.run(folder)
+    assert {n: (folder / n).read_bytes() for n in first} == first
diff --git a/.dev/estimation/tools/test_build_dataset.py b/.dev/estimation/tools/test_build_dataset.py
new file mode 100644
index 000000000..ba13247a7
--- /dev/null
+++ b/.dev/estimation/tools/test_build_dataset.py
@@ -0,0 +1,387 @@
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
+
+
+# ---- Task 11: the rebuild with the draft registry ----
+
+def tree_bytes(folder):
+    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in sorted(Path(folder).rglob("*")) if p.is_file()}
+
+
+def test_a_manifest_names_its_input_snapshot_only_for_a_rebuild(tmp_path):
+    root = prepare(tmp_path)
+    assert "input_snapshot" not in build(root)
+    assert build(root, input_snapshot="abc")["input_snapshot"] == "abc"
+
+
+def test_the_rebuild_makes_a_new_snapshot_identifier_and_keeps_the_first_snapshot_untouched(tmp_path):
+    from tools import rebuild
+    from tools import table as tb
+    from tools.test_classify_paths import first_snapshot
+    root, first = first_snapshot(tmp_path)
+    before = {side: tree_bytes(root / side / first) for side in ("dataset",)}
+    first_manifest = json.loads((root / "dataset" / first / "manifest.json").read_text())
+    new = rebuild.rebuild(first, root, summary_dir=None)
+    assert new != first and len(new) == 12
+    assert {side: tree_bytes(root / side / first) for side in ("dataset",)} == before  # the first snapshot is byte-identical
+    manifest = json.loads((root / "dataset" / new / "manifest.json").read_text())
+    assert manifest["snapshot_id"] == new and manifest["input_snapshot"] == first
+    assert manifest["registry_sha256"] == bd.file_hash(root / "subsystems.json") and first_manifest["registry_sha256"] is None
+    assert manifest["snapshot_id"] == bd.snapshot_id(manifest["policy_line"], manifest["source_hashes"],
+                                                     manifest["transcript_interval_sha256"], manifest["registry_sha256"])
+    assert manifest["source_hashes"] == first_manifest["source_hashes"]  # the same raw data, hashed where it already is
+    assert not (root / "dataset" / new / "raw").exists() and not (root / "dataset" / "pending").exists()  # nothing copied
+    assert not (root / "local" / "pending").exists()
+    rows = tb.load(root / "dataset" / new / "dataset.jsonl")
+    assert rows and all(r["subsystems"] and r["subsystems"]["entry_count"] is not None for r in rows)
+    first_rows = tb.load(root / "dataset" / first / "dataset.jsonl")
+    assert [{k: v for k, v in r.items() if k != "subsystems"} for r in rows] == [
+        {k: v for k, v in r.items() if k != "subsystems"} for r in first_rows]  # only subsystems changed
+
+
+def test_the_rebuild_table_has_the_registry_rows_with_n_and_two_builds_are_byte_identical(tmp_path):
+    from tools import rebuild
+    from tools import table as tb
+    from tools.test_classify_paths import first_snapshot
+    root, first = first_snapshot(tmp_path)
+    new = rebuild.rebuild(first, root, summary_dir=None)
+    folder = root / "dataset" / new
+    table = json.loads((folder / "table.json").read_text())
+    assert [f["name"] for f in table["families"]] == ["evidence_only", "draft_registry"]
+    registry = table["families"][1]
+    assert [(c["issue_type"], c["complexity"], c["n_records"]) for c in registry["classes"]] == [("Feature", "complex", 1)]
+    assert "### issue type plus complex or not complex" in (folder / "table-report.md").read_text()
+    first_run = {n: (folder / n).read_bytes() for n in ("table.json", "table-report.md")}
+    for n in first_run:
+        (folder / n).unlink()
+    tb.run(folder)
+    assert {n: (folder / n).read_bytes() for n in first_run} == first_run
+
+
+def test_the_population_guard_of_the_rebuild_reads_the_list_from_the_first_snapshot(tmp_path):
+    from tools import rebuild
+    from tools.test_classify_paths import first_snapshot
+    root, first = first_snapshot(tmp_path)
+    rebuild.rebuild(first, root, summary_dir=None)  # the list sits in dataset/<first>/survey.json: no missing-list error
+    other_root, other_first = first_snapshot(tmp_path / "again")
+    survey_path = other_root / "dataset" / other_first / "survey.json"
+    survey = json.loads(survey_path.read_text())
+    del survey["repositories"][0]["claim_issue_numbers"]
+    survey_path.write_text(json.dumps(survey))
+    with pytest.raises(records.PopulationGuardError, match="no claimed-issue list"):
+        rebuild.rebuild(other_first, other_root, summary_dir=None)
+    assert not (other_root / "dataset" / "pending").exists()  # nothing half-written is left behind
+    assert sorted(p.name for p in (other_root / "dataset").iterdir()) == [other_first]
+
+
+def test_the_rebuild_refuses_a_stale_pending_folder_an_unfinished_snapshot_and_a_bad_registry(tmp_path):
+    from tools import classify_paths, rebuild
+    from tools.test_classify_paths import first_snapshot
+    root, first = first_snapshot(tmp_path)
+    (root / "dataset" / "pending").mkdir()
+    with pytest.raises(rebuild.RebuildError, match="pending"):
+        rebuild.rebuild(first, root, summary_dir=None)
+    (root / "dataset" / "pending").rmdir()
+    with pytest.raises(rebuild.RebuildError, match="not a finished snapshot"):
+        rebuild.rebuild("nope", root, summary_dir=None)
+    registry = json.loads((root / "subsystems.json").read_text())
+    registry["entries"][0]["boundary"] = ""
+    (root / "subsystems.json").write_text(json.dumps(registry))
+    with pytest.raises(classify_paths.RegistryError, match="boundary"):
+        rebuild.rebuild(first, root, summary_dir=None)
+
+
+def test_a_changed_registry_gives_another_identifier_than_the_first_snapshot_and_than_another_registry(tmp_path):
+    from tools import rebuild
+    from tools.test_classify_paths import first_snapshot
+    root, first = first_snapshot(tmp_path)
+    one = rebuild.rebuild(first, root, summary_dir=None)
+    registry = json.loads((root / "subsystems.json").read_text())
+    registry["entries"][0]["capability"] = "skill packages, reworded"
+    (root / "subsystems.json").write_text(json.dumps(registry, indent=2) + "\n")
+    two = rebuild.rebuild(first, root, summary_dir=None)
+    assert len({first, one, two}) == 3
+    assert json.loads((root / "dataset" / two / "manifest.json").read_text())["registry_sha256"] != \
+        json.loads((root / "dataset" / one / "manifest.json").read_text())["registry_sha256"]
diff --git a/.dev/estimation/evidence/registry-per-claim.md b/.dev/estimation/evidence/registry-per-claim.md
new file mode 100644
index 000000000..c39985441
--- /dev/null
+++ b/.dev/estimation/evidence/registry-per-claim.md
@@ -0,0 +1,152 @@
+# Registry per claim, snapshot 4ee616f7a807
+
+This file compares, for every completed claim of a public repository with a linked merged pull request, the recorded complexity word with the structural word of the draft subsystem registry (`.dev/estimation/subsystems.json`, sha256 51e25c5a2e2c767aee7deaaaf5794ae3167c9ac2170aa5a0c900e71b9e1dcabf). The registry is a draft proposal for Clay, and the granularity of the registry decides routes: the structural word is `complex` when two or more entries are touched or the security or data-migration flag is set. No complexity cutoff, band or floor is chosen here. The structural word is shown beside the recorded word; it replaces nothing. Every number is computed from the dataset of the snapshot by `.dev/estimation/tools/per_claim.py`.
+
+## Where the launch level, the chain row and the flag come from
+
+Read from `~/.claude/skills/sc-issue-protocol/refs/claim.md` (sha256 b07c5c867c16995a153fce8783f523c71fc29c7ed5f5d4243cbd6df44dc76a71) and `~/.claude/skills/sc-issue-protocol/refs/chains.md` (sha256 ce0e795f89b88273dc4d5d8727ee5d532967fb258d366617b05fcce26743ed76). The recorded complexity word is the word the claim comment holds (`simple`, `medium` or `complex`). The skill's rubric row for it, verbatim:
+
+> | complex | over 16 hours, or more than one subsystem, or a security or data-migration change |
+
+The rule that turns the type, the complexity word and the effort estimate into a launch level (Wave 5 step 3), verbatim:
+
+> 3. Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`.
+
+The default chain rows (`refs/chains.md`), verbatim (the chain column is cut to the row name and tier line here; the file has the full chains):
+
+> Feature, simple | `/model claude-gw-tier2`
+> Feature, medium | `/model claude-gw-tier1b`
+> Feature, complex | `/model claude-gw-tier1b`
+> Bug, simple | `/model claude-gw-tier2`
+> Bug, medium | `/model claude-gw-tier1b`
+> Bug, complex | `/model claude-gw-tier1b`
+
+How the structural word is mapped onto these rules, and where the skill gives no mapping:
+
+- The skill's launch rule reads the type, the complexity word and the hours. A launch level for the structural word uses the same rule with the structural word in place of the recorded word. The skill has no word `not-complex`; it is treated as `simple` or `medium`, which the launch rule treats alike.
+- Chain rows exist for the types Feature and Bug and the words simple, medium and complex. The structural word `complex` gives the row of that word. The word `not-complex` gives no single row: it stands for two rows, simple or medium, and the file says so instead of picking one. This mapping cannot be taken from the skill.
+- A type other than Feature or Bug (Task, or no type) is not one of the allowed words, so the rule gives `worktree` and there is no chain row. A claim whose effort is a range has no single number of hours and also gives `worktree`.
+- The effort in hours is the claim-time estimate in the record, and the type is the GitHub issue type in the record. The skill's rule reads both from the issue summary, which the dataset does not hold, so an issue with no GitHub issue type shows type none here and gets `worktree`, which can differ from the level the skill gave at the time.
+
+## Source of the security and data-migration flag (UNVERIFIED)
+
+The flag is read from the issue labels security, data-migration. UNVERIFIED: the skill's rubric says "a security or data-migration change" but names no label, so these two label names are an assumption until Clay or the owner confirms them. The raw data of the public repositories holds 198 issues; the labels on them are:
+
+| Label | Issues |
+| --- | --- |
+| enhancement | 64 |
+| bug | 31 |
+| issue-watch:trigger | 8 |
+| documentation | 2 |
+
+Issues of public repositories that carry one of the two labels: 0; claims in this table whose flag is set: 0. Claims of non-public repositories whose flag is set: 0 of 7 (counts only).
+
+## Counts for public repositories
+
+Claims with a linked merged pull request: 50. Structural word `complex`: 38; `not-complex`: 12. Recorded word `complex`: 24. Claims where the two words differ: 16 (complex against complex, and simple or medium against not-complex, count as the same word).
+
+| Recorded word | Structural not-complex | Structural complex |
+| --- | --- | --- |
+| simple | 3 | 4 |
+| medium | 8 | 11 |
+| complex | 1 | 23 |
+
+Paths of these claims' pull requests: 8023 acquired; 852 mapped to an entry (10.62 percent); 7169 ignored under `.dev/` or `.claude/` (89.36 percent); 2 unmapped (0.02 percent). Accounting check per pull request (mapped plus ignored plus unmapped equals acquired): 64 pass, 0 fail, 0 counted separately because their file list is truncated (not counted as passing).
+
+Unmapped paths by top folder (claims that touch one): unmapped:scripts 1; unmapped:tests 1.
+
+## Completed complex claims whose paths map to one entry
+
+Fixed list for this snapshot: claims of public repositories whose recorded word is `complex` and whose paths touch exactly one entry. n 1 of 24 recorded complex claims with a linked merged pull request.
+
+| Claim | Entry | Structural word |
+| --- | --- | --- |
+| ironbellyorg/ironclaude#450 | issue-watcher | not-complex |
+
+## Claims where the structural word differs from the recorded word
+
+n 16 of 50. Each is also marked DIFFERS in the table below; none is left out.
+
+| Claim | Entries | Recorded word | Structural word |
+| --- | --- | --- | --- |
+| ironbellyorg/ironclaude#289 | 3 | medium | complex |
+| ironbellyorg/ironclaude#290 | 3 | medium | complex |
+| ironbellyorg/ironclaude#375 | 2 | medium | complex |
+| ironbellyorg/ironclaude#389 | 3 | medium | complex |
+| ironbellyorg/ironclaude#450 | 1 | complex | not-complex |
+| ironbellyorg/ironclaude#517 | 2 | medium | complex |
+| ironbellyorg/ironclaude#599 | 2 | medium | complex |
+| ironbellyorg/ironclaude#610 | 2 | simple | complex |
+| ironbellyorg/ironclaude#676 | 3 | medium | complex |
+| ironbellyorg/ironclaude#703 | 3 | medium | complex |
+| ironbellyorg/ironclaude#737 | 2 | medium | complex |
+| ironbellyorg/ironclaude#758 | 3 | simple | complex |
+| ironbellyorg/ironclaude#834 | 2 | medium | complex |
+| ironbellyorg/ironclaude#848 | 8 | medium | complex |
+| ironbellyorg/ironclaude#922 | 3 | simple | complex |
+| ironbellyorg/ironclaude#926 | 6 | simple | complex |
+
+## Non-public repositories (counts only)
+
+Per-claim rows of non-public repositories are not in this file; they are in a local file that is never committed.
+
+| Repository | Records | Claims with a linked merged pull request | Paths mapped | Paths ignored | Paths unmapped |
+| --- | --- | --- | --- | --- | --- |
+| <non-public repository> | 7 | 7 | 20 | 109 | 30 |
+
+## Per-claim table
+
+n 50 claims of public repositories with a linked merged pull request. 5 further records have no linked merged pull request and are not listed (they have no changed paths). `Words` says DIFFERS when the structural word differs from the recorded word.
+
+| Claim | Type | Entries | Recorded word | Structural word | Words | Launch level, recorded word | Launch level, structural word | Chain row, recorded word | Chain row, structural word |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| ironbellyorg/ironclaude#289 | none | 3 | medium | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#290 | none | 3 | medium | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#315 | Bug | 4 | complex | complex | same | full (bug) | full (bug) | Bug, complex | Bug, complex |
+| ironbellyorg/ironclaude#326 | Feature | 7 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
+| ironbellyorg/ironclaude#331 | Feature | 3 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
+| ironbellyorg/ironclaude#346 | none | 3 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#352 | none | 1 | medium | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#361 | none | 2 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#375 | Feature | 2 | medium | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, medium | Feature, complex |
+| ironbellyorg/ironclaude#384 | none | 8 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#389 | none | 3 | medium | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#390 | none | 3 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#393 | none | 1 | medium | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#394 | none | 3 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#438 | none | 5 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#440 | none | 1 | medium | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#441 | none | 2 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#443 | none | 1 | medium | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#450 | none | 1 | complex | not-complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#454 | none | 15 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#472 | none | 1 | simple | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#473 | none | 1 | simple | not-complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#504 | Feature | 3 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
+| ironbellyorg/ironclaude#512 | Feature | 3 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
+| ironbellyorg/ironclaude#517 | Bug | 2 | medium | complex | DIFFERS | full (bug) | full (bug) | Bug, medium | Bug, complex |
+| ironbellyorg/ironclaude#597 | Bug | 1 | simple | not-complex | same | full (bug) | full (bug) | Bug, simple | Bug, simple or medium (the skill has no row for not-complex) |
+| ironbellyorg/ironclaude#599 | Feature | 2 | medium | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, medium | Feature, complex |
+| ironbellyorg/ironclaude#606 | Feature | 2 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
+| ironbellyorg/ironclaude#610 | Task | 2 | simple | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type Task) | no row (type Task) |
+| ironbellyorg/ironclaude#624 | Feature | 5 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
+| ironbellyorg/ironclaude#638 | Feature | 2 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
+| ironbellyorg/ironclaude#651 | Feature | 1 | medium | not-complex | same | full (simple or medium feature of 16 hours or less) | full (simple or medium feature of 16 hours or less) | Feature, medium | Feature, simple or medium (the skill has no row for not-complex) |
+| ironbellyorg/ironclaude#668 | Feature | 5 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
+| ironbellyorg/ironclaude#669 | Feature | 1 | medium | not-complex | same | full (simple or medium feature of 16 hours or less) | full (simple or medium feature of 16 hours or less) | Feature, medium | Feature, simple or medium (the skill has no row for not-complex) |
+| ironbellyorg/ironclaude#676 | none | 3 | medium | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#687 | Feature | 5 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
+| ironbellyorg/ironclaude#698 | Bug | 3 | complex | complex | same | full (bug) | full (bug) | Bug, complex | Bug, complex |
+| ironbellyorg/ironclaude#703 | Task | 3 | medium | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type Task) | no row (type Task) |
+| ironbellyorg/ironclaude#737 | Bug | 2 | medium | complex | DIFFERS | full (bug) | full (bug) | Bug, medium | Bug, complex |
+| ironbellyorg/ironclaude#751 | Bug | 1 | medium | not-complex | same | full (bug) | full (bug) | Bug, medium | Bug, simple or medium (the skill has no row for not-complex) |
+| ironbellyorg/ironclaude#758 | Feature | 3 | simple | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, simple | Feature, complex |
+| ironbellyorg/ironclaude#764 | Bug | 2 | complex | complex | same | full (bug) | full (bug) | Bug, complex | Bug, complex |
+| ironbellyorg/ironclaude#780 | Bug | 1 | medium | not-complex | same | full (bug) | full (bug) | Bug, medium | Bug, simple or medium (the skill has no row for not-complex) |
+| ironbellyorg/ironclaude#826 | Feature | 6 | complex | complex | same | worktree (complex feature) | worktree (complex feature) | Feature, complex | Feature, complex |
+| ironbellyorg/ironclaude#834 | Feature | 2 | medium | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, medium | Feature, complex |
+| ironbellyorg/ironclaude#838 | none | 3 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#848 | Feature | 8 | medium | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, medium | Feature, complex |
+| ironbellyorg/ironclaude#879 | none | 2 | complex | complex | same | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type none) | no row (type none) |
+| ironbellyorg/ironclaude#922 | Task | 3 | simple | complex | DIFFERS | worktree (could not read type, complexity or hours) | worktree (could not read type, complexity or hours) | no row (type Task) | no row (type Task) |
+| ironbellyorg/ironclaude#926 | Feature | 6 | simple | complex | DIFFERS | full (simple or medium feature of 16 hours or less) | worktree (complex feature) | Feature, simple | Feature, complex |
diff --git a/.dev/estimation/dataset/4ee616f7a807/manifest.json b/.dev/estimation/dataset/4ee616f7a807/manifest.json
new file mode 100644
index 000000000..b130ac8e6
--- /dev/null
+++ b/.dev/estimation/dataset/4ee616f7a807/manifest.json
@@ -0,0 +1,78 @@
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
+  "input_snapshot": "4af79006e845",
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
+  "registry_sha256": "51e25c5a2e2c767aee7deaaaf5794ae3167c9ac2170aa5a0c900e71b9e1dcabf",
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
+  "snapshot_id": "4ee616f7a807",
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
