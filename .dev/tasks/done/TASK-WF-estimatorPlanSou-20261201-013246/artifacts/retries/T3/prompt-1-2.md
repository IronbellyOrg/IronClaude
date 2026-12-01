dc6f2c381e266b4b01ec6cbc0fb05c7f48f01f3c
Review one task for spec compliance.

Task brief: ## Task 3: Promote `build_dataset`, `classify_paths`, `table` and `transcripts`

Depends on: Task 2

Move `build_dataset.py` (imports `active_time`, `records`, `visibility`), `classify_paths.py` (imports no sibling), `table.py` (imports `active_time`, `build_dataset`, `classify_paths`, `records`) and `transcripts.py` (imports `adapters`, `build_dataset`, `visibility`) into `src/superclaude/cli/estimate/`, in that order, with the same behaviour and the same deterministic outputs; stubs stay under `.dev/estimation/tools/`. Move `test_table.py` and `test_transcripts.py` to `tests/estimate/`. Split `test_classify_paths.py` (it imports `build_dataset`, `classify_paths`, `per_claim`, `rebuild`, `records`, `visibility`, `table` and the helpers of `test_records`; the cases that call `rebuild` or `per_claim` are at `:360-470`, and the helper `first_snapshot` is at `:341-353`): the cases and helpers that use neither `rebuild` nor `per_claim`, including `first_snapshot` and the `SAMPLE` registry, move now to `tests/estimate/test_classify_paths.py`; the cases that use `rebuild` or `per_claim` stay in `.dev/estimation/tools/test_classify_paths.py` until Task 4, importing the moved helpers from `tests.estimate.test_classify_paths`. Rewrite the import of `first_snapshot` in `.dev/estimation/tools/test_build_dataset.py` (`:302`, `:327`, `:344`, `:360`, `:377`) to `from tests.estimate.test_classify_paths import first_snapshot`. The tests that stay under `.dev` import `tests.estimate` through the `conftest.py` of Task 2, so they run alone. Rewrite the path anchors that assumed the tools folder (`table.py:377` uses `folder.resolve().parents[1]`: check what it must resolve to when run from the package and keep the same result for a snapshot folder).

Acceptance criteria:
- T3.AC1: `uv run pytest tests/estimate -q` passes for all moved tests, `uv run pytest .dev/estimation/tools -q` passes for the files that stay (the evidence generators reach the moved modules through the stubs), and `uv run ruff check src/superclaude/cli/estimate tests/estimate` passes.
- T3.AC2: Rebuilding `table.json` and `table-report.md` for the snapshot `.dev/estimation/dataset/4ee616f7a807` with the promoted `table.py` into a scratch folder gives bytes identical to the stored files (a test in `tests/estimate/test_table.py` does the comparison and skips when the snapshot folder is absent).
- T3.AC3: The test count of the old `test_classify_paths.py` equals the count of the moved file plus the count of the file that stays (nothing lost in the split), and `uv run python -I .dev/estimation/tools/findings_figures.py check` and `proposal_figures.py check` report 0 problems.
- T3.AC4: The SHA-256 values listed in `.dev/estimation/evidence/proposal.md` still equal the files.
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
Start sha: dc6f2c381e266b4b01ec6cbc0fb05c7f48f01f3c
Diff against the start snapshot: diff --git a/.dev/estimation/tools/build_dataset.py b/.dev/estimation/tools/build_dataset.py
index c37125d4b..2b611a6cb 100644
--- a/.dev/estimation/tools/build_dataset.py
+++ b/.dev/estimation/tools/build_dataset.py
@@ -1,217 +1,14 @@
-"""Build dataset.jsonl, rejects.jsonl and manifest.json from the acquired raw pages (no network).
+"""Stub: the module moved to ``superclaude.cli.estimate.build_dataset``.
 
-Run from the repository root: ``uv run python .dev/estimation/tools/build_dataset.py``.
-
-Outputs go to ``dataset/pending/`` (public repositories, committed) and ``local/pending/`` (per-record data of
-non-public repositories, never committed). The builder refuses to run unless ``policy.json`` still matches the
-last line of ``policy-hash.txt``. Tasks 8 and 11 reuse ``run`` (with their own inputs and ``postprocess``) and
-``snapshot_id``; ``snapshot_id`` in the manifest stays null until a task finalizes the snapshot.
+``tools.build_dataset`` is the same module object, so ``from tools import build_dataset`` keeps
+working for the tools and tests that stay in this folder. Run as a script
+(``uv run python .dev/estimation/tools/build_dataset.py``) it still runs the module's main.
 """
-from __future__ import annotations
-
-import hashlib
-import json
+import importlib
+import runpy
 import sys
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
-        interval_path=None, registry_path=None, input_snapshot=None):
-    """Build the pending dataset. Returns the manifest dict (public part).
-
-    ``public_in`` / ``local_in`` are the folders holding ``survey.json`` + ``raw/`` and ``survey-local.json`` + ``raw/``
-    (default: the pending folders). ``interval_path`` is the transcript interval file (its hash is a snapshot source);
-    every record gets its start resolved and its active-time fields filled from it (``unavailable`` when it has no
-    intervals for the record). ``postprocess(record, repo, vis)`` may fill more fields (Task 11). A rebuild reads its
-    inputs from a finished snapshot and copies none of them; ``input_snapshot`` names that snapshot in the manifest,
-    so the raw hashes in ``source_hashes`` can be checked against the raw folder it holds.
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
-    if input_snapshot:
-        manifest["input_snapshot"] = input_snapshot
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
 
 if __name__ == "__main__":
-    interval = visibility.pending_root(visibility.NON_PUBLIC, visibility.ROOT) / "transcript-intervals.jsonl"
-    result = run(interval_path=interval)
-    print(f"included {result['included']}, excluded {result['excluded']}; manifest policy {result['policy_sha256'][:12]}")
-    print(f"snapshot {finalize()}")
+    runpy.run_module("superclaude.cli.estimate.build_dataset", run_name="__main__")
+else:
+    sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.build_dataset")
diff --git a/.dev/estimation/tools/classify_paths.py b/.dev/estimation/tools/classify_paths.py
index f82a30ce1..d7a5721ef 100644
--- a/.dev/estimation/tools/classify_paths.py
+++ b/.dev/estimation/tools/classify_paths.py
@@ -1,222 +1,9 @@
-"""The one path classifier: changed paths to registry entries, plus the structural complexity word.
+"""Stub: the module moved to ``superclaude.cli.estimate.classify_paths``.
 
-The registry is ``.dev/estimation/subsystems.json`` (a draft proposal for Clay). Rules, in order:
-
-1. A path under an ``ignore`` prefix is ignored (counts 0 and is its own accounting bucket).
-2. Any other path is matched to the entry (or ``restates`` link) with the longest matching prefix, by string prefix.
-3. A path no prefix matches is listed as ``unmapped:<top folder>`` (``unmapped:.`` for a file at the repository root).
-4. Distinct entries are counted. A ``restates`` path is mapped; it adds its link's entry only when the change touches
-   none of the link's listed sources (it counts 1), and nothing when it touches one (it counts 0).
-
-Per pull request three accounting outputs (mapped, ignored, unmapped paths) are returned, and their total must equal the
-acquired paths of that pull request. A pull request flagged ``files_truncated`` is counted separately and never counts as
-passing that check (X-001).
-
-The structural word is ``complex`` when two or more entries are touched or an issue label of ``FLAG_LABELS`` is set,
-else ``not-complex``. The issue labels ``security`` and ``data-migration`` are the source of the flag; whether the
-repository really uses those label names is UNVERIFIED (see ``registry-per-claim.md``). No cutoff, band or floor
-is chosen here beyond the two-entry rule of the issue protocol's complexity table.
-
-Standard library only; no other tool module is imported.
+``tools.classify_paths`` is the same module object, so ``from tools import
+classify_paths`` keeps working for the tools and tests that stay in this folder.
 """
-from __future__ import annotations
-
-import json
-from pathlib import Path
-
-FLAG_LABELS = ("security", "data-migration")
-COMPLEX = "complex"
-NOT_COMPLEX = "not-complex"
-MIN_ENTRIES_FOR_COMPLEX = 2
-MAPPED, IGNORED, UNMAPPED = "mapped", "ignored", "unmapped"
-PASS, FAIL, TRUNCATED = "pass", "fail", "truncated"
-REQUIRED_IGNORE = (".dev/", ".claude/")
-ENTRY_FIELDS = ("name", "capability", "boundary")
-
-
-class RegistryError(Exception):
-    """The registry file does not meet the rules of the draft."""
-
-
-class AccountingError(Exception):
-    """mapped plus ignored plus unmapped paths differ from the acquired paths of a pull request."""
-
-
-def _text(value):
-    return isinstance(value, str) and bool(value.strip())
-
-
-def _text_list(value):
-    return isinstance(value, list) and bool(value) and all(_text(v) for v in value)
-
-
-class Registry:
-    """A validated registry. ``rules`` is the list of ``(prefix, entry name, restates link or None)``."""
-
-    def __init__(self, data):
-        self.data = validate(data)
-        self.ignore = tuple(data["ignore"])
-        self.rules = [(p, e["name"], None) for e in data["entries"] for p in e["prefixes"]]
-        self.rules += [(r["prefix"], r["entry"], r) for r in data.get("restates", [])]
-        self.names = [e["name"] for e in data["entries"]]
-
-    def bucket(self, path):
-        """``(ignored, None, None)``, ``(mapped, entry name, restates link or None)`` or ``(unmapped, label, None)``."""
-        if path.startswith(self.ignore):
-            return (IGNORED, None, None)
-        best = None
-        for prefix, name, link in self.rules:
-            if path.startswith(prefix) and (best is None or len(prefix) > len(best[0])):
-                best = (prefix, name, link)
-        if best is None:
-            top = path.split("/", 1)[0] if "/" in path else "."
-            return (UNMAPPED, f"unmapped:{top}", None)
-        return (MAPPED, best[1], best[2])
-
-
-def validate(data):
-    """Raise RegistryError unless ``data`` is a registry this classifier accepts; return it."""
-    if not isinstance(data, dict):
-        raise RegistryError("the registry is not a JSON object")
-    if not _text(data.get("draft_notice")):
-        raise RegistryError("the registry has no draft_notice header")
-    ignore = data.get("ignore")
-    if not _text_list(ignore) or any(r not in ignore for r in REQUIRED_IGNORE):
-        raise RegistryError(f"ignore must be a list that holds {list(REQUIRED_IGNORE)}")
-    entries = data.get("entries")
-    if not isinstance(entries, list) or not entries:
-        raise RegistryError("the registry has no entries")
-    names, seen = [], {}
-    for i, entry in enumerate(entries):
-        if not isinstance(entry, dict):
-            raise RegistryError(f"entry {i} is not an object")
-        for field in ENTRY_FIELDS:
-            if not _text(entry.get(field)):
-                raise RegistryError(f"entry {i} ({entry.get('name')!r}) has an empty {field}")
-        if not _text_list(entry.get("prefixes")):
-            raise RegistryError(f"entry {i} ({entry['name']!r}) has an empty prefix list")
-        names.append(entry["name"])
-        for prefix in entry["prefixes"]:
-            _claim_prefix(seen, prefix, entry["name"], ignore)
-    if len(set(names)) != len(names):
-        raise RegistryError("entry names are not unique")
-    for i, link in enumerate(data.get("restates", [])):
-        if not isinstance(link, dict) or not _text(link.get("prefix")) or not _text_list(link.get("sources")):
-            raise RegistryError(f"restates link {i} needs a prefix and a non-empty list of sources")
-        if link.get("entry") not in names:
-            raise RegistryError(f"restates link {i} names an unknown entry {link.get('entry')!r}")
-        _claim_prefix(seen, link["prefix"], f"restates {link['prefix']}", ignore)
-        if any(s.startswith(tuple(ignore)) for s in link["sources"]):
-            raise RegistryError(f"restates link {i} lists an ignored path as a source")
-    return data
-
-
-def _claim_prefix(seen, prefix, owner, ignore):
-    if prefix.startswith(tuple(ignore)):
-        raise RegistryError(f"prefix {prefix!r} of {owner} lies under an ignored folder")
-    if prefix in seen:
-        raise RegistryError(f"prefix {prefix!r} is held by both {seen[prefix]} and {owner}")
-    seen[prefix] = owner
-
-
-def load_registry(path):
-    try:
-        data = json.loads(Path(path).read_text(encoding="utf-8"))
-    except (OSError, ValueError) as err:
-        raise RegistryError(f"cannot read the registry {path}: {err}") from err
-    return Registry(data)
-
-
-# ---- classification ----
-
-def classify(paths, registry, change_paths=None):
-    """Classify ``paths`` (one pull request, or a whole change when ``change_paths`` is None).
-
-    ``change_paths`` is every path of the change (all linked pull requests); it decides whether a ``restates`` path
-    touches a source. Returns the three accounting lists, the distinct entries and the unmapped labels.
-    """
-    paths = list(paths)
-    touched = paths if change_paths is None else list(change_paths)
-    mapped, ignored, unmapped, labels, entries, restated = [], [], [], set(), set(), []
-    for path in paths:
-        kind, name, link = registry.bucket(path)
-        if kind == IGNORED:
-            ignored.append(path)
-        elif kind == UNMAPPED:
-            unmapped.append(path)
-            labels.add(name)
-        else:
-            mapped.append(path)
-            if link is None:
-                entries.add(name)
-            else:
-                counts = not any(t.startswith(tuple(link["sources"])) for t in touched)
-                restated.append({"path": path, "entry": name, "counts": 1 if counts else 0})
-                if counts:
-                    entries.add(name)
-    return {"entries": sorted(entries), "entry_count": len(entries), "mapped": mapped, "ignored": ignored,
-            "unmapped": unmapped, "unmapped_labels": sorted(labels), "restates": restated}
-
-
-def accounting(result, acquired):
-    """The three bucket counts against the acquired paths: ``ok`` needs equal counts and equal path lists."""
-    acquired = list(acquired)
-    held = result["mapped"] + result["ignored"] + result["unmapped"]
-    return {"acquired": len(acquired), "mapped": len(result["mapped"]), "ignored": len(result["ignored"]),
-            "unmapped": len(result["unmapped"]), "ok": len(held) == len(acquired) and sorted(held) == sorted(acquired)}
-
-
-def check_accounting(result, acquired):
-    """Raise AccountingError unless mapped plus ignored plus unmapped equal the acquired paths."""
-    acc = accounting(result, acquired)
-    if not acc["ok"]:
-        raise AccountingError(
-            f"mapped {acc['mapped']} + ignored {acc['ignored']} + unmapped {acc['unmapped']} differ from "
-            f"{acc['acquired']} acquired paths")
-    return acc
-
-
-def structural_word(entry_count, flagged):
-    """``complex`` for two or more entries or a security or data-migration flag, else ``not-complex``."""
-    return COMPLEX if entry_count >= MIN_ENTRIES_FOR_COMPLEX or flagged else NOT_COMPLEX
-
-
-def flag_labels(labels):
-    """The labels of ``FLAG_LABELS`` found among issue labels (case-insensitive), sorted."""
-    return sorted({str(label).strip().lower() for label in labels or []} & set(FLAG_LABELS))
-
-
-def classify_change(prs, registry, labels=()):
-    """Classify the change of one claim.
-
-    ``prs`` is a list of ``{"number", "paths", "files_truncated"}``, one per linked merged pull request.
-    A pull request with ``files_truncated`` is counted separately: its check is ``truncated``, never ``pass``.
-    """
-    every = [p for pr in prs for p in pr["paths"]]
-    whole = classify(every, registry)
-    flags = flag_labels(labels)
-    rows, labels_seen = [], set()
-    for pr in prs:
-        part = classify(pr["paths"], registry, every)
-        acc = accounting(part, pr["paths"])
-        status = TRUNCATED if pr.get("files_truncated") else PASS if acc["ok"] else FAIL
-        rows.append({"number": pr["number"], "acquired": acc["acquired"], "mapped": acc["mapped"],
-                     "ignored": acc["ignored"], "unmapped": acc["unmapped"],
-                     "files_truncated": bool(pr.get("files_truncated")), "check": status})
-        labels_seen.update(part["unmapped_labels"])
-    if not prs:
-        basis, word = "no-linked-pr", (COMPLEX if flags else None)
-    else:
-        basis = "files-truncated" if any(r["files_truncated"] for r in rows) else "paths"
-        word = structural_word(whole["entry_count"], bool(flags))
-    return {"entries": whole["entries"], "entry_count": whole["entry_count"], "flag_labels": flags,
-            "structural": word, "basis": basis, "unmapped_labels": sorted(labels_seen), "prs": rows,
-            "paths": {"acquired": sum(r["acquired"] for r in rows), "mapped": sum(r["mapped"] for r in rows),
-                      "ignored": sum(r["ignored"] for r in rows), "unmapped": sum(r["unmapped"] for r in rows)}}
-
+import importlib
+import sys
 
-def structural_of(sub):
-    """The structural word a stored ``subsystems`` value implies (the same rule as ``classify_change``)."""
-    if sub["basis"] == "no-linked-pr":
-        return COMPLEX if sub["flag_labels"] else None
-    return structural_word(sub["entry_count"], bool(sub["flag_labels"]))
+sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.classify_paths")
diff --git a/.dev/estimation/tools/table.py b/.dev/estimation/tools/table.py
index 2ad87535f..a2bd0fdcc 100644
--- a/.dev/estimation/tools/table.py
+++ b/.dev/estimation/tools/table.py
@@ -1,395 +1,14 @@
-"""Write ``table.json`` and ``table-report.md`` into a snapshot folder from its ``dataset.jsonl``.
+"""Stub: the module moved to ``superclaude.cli.estimate.table``.
 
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
-``FAMILIES`` lists the class-key families: ``evidence_only`` (issue type plus the recorded complexity word) and
-``draft_registry`` (issue type plus the structural word ``complex`` or ``not-complex`` that ``classify_paths.py`` wrote
-into each record's ``subsystems``; a claim with no linked merged pull request and no flag label is class ``no-paths``).
-A family with an ``applies`` test is skipped for a snapshot whose records lack ``subsystems``. Every table and report
-section loops over the families.
-
-The output holds no issue number, no record key and no run timestamp, and is byte-stable: rows and keys are in a
-fixed order and Decimals print as plain numbers (``build_dataset.dumps``).
+``tools.table`` is the same module object, so ``from tools import table`` keeps
+working for the tools and tests that stay in this folder. Run as a script
+(``uv run python .dev/estimation/tools/table.py``) it still runs the module's main.
 """
-from __future__ import annotations
-
-import json
+import importlib
+import runpy
 import sys
-from decimal import ROUND_HALF_UP, Decimal
-from pathlib import Path
-
-try:
-    from tools import active_time, build_dataset, classify_paths, records
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import active_time, build_dataset, classify_paths, records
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
-NO_PATHS = "no-paths"  # a claim with no linked merged pull request and no flag label has no structural word
-
-
-def structural_class(r):
-    """Issue type plus the structural word of the stored ``subsystems`` value, recomputed by classify_paths.
-
-    A mismatch with the stored word means the record was not written by the classifier and stops the table.
-    """
-    sub = r["subsystems"]
-    word = classify_paths.structural_of(sub)
-    if word != sub["structural"]:
-        raise TableError(f"{r['record_key']}: stored structural word {sub['structural']!r} differs from the rule ({word!r})")
-    return (r["issue_type"], word or NO_PATHS)
-
-
-FAMILIES = (
-    {"name": "evidence_only", "words": ("simple", "medium", "complex"),
-     "class_of": lambda r: (r["issue_type"], r["claim_complexity"])},
-    # Task 11: issue type plus complex or not complex; it applies only to a snapshot whose records all carry ``subsystems``.
-    {"name": "draft_registry", "words": (classify_paths.NOT_COMPLEX, classify_paths.COMPLEX), "class_of": structural_class,
-     "applies": lambda recs: bool(recs) and all(r.get("subsystems") for r in recs)},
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
-        if "applies" in family and not family["applies"](recs):
-            continue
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
-    root = folder.resolve().parents[1]
-    policy, policy_sha, _ = build_dataset.check_policy(root)
-    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
-    if manifest["policy_sha256"] != policy_sha or manifest["snapshot_id"] != folder.name:
-        raise TableError(f"{folder}: the manifest does not match policy.json or the folder name")
-    if manifest.get("registry_sha256") and manifest["registry_sha256"] != build_dataset.file_hash(root / "subsystems.json"):
-        raise TableError(f"{folder}: subsystems.json differs from the registry the snapshot was built with")
-    table = build_table(load(folder / "dataset.jsonl"), policy, manifest, families)
-    (folder / "table.json").write_text(build_dataset.dumps(table) + "\n", encoding="utf-8")
-    (folder / "table-report.md").write_text(render(table), encoding="utf-8")
-    return table
-
 
 if __name__ == "__main__":
-    if len(sys.argv) != 2:
-        sys.exit("usage: table.py <snapshot folder>")
-    result = run(sys.argv[1])
-    print(f"table of snapshot {result['snapshot_id']}: {result['counts']['records']} records, "
-          f"{result['counts']['active_authoritative']} with authoritative active hours")
+    runpy.run_module("superclaude.cli.estimate.table", run_name="__main__")
+else:
+    sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.table")
diff --git a/.dev/estimation/tools/test_build_dataset.py b/.dev/estimation/tools/test_build_dataset.py
index 59ac0a574..cf10589cf 100644
--- a/.dev/estimation/tools/test_build_dataset.py
+++ b/.dev/estimation/tools/test_build_dataset.py
@@ -299,7 +299,7 @@ def test_a_manifest_names_its_input_snapshot_only_for_a_rebuild(tmp_path):
 def test_the_rebuild_makes_a_new_snapshot_identifier_and_keeps_the_first_snapshot_untouched(tmp_path):
     from tools import rebuild
     from tools import table as tb
-    from tools.test_classify_paths import first_snapshot
+    from tests.estimate.test_classify_paths import first_snapshot
     root, first = first_snapshot(tmp_path)
     before = {side: tree_bytes(root / side / first) for side in ("dataset",)}
     first_manifest = json.loads((root / "dataset" / first / "manifest.json").read_text())
@@ -324,7 +324,7 @@ def test_the_rebuild_makes_a_new_snapshot_identifier_and_keeps_the_first_snapsho
 def test_the_rebuild_table_has_the_registry_rows_with_n_and_two_builds_are_byte_identical(tmp_path):
     from tools import rebuild
     from tools import table as tb
-    from tools.test_classify_paths import first_snapshot
+    from tests.estimate.test_classify_paths import first_snapshot
     root, first = first_snapshot(tmp_path)
     new = rebuild.rebuild(first, root, summary_dir=None)
     folder = root / "dataset" / new
@@ -342,7 +342,7 @@ def test_the_rebuild_table_has_the_registry_rows_with_n_and_two_builds_are_byte_
 
 def test_the_population_guard_of_the_rebuild_reads_the_list_from_the_first_snapshot(tmp_path):
     from tools import rebuild
-    from tools.test_classify_paths import first_snapshot
+    from tests.estimate.test_classify_paths import first_snapshot
     root, first = first_snapshot(tmp_path)
     rebuild.rebuild(first, root, summary_dir=None)  # the list sits in dataset/<first>/survey.json: no missing-list error
     other_root, other_first = first_snapshot(tmp_path / "again")
@@ -358,7 +358,7 @@ def test_the_population_guard_of_the_rebuild_reads_the_list_from_the_first_snaps
 
 def test_the_rebuild_refuses_a_stale_pending_folder_an_unfinished_snapshot_and_a_bad_registry(tmp_path):
     from tools import classify_paths, rebuild
-    from tools.test_classify_paths import first_snapshot
+    from tests.estimate.test_classify_paths import first_snapshot
     root, first = first_snapshot(tmp_path)
     (root / "dataset" / "pending").mkdir()
     with pytest.raises(rebuild.RebuildError, match="pending"):
@@ -375,7 +375,7 @@ def test_the_rebuild_refuses_a_stale_pending_folder_an_unfinished_snapshot_and_a
 
 def test_a_changed_registry_gives_another_identifier_than_the_first_snapshot_and_than_another_registry(tmp_path):
     from tools import rebuild
-    from tools.test_classify_paths import first_snapshot
+    from tests.estimate.test_classify_paths import first_snapshot
     root, first = first_snapshot(tmp_path)
     one = rebuild.rebuild(first, root, summary_dir=None)
     registry = json.loads((root / "subsystems.json").read_text())
diff --git a/.dev/estimation/tools/test_classify_paths.py b/.dev/estimation/tools/test_classify_paths.py
index 2e832d3c6..5dd73ba4a 100644
--- a/.dev/estimation/tools/test_classify_paths.py
+++ b/.dev/estimation/tools/test_classify_paths.py
@@ -1,356 +1,12 @@
-import copy
 import json
-import re
-import shutil
-import subprocess
 from decimal import Decimal
-from pathlib import Path
 
 import pytest
 
+from tests.estimate.test_classify_paths import SAMPLE, first_snapshot
 from tools import build_dataset as bd
-from tools import classify_paths as cp
 from tools import per_claim, rebuild, records, visibility
 from tools import table as tb
-from tests.estimate.test_records import claim, issue, make_raw, pr
-
-ESTIMATION = Path(__file__).resolve().parents[1]
-REGISTRY_FILE = ESTIMATION / "subsystems.json"
-POLICY_SRC = ESTIMATION / "policy.json"
-PLAIN = {"id": 12, "created_at": "2026-01-01T01:00:00Z", "updated_at": "2026-01-01T01:00:00Z", "body": "hello",
-         "user": {"type": "User"}}
-
-SAMPLE = {
-    "draft_notice": "DRAFT proposal for Clay to review; the granularity of the registry decides routes.",
-    "repository": "IronbellyOrg/IronClaude",
-    "ignore": [".dev/", ".claude/"],
-    "entries": [
-        {"name": "skills", "capability": "skill packages", "boundary": "one SKILL.md each",
-         "prefixes": ["src/superclaude/skills/", "plugins/superclaude/skills/", "tests/skills/"]},
-        {"name": "issue", "capability": "issue claims", "boundary": "the claim marker",
-         "prefixes": ["src/superclaude/cli/issue_pipeline/"]},
-        {"name": "cli", "capability": "the command line", "boundary": "the cli groups", "prefixes": ["src/superclaude/cli/"]},
-        {"name": "docs", "capability": "documents", "boundary": "prose under docs/", "prefixes": ["docs/"]},
-    ],
-    "restates": [{"prefix": "docs/user-guide/commands.md", "sources": ["src/superclaude/skills/"], "entry": "docs"}],
-}
-
-
-def registry(**over):
-    data = copy.deepcopy(SAMPLE)
-    data.update(over)
-    return cp.Registry(data)
-
-
-REG = registry()
-
-
-# ---- the classifier rules ----
-
-def test_one_folder_under_one_entry_counts_one():
-    out = cp.classify(["src/superclaude/cli/a.py", "src/superclaude/cli/deep/b.py", "src/superclaude/cli/a.py"], REG)
-    assert out["entries"] == ["cli"] and out["entry_count"] == 1
-
-
-def test_a_source_its_test_its_sync_copy_and_its_plugin_mirror_count_one():
-    paths = ["src/superclaude/skills/x/SKILL.md", "tests/skills/test_x.py", ".claude/skills/x/SKILL.md",
-             "plugins/superclaude/skills/x/SKILL.md"]
-    out = cp.classify(paths, REG)
-    assert out["entries"] == ["skills"] and out["entry_count"] == 1
-    assert out["ignored"] == [".claude/skills/x/SKILL.md"] and len(out["mapped"]) == 3
-
-
-def test_two_entries_in_one_folder_count_two_and_the_longest_prefix_wins():
-    out = cp.classify(["src/superclaude/cli/issue_pipeline/a.py", "src/superclaude/cli/doctor.py"], REG)
-    assert out["entries"] == ["cli", "issue"] and out["entry_count"] == 2
-    assert REG.bucket("src/superclaude/cli/issue_pipeline/a.py")[1] == "issue"
-    assert REG.bucket("src/superclaude/cli/issue_watch/a.py")[1] == "cli"
-
-
-def test_an_unmatched_path_is_listed_as_unmapped_with_its_top_folder():
-    out = cp.classify(["scripts/x.py", "scripts/deep/y.py", "repro/z.py", "setup.cfg"], REG)
-    assert out["unmapped"] == ["scripts/x.py", "scripts/deep/y.py", "repro/z.py", "setup.cfg"]
-    assert out["unmapped_labels"] == ["unmapped:.", "unmapped:repro", "unmapped:scripts"]
-    assert out["entry_count"] == 0
-
-
-def test_the_ignore_list_is_applied_first():
-    assert REG.bucket(".dev/tasks/to-do/x.md")[0] == cp.IGNORED and REG.bucket(".claude/skills/a")[0] == cp.IGNORED
-    assert cp.classify([".dev/a", ".claude/b"], REG)["entry_count"] == 0
-    with pytest.raises(cp.RegistryError, match="ignored folder"):  # a prefix under an ignored folder could never match
-        registry(entries=[{**SAMPLE["entries"][0], "prefixes": [".dev/estimation/"]}])
-
-
-def test_a_restates_path_counts_zero_with_a_listed_source_and_one_without():
-    doc, source = "docs/user-guide/commands.md", "src/superclaude/skills/a/SKILL.md"
-    with_source = cp.classify([doc, source], REG)
-    assert with_source["entries"] == ["skills"] and with_source["restates"] == [{"path": doc, "entry": "docs", "counts": 0}]
-    alone = cp.classify([doc], REG)
-    assert alone["entries"] == ["docs"] and alone["restates"][0]["counts"] == 1
-    other = cp.classify([doc, "src/superclaude/cli/a.py"], REG)  # a source that is not listed does not count
-    assert other["entries"] == ["cli", "docs"]
-    assert cp.classify(["docs/other.md"], REG)["entries"] == ["docs"]  # a plain path of the same entry is not restates
-
-
-def test_the_restates_source_is_looked_up_in_the_whole_change_not_one_pull_request():
-    prs = [{"number": 1, "paths": ["docs/user-guide/commands.md"]}, {"number": 2, "paths": ["src/superclaude/skills/a.md"]}]
-    out = cp.classify_change(prs, REG)
-    assert out["entries"] == ["skills"]
-    assert out["prs"][0]["mapped"] == 1  # the restating path is still mapped in its own pull request
-
-
-@pytest.mark.parametrize("field", ["name", "capability", "boundary", "prefixes"])
-@pytest.mark.parametrize("empty", ["", "  ", None, []])
-def test_an_entry_with_an_empty_name_capability_boundary_or_prefix_list_fails_validation(field, empty):
-    data = copy.deepcopy(SAMPLE)
-    data["entries"][1][field] = empty
-    with pytest.raises(cp.RegistryError, match=field if field != "prefixes" else "prefix list"):
-        cp.Registry(data)
-
-
-def test_other_registry_defects_fail_validation():
-    for change, message in (
-        ({"draft_notice": ""}, "draft_notice"),
-        ({"ignore": [".dev/"]}, "ignore"),
-        ({"entries": []}, "no entries"),
-        ({"restates": [{"prefix": "docs/a.md", "sources": ["src/"], "entry": "nope"}]}, "unknown entry"),
-        ({"restates": [{"prefix": "docs/a.md", "sources": [], "entry": "docs"}]}, "sources"),
-        ({"restates": [{"prefix": "docs/", "sources": ["src/"], "entry": "docs"}]}, "held by both"),
-    ):
-        with pytest.raises(cp.RegistryError, match=message):
-            registry(**change)
-    twin = copy.deepcopy(SAMPLE["entries"][0])
-    with pytest.raises(cp.RegistryError, match="held by both"):
-        registry(entries=[*SAMPLE["entries"], {**twin, "name": "twin"}])
-    with pytest.raises(cp.RegistryError, match="not unique"):
-        registry(entries=[*SAMPLE["entries"], {**twin, "prefixes": ["other/"]}])
-
-
-def test_a_record_with_the_label_security_is_complex_with_one_entry():
-    prs = [{"number": 1, "paths": ["src/superclaude/cli/a.py"], "files_truncated": False}]
-    plain = cp.classify_change(prs, REG, ["enhancement"])
-    assert plain["entry_count"] == 1 and plain["structural"] == "not-complex" and plain["flag_labels"] == []
-    flagged = cp.classify_change(prs, REG, ["Security"])  # case does not matter
-    assert flagged["entry_count"] == 1 and flagged["structural"] == "complex" and flagged["flag_labels"] == ["security"]
-    assert cp.classify_change(prs, REG, ["data-migration"])["structural"] == "complex"
-    assert cp.classify_change(prs, REG, [])["structural"] == "not-complex"  # neither label: not flagged
-
-
-def test_the_structural_word_is_complex_from_two_entries():
-    one = [{"number": 1, "paths": ["src/superclaude/cli/a.py"]}]
-    two = [{"number": 1, "paths": ["src/superclaude/cli/a.py", "docs/a.md"]}]
-    assert [cp.classify_change(p, REG)["structural"] for p in (one, two)] == ["not-complex", "complex"]
-    assert cp.structural_word(2, False) == "complex" and cp.structural_word(0, False) == "not-complex"
-    assert cp.structural_word(0, True) == "complex"
-
-
-def test_a_claim_without_a_pull_request_has_no_structural_word_unless_flagged():
-    none = cp.classify_change([], REG)
-    assert none["basis"] == "no-linked-pr" and none["structural"] is None and none["entry_count"] == 0
-    assert cp.classify_change([], REG, ["security"])["structural"] == "complex"
-    assert cp.structural_of(none) is None and cp.structural_of(cp.classify_change([], REG, ["security"])) == "complex"
-
-
-# ---- accounting ----
-
-def test_three_accounting_outputs_total_the_acquired_paths():
-    paths = ["src/superclaude/cli/a.py", ".dev/x.md", "scripts/y.py", "docs/z.md"]
-    out = cp.classify(paths, REG)
-    acc = cp.accounting(out, paths)
-    assert (acc["acquired"], acc["mapped"], acc["ignored"], acc["unmapped"], acc["ok"]) == (4, 2, 1, 1, True)
-    assert cp.check_accounting(out, paths)["ok"]
-
-
-def test_removing_one_path_from_the_three_outputs_after_classification_fails_the_check():
-    paths = ["src/superclaude/cli/a.py", ".dev/x.md", "scripts/y.py"]
-    for bucket in ("mapped", "ignored", "unmapped"):
-        out = cp.classify(paths, REG)
-        out[bucket] = out[bucket][1:]  # the path is now in no output
-        assert not cp.accounting(out, paths)["ok"]
-        with pytest.raises(cp.AccountingError, match="differ"):
-            cp.check_accounting(out, paths)
-    swapped = cp.classify(paths, REG)  # the same count with a different path is also a failure
-    swapped["ignored"] = [".dev/other.md"]
-    assert not cp.accounting(swapped, paths)["ok"]
-
-
-def test_a_truncated_pull_request_is_counted_separately_and_never_passes():
-    prs = [{"number": 1, "paths": ["a.py", "b.py"], "files_truncated": True},
-           {"number": 2, "paths": ["src/superclaude/cli/a.py"], "files_truncated": False}]
-    out = cp.classify_change(prs, REG)
-    assert [p["check"] for p in out["prs"]] == [cp.TRUNCATED, cp.PASS]
-    assert out["basis"] == "files-truncated" and out["prs"][0]["files_truncated"] is True
-    assert out["prs"][0]["mapped"] + out["prs"][0]["ignored"] + out["prs"][0]["unmapped"] == out["prs"][0]["acquired"]
-    assert cp.PASS not in [p["check"] for p in out["prs"] if p["files_truncated"]]
-
-
-def test_per_pull_request_counts_add_up_in_a_change_with_two_pull_requests():
-    prs = [{"number": 1, "paths": ["src/superclaude/cli/a.py", ".dev/x"]}, {"number": 2, "paths": ["docs/a.md", "zz/y"]}]
-    out = cp.classify_change(prs, REG)
-    assert out["paths"] == {"acquired": 4, "mapped": 2, "ignored": 1, "unmapped": 1}
-    assert [(p["acquired"], p["mapped"], p["ignored"], p["unmapped"], p["check"]) for p in out["prs"]] == [
-        (2, 1, 1, 0, "pass"), (2, 1, 0, 1, "pass")]
-    assert out["unmapped_labels"] == ["unmapped:zz"]
-
-
-# ---- the draft registry file ----
-
-def test_the_draft_registry_validates_and_carries_the_proposal_header():
-    reg = cp.load_registry(REGISTRY_FILE)
-    notice = reg.data["draft_notice"]
-    assert "proposal" in notice.lower() and "Clay reviews" in notice and "granularity of the registry decides routes" in notice
-    assert reg.data["repository"] == "IronbellyOrg/IronClaude" and reg.data["ignore"] == [".dev/", ".claude/"]
-    assert len(reg.names) == len(set(reg.names)) >= 10
-    for entry in reg.data["entries"]:
-        assert all(entry[f].strip() for f in cp.ENTRY_FIELDS) and entry["prefixes"]
-    assert all(link["sources"] and link["entry"] in reg.names for link in reg.data["restates"])
-
-
-def test_the_draft_registry_chooses_no_complexity_cutoff_band_or_floor():
-    def keys(node):
-        if isinstance(node, dict):
-            for k, v in node.items():
-                yield k
-                yield from keys(v)
-        elif isinstance(node, list):
-            for v in node:
-                yield from keys(v)
-
-    banned = re.compile(r"cutoff|band|floor|threshold|hours|limit", re.I)
-    assert not [k for k in keys(json.loads(REGISTRY_FILE.read_text())) if banned.search(k)]
-    text = REGISTRY_FILE.read_text()
-    assert text.endswith("}\n") and not text.endswith("\n\n") and not any(ln != ln.rstrip() for ln in text.splitlines())
-
-
-def test_the_draft_registry_maps_the_layout_it_describes():
-    reg = cp.load_registry(REGISTRY_FILE)
-    got = {p: reg.bucket(p) for p in (
-        "src/superclaude/skills/sc-issue-protocol/SKILL.md", "tests/skills/test_issue_protocol.py",
-        "plugins/superclaude/skills/sc-workflow-protocol/SKILL.md", ".claude/skills/sc-issue-protocol/SKILL.md",
-        ".dev/tasks/to-do/x.md", "src/superclaude/cli/issue_watch/a.py", "docs/user-guide/commands.md", "CHANGELOG.md")}
-    assert got["src/superclaude/skills/sc-issue-protocol/SKILL.md"][1] == got["tests/skills/test_issue_protocol.py"][1] == "issue-claims"
-    assert got["plugins/superclaude/skills/sc-workflow-protocol/SKILL.md"][1] == "workflow-and-implementation"
-    assert got[".claude/skills/sc-issue-protocol/SKILL.md"][0] == cp.IGNORED and got[".dev/tasks/to-do/x.md"][0] == cp.IGNORED
-    assert got["src/superclaude/cli/issue_watch/a.py"][1] == "issue-watcher"
-    assert got["docs/user-guide/commands.md"][2] is not None and got["CHANGELOG.md"][2] is not None  # restates links
-    everything = cp.classify(["src/superclaude/skills/sc-issue-protocol/SKILL.md", "tests/skills/test_issue_protocol.py",
-                              ".claude/skills/sc-issue-protocol/SKILL.md"], reg)
-    assert everything["entries"] == ["issue-claims"]  # a source, its test and its sync copy count one
-
-
-# ---- dataset-wide accounting ----
-
-def dataset_problems(records, reg):
-    """Every way a record's pull requests break the accounting; also the pass, fail and truncated counts."""
-    problems, tally = [], {cp.PASS: 0, cp.FAIL: 0, cp.TRUNCATED: 0}
-    for rec in records:
-        every = [p for pr_ in rec["merged_prs"] for p in pr_["changed_paths"]]
-        stored = {p["number"]: p for p in rec["subsystems"]["prs"]}
-        for pr_ in rec["merged_prs"]:
-            paths = pr_["changed_paths"]
-            out = cp.classify(paths, reg, every)
-            held = out["mapped"] + out["ignored"] + out["unmapped"]
-            for path in set(paths) - set(held):
-                problems.append(f"{rec['record_key']}: {path} is neither mapped, ignored nor unmapped")
-            acc = cp.accounting(out, paths)
-            truncated = stored[pr_["number"]]["files_truncated"]
-            status = cp.TRUNCATED if truncated else cp.PASS if acc["ok"] else cp.FAIL
-            tally[status] += 1
-            if not acc["ok"]:
-                problems.append(f"{rec['record_key']}#{pr_['number']}: {acc}")
-            if stored[pr_["number"]]["check"] != status:
-                problems.append(f"{rec['record_key']}#{pr_['number']}: stored check {stored[pr_['number']]['check']} != {status}")
-    return problems, tally
-
-
-def synthetic_records():
-    def rec(key, prs, truncated=()):
-        classified = cp.classify_change([{"number": n, "paths": p, "files_truncated": n in truncated} for n, p in prs], REG)
-        return {"record_key": key, "merged_prs": [{"number": n, "changed_paths": p} for n, p in prs], "subsystems": classified}
-
-    return [rec("a#1", [(1, ["src/superclaude/cli/a.py", ".dev/x", "zz/y"]), (2, ["docs/a.md"])]),
-            rec("a#2", [(3, ["src/superclaude/skills/a", "docs/user-guide/commands.md"])], truncated=(3,))]
-
-
-def test_the_dataset_wide_check_passes_on_a_consistent_dataset_and_counts_truncated_apart():
-    problems, tally = dataset_problems(synthetic_records(), REG)
-    assert problems == [] and tally == {cp.PASS: 2, cp.FAIL: 0, cp.TRUNCATED: 1}
-
-
-def test_the_dataset_wide_check_fails_when_a_path_is_in_no_accounting_output(monkeypatch):
-    recs = synthetic_records()
-    assert dataset_problems(recs, REG)[0] == []
-    original = cp.classify
-
-    def drop_one(paths, reg, change_paths=None):
-        out = original(paths, reg, change_paths)
-        for bucket in ("mapped", "ignored", "unmapped"):
-            if out[bucket]:
-                out[bucket] = out[bucket][1:]  # one path removed from the three outputs after classification
-                break
-        return out
-
-    monkeypatch.setattr(cp, "classify", drop_one)
-    problems, tally = dataset_problems(recs, REG)
-    assert problems and tally[cp.FAIL] >= 1
-    assert any("neither mapped, ignored nor unmapped" in p for p in problems)
-    monkeypatch.undo()
-    assert dataset_problems(recs, REG)[0] == []  # the check passes again once the removal is gone
-
-
-def live_snapshot():
-    """The newest committed snapshot built with the current subsystems.json, or None."""
-    if not REGISTRY_FILE.is_file():
-        return None
-    digest = bd.file_hash(REGISTRY_FILE)
-    for manifest in sorted((ESTIMATION / "dataset").glob("*/manifest.json")):
-        data = json.loads(manifest.read_text())
-        if data.get("registry_sha256") == digest and (manifest.parent / "dataset.jsonl").is_file():
-            return manifest.parent, data
-    return None
-
-
-def test_live_dataset_every_path_is_mapped_ignored_or_unmapped_and_the_outputs_add_up():
-    found = live_snapshot()
-    if found is None:
-        pytest.skip("no snapshot built with the current subsystems.json is committed")
-    folder, manifest = found
-    reg = cp.load_registry(REGISTRY_FILE)
-    recs = tb.load(folder / "dataset.jsonl")
-    assert recs and all(r["subsystems"] for r in recs)
-    problems, tally = dataset_problems(recs, reg)
-    assert problems == []
-    assert tally[cp.FAIL] == 0 and tally[cp.PASS] + tally[cp.TRUNCATED] == sum(len(r["merged_prs"]) for r in recs)
-    for r in recs:  # the stored value is what the classifier gives today
-        prs = [{"number": p["number"], "paths": p["changed_paths"],
-                "files_truncated": next(s for s in r["subsystems"]["prs"] if s["number"] == p["number"])["files_truncated"]}
-               for p in r["merged_prs"]]
-        assert r["subsystems"] == cp.classify_change(prs, reg, r["subsystems"]["flag_labels"]), r["record_key"]
-    # the removal check on the real data: dropping one path from one pull request's outputs makes the check fail
-    victim = next(p for r in recs for p in r["merged_prs"] if p["changed_paths"])
-    out = cp.classify(victim["changed_paths"], reg)
-    for bucket in ("mapped", "ignored", "unmapped"):
-        if out[bucket]:
-            out[bucket] = out[bucket][:-1]
-            break
-    assert not cp.accounting(out, victim["changed_paths"])["ok"]
-
-
-# ---- helpers that build a small snapshot with the registry ----
-
-def first_snapshot(tmp_path, files=("src/superclaude/skills/a.md", "docs/a.md", "a.py"), labels=(), listed=(1,)):
-    issues = [issue(1), issue(2)]
-    issues[0]["labels"] = [{"name": n} for n in labels]
-    make_raw(tmp_path, issues, comments={1: [claim(11)], 2: [PLAIN]}, pulls=[pr(10, ref="issue-1")], files={10: list(files)})
-    root = tmp_path / "estimation"
-    shutil.copy(POLICY_SRC, root / "policy.json")
-    (root / "policy-hash.txt").write_text(f"{bd.sha256_bytes((root / 'policy.json').read_bytes())} initial freeze\n")
-    survey = {"in_scope": ["IronbellyOrg/IronClaude"], "read_time": "2026-11-30T12:00:00Z", "repositories": [
-        {"repository": "IronbellyOrg/IronClaude", "visibility": "public", "claim_issue_numbers": list(listed)}]}
-    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
-    (root / "subsystems.json").write_text(json.dumps(SAMPLE, indent=2) + "\n")
-    bd.run(root, summary_dir=None)
-    return root, bd.finalize(root)
 
 
 def skill_dir(tmp_path):
@@ -418,31 +74,6 @@ def test_the_committed_file_holds_no_per_claim_row_of_a_non_public_repository_an
         visibility.write_record(visibility.NON_PUBLIC, root / "evidence" / "x.md", "x", root)
 
 
-def test_the_local_per_claim_file_is_ignored_by_git():
-    probe = ESTIMATION / "local" / "evidence" / "registry-per-claim-local.md"
-    try:
-        done = subprocess.run(["git", "check-ignore", "-q", str(probe)], capture_output=True, cwd=ESTIMATION)
-    except OSError:
-        pytest.skip("git is not available")
-    assert done.returncode == 0
-
-
-def test_the_live_committed_per_claim_file_names_no_non_public_claim():
-    committed = ESTIMATION / "evidence" / "registry-per-claim.md"
-    found = live_snapshot()
-    if not committed.is_file() or found is None:
-        pytest.skip("no committed per-claim file for a snapshot built with the current registry")
-    manifest = found[1]
-    text = committed.read_text()
-    assert f"snapshot {manifest['snapshot_id']}" in text
-    for repo in (r["repository"] for r in manifest["repositories"] if r["visibility"] != "public"):
-        assert f"{repo.lower()}#" not in text.lower(), repo  # no claim key of a non-public repository
-        assert f"github.com/{repo}/issues" not in text
-    assert text.endswith("\n") and not text.endswith("\n\n") and not any(ln != ln.rstrip() for ln in text.splitlines())
-    assert "DIFFERS" in text or "n 0 of" in text  # a difference is flagged, never hidden
-    assert len(text.encode()) < 1000 * 1024
-
-
 def test_the_per_claim_writer_refuses_a_snapshot_built_with_another_registry(tmp_path):
     root, first = first_snapshot(tmp_path)
     sid = rebuild.rebuild(first, root, summary_dir=None)
diff --git a/.dev/estimation/tools/test_table.py b/.dev/estimation/tools/test_table.py
deleted file mode 100644
index eb05eed81..000000000
--- a/.dev/estimation/tools/test_table.py
+++ /dev/null
@@ -1,440 +0,0 @@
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
-
-
-# ---- Task 11: the draft_registry family (issue type plus complex or not complex) ----
-
-def sub(entries, flags=(), basis="paths"):
-    from tools import classify_paths as cp
-    word = cp.COMPLEX if flags and basis == "no-linked-pr" else None if basis == "no-linked-pr" else cp.structural_word(entries, bool(flags))
-    return {"basis": basis, "entry_count": entries, "flag_labels": list(flags), "structural": word}
-
-
-def with_subsystems(recs, plan):
-    """``plan`` gives the (entry count, flags, basis) of each record in order; a record keeps all else."""
-    return [{**r, "subsystems": sub(n, f, b)} for r, (n, f, b) in zip(recs, plan)]
-
-
-def registry_population():
-    recs = population()
-    plan = [(1, (), "paths")] * 3 + [(2, (), "paths")] * 2 + [(3, (), "paths")] * 5 + [(1, (), "paths"), (0, (), "no-linked-pr"), (1, ("security",), "paths")]
-    return with_subsystems(recs, plan)
-
-
-def test_the_registry_family_is_added_only_when_every_record_carries_subsystems(tmp_path):
-    _, plain = built(tmp_path)
-    assert [f["name"] for f in plain["families"]] == ["evidence_only"]  # the first snapshot has no subsystems
-    _, table = built(tmp_path / "again", registry_population())
-    assert [f["name"] for f in table["families"]] == ["evidence_only", "draft_registry"]
-    assert table["families"][1]["class_key"] == POLICY["class_keys"]["draft_registry"]
-    mixed = registry_population()
-    mixed[0]["subsystems"] = None
-    _, table = built(tmp_path / "mixed", mixed)
-    assert [f["name"] for f in table["families"]] == ["evidence_only"]
-
-
-def test_the_registry_rows_hold_n_and_the_same_figures_as_the_other_family(tmp_path):
-    folder, table = built(tmp_path, registry_population())
-    by = classes(table, 1)
-    assert set(by) == {("Feature", "not-complex"), ("Feature", "complex"), ("Bug", "not-complex"), (None, "no-paths")}
-    simple = by[("Feature", "not-complex")]  # records 1 to 3 (merge 1, 2, 3) have one entry
-    assert simple["n_records"] == 3 and simple["elapsed_merge_hours"] == {
-        "n": 3, "min": dec(1), "p25": dec(1), "p50": dec(2), "p75": dec(2), "max": dec(3)}
-    assert at_idle(simple, 900)["active_hours"]["n"] == 3 and at_idle(simple, 900)["overhead_share"]["p50"] == dec("0.4")
-    assert at_idle(by[("Feature", "complex")], 900)["downtime_hours"]["n"] > 0
-    text = (folder / "table-report.md").read_text()
-    assert text.count("### issue type plus complex or not complex") == 4  # one per section
-    assert not re.search(r"#\d", (folder / "table.json").read_text()) and "record_key" not in (folder / "table.json").read_text()
-
-
-def test_a_claim_with_no_pull_request_and_no_flag_is_its_own_class_and_a_flag_alone_is_complex(tmp_path):
-    _, table = built(tmp_path, registry_population())
-    by = classes(table, 1)
-    assert by[(None, "no-paths")]["n_records"] == 1  # record 12: no linked pull request, no flag
-    assert by[("Feature", "complex")]["n_records"] == 8  # records 4 to 10 by two or more entries, record 13 by the flag alone
-    ratios = {(r["issue_type"], r["complexity"]) for r in table["families"][1]["ratios"]}
-    assert (None, "no-paths") not in ratios and ("Feature", "complex") in ratios  # the extra class takes no ratio
-    flagged = registry_population()
-    flagged[11]["subsystems"] = sub(0, ("security",), "no-linked-pr")  # a flag alone is complex even with no pull request
-    _, table = built(tmp_path / "other", flagged)
-    assert classes(table, 1)[(None, "complex")]["n_records"] == 1 and (None, "no-paths") not in classes(table, 1)
-
-
-def test_a_stored_structural_word_that_the_rule_does_not_give_stops_the_table(tmp_path):
-    recs = registry_population()
-    recs[0]["subsystems"]["structural"] = "complex"  # one entry and no flag cannot be complex
-    folder = snapshot(tmp_path, recs)
-    with pytest.raises(tb.TableError, match="differs from the rule"):
-        tb.run(folder)
-
-
-def test_the_registry_class_order_puts_not_complex_before_complex_with_a_ratio(tmp_path):
-    _, table = built(tmp_path, registry_population())
-    ratio = next(r for r in table["families"][1]["ratios"] if r["issue_type"] == "Feature" and r["figure"] == "elapsed_merge_hours")
-    assert (ratio["complexity"], ratio["lower_complexity"], ratio["n"], ratio["n_lower"]) == ("complex", "not-complex", 8, 3)
-    assert [c["complexity"] for c in table["families"][1]["classes"] if c["issue_type"] == "Feature"] == ["not-complex", "complex"]
-
-
-def test_the_table_refuses_a_snapshot_whose_registry_file_changed(tmp_path):
-    folder = snapshot(tmp_path, registry_population())
-    root = folder.parents[1]
-    (root / "subsystems.json").write_text("{}\n")
-    manifest = json.loads((folder / "manifest.json").read_text())
-    (folder / "manifest.json").write_text(json.dumps({**manifest, "registry_sha256": "0" * 64}))
-    with pytest.raises(tb.TableError, match="subsystems.json"):
-        tb.run(folder)
-    (folder / "manifest.json").write_text(json.dumps({**manifest, "registry_sha256": bd.file_hash(root / "subsystems.json")}))
-    assert tb.run(folder)["families"][1]["name"] == "draft_registry"
-
-
-def test_two_builds_of_a_registry_table_are_byte_identical(tmp_path):
-    folder, _ = built(tmp_path, registry_population())
-    first = {n: (folder / n).read_bytes() for n in ("table.json", "table-report.md")}
-    for n in first:
-        (folder / n).unlink()
-    tb.run(folder)
-    assert {n: (folder / n).read_bytes() for n in first} == first
diff --git a/.dev/estimation/tools/transcripts.py b/.dev/estimation/tools/transcripts.py
index ed11c96f1..3e95ba68c 100644
--- a/.dev/estimation/tools/transcripts.py
+++ b/.dev/estimation/tools/transcripts.py
@@ -1,171 +1,14 @@
-"""Read session transcripts for timestamps only and turn them into per-issue intervals.
+"""Stub: the module moved to ``superclaude.cli.estimate.transcripts``.
 
-Run from the repository root: ``uv run python .dev/estimation/tools/transcripts.py``.
-
-Privacy: a transcript line is parsed, but only its ``timestamp``, ``sessionId``, ``cwd``, ``gitBranch`` and ``type``
-values are ever kept. No message text is stored or written. Output goes under ``.dev/estimation/local/`` only,
-because transcripts are private to this host.
-
-Events: the intervals run between consecutive *conversation* events, lines of type ``user`` or ``assistant``. Other
-line types (system turn markers, attachments, queue records, mode records) are bookkeeping written around the
-conversation; counting them would put a ``system`` line between almost every assistant line and the user line that
-answers it and hide every human reply wait (long gaps in the data: 1339 ``system``-to-``user`` and 229
-``assistant``-to-``user`` out of 4421 over 15 minutes).
-
-Attribution: a line belongs to issue N of repository R when a component of its ``cwd`` equals ``issue-<N>`` or
-starts with ``issue-<N>-`` (R is the component before it), else when its ``gitBranch`` ends in ``issue-<N>`` or
-contains ``issue-<N>-`` (R comes from the transcript folder name). A line without ``cwd`` and ``gitBranch`` keeps the
-attribution of the line before it. The repository name must match exactly one in-scope repository; zero or two
-matches are recorded as ``ambiguous`` and not attributed. An interval is kept only when both of its ends carry the
-same attribution.
+``tools.transcripts`` is the same module object, so ``from tools import transcripts`` keeps
+working for the tools and tests that stay in this folder. Run as a script
+(``uv run python .dev/estimation/tools/transcripts.py``) it still runs the module's main.
 """
-from __future__ import annotations
-
-import json
-import re
+import importlib
+import runpy
 import sys
-from pathlib import Path
-
-try:
-    from tools import adapters, build_dataset, visibility
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import adapters, build_dataset, visibility
-
-CONVERSATION_TYPES = ("user", "assistant")
-_CWD_ISSUE = re.compile(r"^issue-(\d+)(?:-.*)?$")
-_BRANCH_ISSUE = re.compile(r"(?:^|[/_-])issue-(\d+)(?:-|$)")
-PROJECTS = Path.home() / ".claude" / "projects"
-
-
-def match_repo(name, repos):
-    """The full ``owner/repo`` whose repository part equals ``name`` exactly, or None for zero or several."""
-    hits = sorted({r for r in repos if r.split("/", 1)[1] == name})
-    return hits[0] if len(hits) == 1 else None
-
-
-def repo_from_folder(folder_name, repos):
-    """Repository named in a transcript folder (the project path with '/' turned into '-'), or None."""
-    names = sorted({r.split("/", 1)[1] for r in repos})
-    found = {n for n in names if re.search(rf"-{re.escape(n)}(?:-|$)", folder_name)}
-    return match_repo(next(iter(found)), repos) if len(found) == 1 else None
-
-
-def attribute(cwd, branch, folder_name, repos):
-    """Return (issue_key or None, ambiguous repository name or None) for one line's cwd and branch."""
-    number = repo_name = None
-    if cwd:
-        parts = [p for p in cwd.split("/") if p]
-        for i, part in enumerate(parts):
-            m = _CWD_ISSUE.match(part)
-            if m:
-                number, repo_name = int(m.group(1)), (parts[i - 1] if i > 0 else None)
-                break
-    if number is None and branch:
-        m = _BRANCH_ISSUE.search(branch)
-        if m:
-            number = int(m.group(1))
-    if number is None:
-        return None, None
-    repo = match_repo(repo_name, repos) if repo_name else None
-    if repo is None and repo_name is None:
-        repo = repo_from_folder(folder_name, repos)
-    if repo is None:
-        return None, repo_name or folder_name
-    return f"{repo}#{number}".lower(), None
-
-
-def read_events(path):
-    """Yield (timestamp, session_id, cwd, branch, type) for each line that has a timestamp; nothing else is kept."""
-    with open(path, encoding="utf-8", errors="replace") as fh:
-        for line in fh:
-            if '"timestamp"' not in line:
-                continue
-            try:
-                row = json.loads(line)
-            except ValueError:
-                continue
-            if not isinstance(row, dict) or not isinstance(row.get("timestamp"), str):
-                continue
-            yield (row["timestamp"], row.get("sessionId"), row.get("cwd"), row.get("gitBranch"), row.get("type"))
-
-
-def transcript_files(projects):
-    """(path, agent_kind, folder name) for each main and each subagent transcript.
-
-    Names that start with a dot are skipped, as a shell glob does: macOS AppleDouble files (``._x.jsonl``) are
-    not transcripts and must not be counted.
-    """
-    projects = Path(projects)
-    for p in sorted(projects.glob("*/*.jsonl")):
-        if not p.name.startswith("."):
-            yield p, "main", p.parent.name
-    for p in sorted(projects.glob("*/*/subagents/*.jsonl")):
-        if not p.name.startswith("."):
-            yield p, "subagent", p.parent.parent.parent.name
-
-
-def scan(projects, repos):
-    """Return (intervals, coverage) for every transcript under ``projects``."""
-    intervals, ambiguous = [], set()
-    oldest, files, sub_files = None, 0, 0
-    sessions = {}  # issue_key -> set of session ids
-    for path, kind, folder in transcript_files(projects):
-        files += 1
-        sub_files += kind == "subagent"
-        cur_cwd = cur_branch = None
-        prev = None  # (timestamp, session, type, issue_key)
-        for ts, session, cwd, branch, typ in read_events(path):
-            if oldest is None or adapters.seconds(ts) < adapters.seconds(oldest):
-                oldest = ts
-            if cwd or branch:
-                cur_cwd, cur_branch = cwd or cur_cwd, branch or cur_branch
-            if typ not in CONVERSATION_TYPES:
-                continue
-            key, amb = attribute(cur_cwd, cur_branch, folder, repos)
-            if amb:
-                ambiguous.add(amb)
-            if prev is not None and key is not None and prev[3] == key and adapters.seconds(ts) > adapters.seconds(prev[0]):
-                intervals.append(adapters.make_interval("transcript", key, prev[0], ts, session, kind, prev[2], typ,
-                                                        prev[1], session))
-            if key is not None:
-                sessions.setdefault(key, set()).add(session)
-            prev = (ts, session, typ, key)
-    per_repo = {}
-    for key, ids in sessions.items():
-        repo = key.split("#")[0]
-        per_repo[repo] = per_repo.get(repo, 0) + len(ids)
-    coverage = {"oldest_transcript_timestamp": oldest, "transcript_files": files - sub_files,
-                "subagent_files": sub_files, "issues_with_attributed_sessions": len(sessions),
-                "attributed_sessions_per_repository": dict(sorted(per_repo.items())),
-                "ambiguous_repository_names": sorted(ambiguous), "intervals": len(intervals)}
-    return intervals, coverage
-
-
-def adapter(context):
-    """Registry entry: ``context`` carries ``projects`` and ``repos``."""
-    return scan(context["projects"], context["repos"])[0]
-
-
-adapters.register("transcript", adapter)
-
-
-def run(root=visibility.ROOT, projects=PROJECTS, survey_path=None):
-    """Scan the transcripts for the in-scope repositories and write the interval and coverage files."""
-    root = Path(root)
-    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
-    repos = json.loads(survey_path.read_text(encoding="utf-8"))["in_scope"]
-    intervals, coverage = scan(projects, repos)
-    intervals.sort(key=lambda i: (i["issue_key"], adapters.seconds(i["start"]), adapters.seconds(i["end"]),
-                                  str(i["session_id"]), i["agent_kind"]))
-    pending = visibility.pending_root(visibility.NON_PUBLIC, root)
-    visibility.write_record(visibility.NON_PUBLIC, pending / "transcript-intervals.jsonl",
-                            build_dataset.jsonl(intervals, adapters.FIELDS), root)
-    visibility.write_record(visibility.NON_PUBLIC, pending / "transcript-coverage.json",
-                            json.dumps(coverage, indent=2, sort_keys=True) + "\n", root)
-    return coverage
-
 
 if __name__ == "__main__":
-    for key, value in run().items():
-        print(f"{key}: {value}")
+    runpy.run_module("superclaude.cli.estimate.transcripts", run_name="__main__")
+else:
+    sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.transcripts")
diff --git a/src/superclaude/cli/estimate/build_dataset.py b/src/superclaude/cli/estimate/build_dataset.py
new file mode 100644
index 000000000..e96d1eace
--- /dev/null
+++ b/src/superclaude/cli/estimate/build_dataset.py
@@ -0,0 +1,317 @@
+"""Build dataset.jsonl, rejects.jsonl and manifest.json from the acquired raw pages (no network).
+
+Run from the repository root: ``uv run python .dev/estimation/tools/build_dataset.py``.
+
+Outputs go to ``dataset/pending/`` (public repositories, committed) and ``local/pending/`` (per-record data of
+non-public repositories, never committed). The builder refuses to run unless ``policy.json`` still matches the
+last line of ``policy-hash.txt``. Tasks 8 and 11 reuse ``run`` (with their own inputs and ``postprocess``) and
+``snapshot_id``; ``snapshot_id`` in the manifest stays null until a task finalizes the snapshot.
+"""
+
+from __future__ import annotations
+
+import hashlib
+import json
+from decimal import Decimal
+from pathlib import Path
+
+from superclaude.cli.estimate import active_time, records, visibility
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
+    lines = [
+        ln for ln in hash_path.read_text(encoding="utf-8").splitlines() if ln.strip()
+    ]
+    if not lines:
+        raise PolicyMismatch(f"{hash_path} holds no line")
+    actual = sha256_bytes(policy_path.read_bytes())
+    if lines[-1].split(" ", 1)[0] != actual:
+        raise PolicyMismatch(
+            f"policy.json (sha256 {actual}) differs from the last line of policy-hash.txt; "
+            "append a line with the reason for the change, then build again"
+        )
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
+    lines = sorted(
+        f"{p.relative_to(folder).as_posix()[: -len('.sha256')]} {p.read_text().strip()}"
+        for p in folder.rglob("*.sha256")
+    )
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
+    parts = [
+        policy_line,
+        *[f"{k}={v}" for k, v in sorted(source_hashes.items())],
+        f"intervals={interval_hash or 'none'}",
+        f"registry={registry_hash or 'none'}",
+    ]
+    return sha256_bytes("\n".join(parts).encode("utf-8"))[:12]
+
+
+def run(
+    root=visibility.ROOT,
+    public_in=None,
+    local_in=None,
+    postprocess=None,
+    summary_dir=".dev/issues",
+    interval_path=None,
+    registry_path=None,
+    input_snapshot=None,
+):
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
+    intervals_by_issue = (
+        active_time.load_intervals(interval_path) if has_intervals else {}
+    )
+    interval_path = interval_path if has_intervals else None
+    public_in = Path(public_in or visibility.pending_root(visibility.PUBLIC, root))
+    local_in = Path(local_in or visibility.pending_root(visibility.NON_PUBLIC, root))
+    survey_path, local_survey = (
+        public_in / "survey.json",
+        local_in / "survey-local.json",
+    )
+    survey = json.loads(survey_path.read_text(encoding="utf-8"))
+    vis_of = {r["repository"]: r["visibility"] for r in survey["repositories"]}
+    per_side = {
+        visibility.PUBLIC: {"records": [], "ledger": []},
+        visibility.NON_PUBLIC: {"records": [], "ledger": []},
+    }
+    repo_rows, source_hashes = [], {"survey.json": file_hash(survey_path)}
+    if local_survey.is_file():
+        source_hashes["survey-local.json"] = file_hash(local_survey)
+    for repo in survey["in_scope"]:
+        vis = vis_of[repo]
+        folder = (
+            (public_in if vis == visibility.PUBLIC else local_in)
+            / "raw"
+            / repo.replace("/", "__")
+        )
+        numbers = records.read_survey_numbers(repo, vis, survey_path, local_survey)
+        out = records.build(
+            repo,
+            folder,
+            numbers,
+            policy,
+            summary_dir=summary_dir if repo == CHECKOUT_REPO else None,
+        )
+        for rec in out["records"]:
+            active_time.apply(
+                rec, intervals_by_issue.get(rec["record_key"], []), policy
+            )
+            if postprocess is not None:
+                postprocess(rec, repo, vis)
+        per_side[vis]["records"] += out["records"]
+        per_side[vis]["ledger"] += out["ledger"]
+        repo_rows.append(
+            {
+                "repository": repo,
+                "visibility": vis,
+                "included": out["report"]["included"],
+                "excluded": out["report"]["excluded"],
+                "claimed_acquired_not_listed": len(
+                    out["report"]["claimed_acquired_not_listed"]
+                ),
+            }
+        )
+        source_hashes[f"raw/{repo}"] = tree_hash(folder)
+        summaries = sorted(
+            f"{s['locator']} {s['content_hash']}"
+            for rec in out["records"]
+            for s in rec["sources"]
+            if s["kind"] == "issue_summary_file"
+        )
+        if summaries:  # the summary files of this checkout that records.build read as a cross-check
+            source_hashes[f"issue-summaries/{repo}"] = sha256_bytes(
+                ("\n".join(summaries) + "\n").encode("utf-8")
+            )
+    included = sum(r["included"] for r in repo_rows)
+    excluded = sum(r["excluded"] for r in repo_rows)
+    if included + excluded == 0:
+        raise records.PopulationGuardError(
+            "the run holds no included and no excluded records"
+        )
+    interval_hash = file_hash(interval_path) if interval_path else None
+    registry_hash = file_hash(registry_path) if registry_path else None
+    queries = {}
+    for name, folder in (("queries.json", public_in), ("queries-local.json", local_in)):
+        if (folder / name).is_file():
+            queries.update(json.loads((folder / name).read_text(encoding="utf-8")))
+    manifest = {
+        "schema_version": records.SCHEMA_VERSION,
+        "snapshot_id": None,
+        "extractor_version": EXTRACTOR_VERSION,
+        "policy_sha256": policy_sha,
+        "policy_line": policy_line,
+        "gap_rule": policy["gap_rule"]["rule"],
+        "idle_thresholds_seconds": policy["idle_thresholds_seconds"]["illustration"],
+        "source_hashes": dict(sorted(source_hashes.items())),
+        "transcript_interval_sha256": interval_hash,
+        "registry_sha256": registry_hash,
+        "raw_data_captured": (survey.get("read_time") or "")[:10] or None,
+        "included": included,
+        "excluded": excluded,
+        "repositories": repo_rows,
+        "queries": {
+            r: q
+            for r, q in sorted(queries.items())
+            if vis_of.get(r) == visibility.PUBLIC
+        },
+    }
+    if input_snapshot:
+        manifest["input_snapshot"] = input_snapshot
+    pending = {
+        visibility.PUBLIC: visibility.pending_root(visibility.PUBLIC, root),
+        visibility.NON_PUBLIC: visibility.pending_root(visibility.NON_PUBLIC, root),
+    }
+    for vis, side in per_side.items():
+        recs = sorted(side["records"], key=lambda r: r["record_key"])
+        records.validate_dataset(recs)
+        ledger = sorted(
+            side["ledger"], key=lambda e: (e["record_key"], e["kind"], e["reason"])
+        )
+        visibility.write_record(
+            vis, pending[vis] / "dataset.jsonl", jsonl(recs, records.FIELDS), root
+        )
+        visibility.write_record(
+            vis,
+            pending[vis] / "rejects.jsonl",
+            jsonl(ledger, ("record_key", "kind", "reason", "detail", "locator")),
+            root,
+        )
+    visibility.write_record(
+        visibility.PUBLIC,
+        pending[visibility.PUBLIC] / "manifest.json",
+        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
+        root,
+    )
+    local_queries = {
+        r: q for r, q in sorted(queries.items()) if vis_of.get(r) != visibility.PUBLIC
+    }
+    visibility.write_record(
+        visibility.NON_PUBLIC,
+        pending[visibility.NON_PUBLIC] / "manifest-local.json",
+        json.dumps({"queries": local_queries}, indent=2, sort_keys=True) + "\n",
+        root,
+    )
+    return manifest
+
+
+def finalize(root=visibility.ROOT):
+    """Compute the snapshot identifier, write it into the manifests and move both pending roots to folders named by it."""
+    root = Path(root)
+    public_pending = visibility.pending_root(visibility.PUBLIC, root)
+    local_pending = visibility.pending_root(visibility.NON_PUBLIC, root)
+    manifest = json.loads(
+        (public_pending / "manifest.json").read_text(encoding="utf-8")
+    )
+    sid = snapshot_id(
+        manifest["policy_line"],
+        manifest["source_hashes"],
+        manifest["transcript_interval_sha256"],
+        manifest["registry_sha256"],
+    )
+    manifest["snapshot_id"] = sid
+    visibility.write_record(
+        visibility.PUBLIC,
+        public_pending / "manifest.json",
+        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
+        root,
+    )
+    local_path = local_pending / "manifest-local.json"
+    if local_path.is_file():
+        local = json.loads(local_path.read_text(encoding="utf-8"))
+        local["snapshot_id"] = sid
+        visibility.write_record(
+            visibility.NON_PUBLIC,
+            local_path,
+            json.dumps(local, indent=2, sort_keys=True) + "\n",
+            root,
+        )
+    visibility.finalize(sid, root)
+    return sid
+
+
+if __name__ == "__main__":
+    interval = (
+        visibility.pending_root(visibility.NON_PUBLIC, visibility.ROOT)
+        / "transcript-intervals.jsonl"
+    )
+    result = run(interval_path=interval)
+    print(
+        f"included {result['included']}, excluded {result['excluded']}; manifest policy {result['policy_sha256'][:12]}"
+    )
+    print(f"snapshot {finalize()}")
diff --git a/src/superclaude/cli/estimate/classify_paths.py b/src/superclaude/cli/estimate/classify_paths.py
new file mode 100644
index 000000000..3428fa559
--- /dev/null
+++ b/src/superclaude/cli/estimate/classify_paths.py
@@ -0,0 +1,280 @@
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
+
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
+        self.rules = [
+            (p, e["name"], None) for e in data["entries"] for p in e["prefixes"]
+        ]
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
+                raise RegistryError(
+                    f"entry {i} ({entry.get('name')!r}) has an empty {field}"
+                )
+        if not _text_list(entry.get("prefixes")):
+            raise RegistryError(
+                f"entry {i} ({entry['name']!r}) has an empty prefix list"
+            )
+        names.append(entry["name"])
+        for prefix in entry["prefixes"]:
+            _claim_prefix(seen, prefix, entry["name"], ignore)
+    if len(set(names)) != len(names):
+        raise RegistryError("entry names are not unique")
+    for i, link in enumerate(data.get("restates", [])):
+        if (
+            not isinstance(link, dict)
+            or not _text(link.get("prefix"))
+            or not _text_list(link.get("sources"))
+        ):
+            raise RegistryError(
+                f"restates link {i} needs a prefix and a non-empty list of sources"
+            )
+        if link.get("entry") not in names:
+            raise RegistryError(
+                f"restates link {i} names an unknown entry {link.get('entry')!r}"
+            )
+        _claim_prefix(seen, link["prefix"], f"restates {link['prefix']}", ignore)
+        if any(s.startswith(tuple(ignore)) for s in link["sources"]):
+            raise RegistryError(f"restates link {i} lists an ignored path as a source")
+    return data
+
+
+def _claim_prefix(seen, prefix, owner, ignore):
+    if prefix.startswith(tuple(ignore)):
+        raise RegistryError(
+            f"prefix {prefix!r} of {owner} lies under an ignored folder"
+        )
+    if prefix in seen:
+        raise RegistryError(
+            f"prefix {prefix!r} is held by both {seen[prefix]} and {owner}"
+        )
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
+                restated.append(
+                    {"path": path, "entry": name, "counts": 1 if counts else 0}
+                )
+                if counts:
+                    entries.add(name)
+    return {
+        "entries": sorted(entries),
+        "entry_count": len(entries),
+        "mapped": mapped,
+        "ignored": ignored,
+        "unmapped": unmapped,
+        "unmapped_labels": sorted(labels),
+        "restates": restated,
+    }
+
+
+def accounting(result, acquired):
+    """The three bucket counts against the acquired paths: ``ok`` needs equal counts and equal path lists."""
+    acquired = list(acquired)
+    held = result["mapped"] + result["ignored"] + result["unmapped"]
+    return {
+        "acquired": len(acquired),
+        "mapped": len(result["mapped"]),
+        "ignored": len(result["ignored"]),
+        "unmapped": len(result["unmapped"]),
+        "ok": len(held) == len(acquired) and sorted(held) == sorted(acquired),
+    }
+
+
+def check_accounting(result, acquired):
+    """Raise AccountingError unless mapped plus ignored plus unmapped equal the acquired paths."""
+    acc = accounting(result, acquired)
+    if not acc["ok"]:
+        raise AccountingError(
+            f"mapped {acc['mapped']} + ignored {acc['ignored']} + unmapped {acc['unmapped']} differ from "
+            f"{acc['acquired']} acquired paths"
+        )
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
+    return sorted(
+        {str(label).strip().lower() for label in labels or []} & set(FLAG_LABELS)
+    )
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
+        rows.append(
+            {
+                "number": pr["number"],
+                "acquired": acc["acquired"],
+                "mapped": acc["mapped"],
+                "ignored": acc["ignored"],
+                "unmapped": acc["unmapped"],
+                "files_truncated": bool(pr.get("files_truncated")),
+                "check": status,
+            }
+        )
+        labels_seen.update(part["unmapped_labels"])
+    if not prs:
+        basis, word = "no-linked-pr", (COMPLEX if flags else None)
+    else:
+        basis = (
+            "files-truncated" if any(r["files_truncated"] for r in rows) else "paths"
+        )
+        word = structural_word(whole["entry_count"], bool(flags))
+    return {
+        "entries": whole["entries"],
+        "entry_count": whole["entry_count"],
+        "flag_labels": flags,
+        "structural": word,
+        "basis": basis,
+        "unmapped_labels": sorted(labels_seen),
+        "prs": rows,
+        "paths": {
+            "acquired": sum(r["acquired"] for r in rows),
+            "mapped": sum(r["mapped"] for r in rows),
+            "ignored": sum(r["ignored"] for r in rows),
+            "unmapped": sum(r["unmapped"] for r in rows),
+        },
+    }
+
+
+def structural_of(sub):
+    """The structural word a stored ``subsystems`` value implies (the same rule as ``classify_change``)."""
+    if sub["basis"] == "no-linked-pr":
+        return COMPLEX if sub["flag_labels"] else None
+    return structural_word(sub["entry_count"], bool(sub["flag_labels"]))
diff --git a/src/superclaude/cli/estimate/table.py b/src/superclaude/cli/estimate/table.py
new file mode 100644
index 000000000..54a62180e
--- /dev/null
+++ b/src/superclaude/cli/estimate/table.py
@@ -0,0 +1,676 @@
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
+
+from __future__ import annotations
+
+import json
+import sys
+from decimal import ROUND_HALF_UP, Decimal
+from pathlib import Path
+
+from superclaude.cli.estimate import (
+    active_time,
+    build_dataset,
+    classify_paths,
+    records,
+)
+
+Q = Decimal("0.000001")
+SHOW = Decimal("0.001")  # the report rounds to three decimals; table.json holds six
+QUANTILES = (("p25", 25), ("p50", 50), ("p75", 75))
+N_ONLY = 2  # a class with n of 2 or less is named "n only" and gets no quantiles in the report
+MIN_ILLUSTRATION = 5  # policy.json standard_allowance.illustration_rule: no illustration when fewer than 5 records qualify
+NO_ILLUSTRATION = "no illustration: fewer than 5 records"
+COMPONENTS = ("human_wait", "interruption", "downtime")
+OVERHEAD_FIGURES = (
+    "human_wait_hours",
+    "interruption_hours",
+    "downtime_hours",
+    "overhead_hours",
+    "overhead_share",
+)
+FIGURES = (
+    "active_hours",
+    *OVERHEAD_FIGURES,
+    "human_wait_share",
+    "interruption_share",
+    "downtime_share",
+)
+LABELS = {
+    "elapsed_merge_hours": "elapsed hours at merge",
+    "elapsed_close_hours": "elapsed hours at close",
+    "active_hours": "active hours",
+    "human_wait_hours": "human wait hours",
+    "interruption_hours": "interruption hours",
+    "downtime_hours": "downtime hours",
+    "overhead_hours": "overhead hours",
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
+        raise TableError(
+            f"{r['record_key']}: stored structural word {sub['structural']!r} differs from the rule ({word!r})"
+        )
+    return (r["issue_type"], word or NO_PATHS)
+
+
+FAMILIES = (
+    {
+        "name": "evidence_only",
+        "words": ("simple", "medium", "complex"),
+        "class_of": lambda r: (r["issue_type"], r["claim_complexity"]),
+    },
+    # Task 11: issue type plus complex or not complex; it applies only to a snapshot whose records all carry ``subsystems``.
+    {
+        "name": "draft_registry",
+        "words": (classify_paths.NOT_COMPLEX, classify_paths.COMPLEX),
+        "class_of": structural_class,
+        "applies": lambda recs: bool(recs) and all(r.get("subsystems") for r in recs),
+    },
+)
+
+
+class TableError(Exception):
+    """A snapshot the table tool refuses to summarise."""
+
+
+# ---- numbers ----
+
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
+    return (
+        (Decimal(active_time.to_seconds(part)) / Decimal(denominator)).quantize(Q)
+        if denominator
+        else None
+    )
+
+
+def round_percent(fraction):
+    """A fraction as a whole percent rounded to the nearest 5 percentage points (halves go up)."""
+    return (
+        int((Decimal(fraction) * 100 / 5).quantize(Decimal(1), rounding=ROUND_HALF_UP))
+        * 5
+    )
+
+
+def entry(entries, idle):
+    return next(e for e in entries if e["idle_seconds"] == idle)
+
+
+def figures(rec, thresholds):
+    """The numbers one record contributes: two elapsed hours and, when coverage is complete, one dict per threshold."""
+    merge = (
+        Decimal(rec["elapsed_hours"]).quantize(Q)
+        if rec["end_kind"] == "last-linked-pr-merge"
+        and rec["elapsed_hours"] is not None
+        else None
+    )
+    close = (
+        records.hours_between(rec["start_at"], rec["closed_at"])
+        if rec["closed_at"]
+        else None
+    )
+    by_threshold = {}
+    if rec["active_coverage"] == "complete":
+        for idle in thresholds:
+            active = entry(rec["active_hours_by_threshold"], idle)["union_hours"]
+            parts = {
+                c: Decimal(entry(rec[f"{c}_hours_by_threshold"], idle)["hours"])
+                for c in COMPONENTS
+            }
+            overhead = sum(parts.values(), Decimal(0))
+            cell = {
+                "active_hours": Decimal(active),
+                **{f"{c}_hours": h for c, h in parts.items()},
+                "overhead_hours": overhead,
+            }
+            if active_time.to_seconds(active):
+                cell.update({f"{c}_share": share(h, active) for c, h in parts.items()})
+                cell["overhead_share"] = share(overhead, active)
+            by_threshold[idle] = cell
+    return {"merge": merge, "close": close, "by_threshold": by_threshold}
+
+
+# ---- the table ----
+
+
+def class_entry(issue_type, word, recs, thresholds):
+    fig = [figures(r, thresholds) for r in recs]
+    return {
+        "issue_type": issue_type,
+        "complexity": word,
+        "n_records": len(recs),
+        "elapsed_merge_hours": stats(
+            [f["merge"] for f in fig if f["merge"] is not None]
+        ),
+        "elapsed_close_hours": stats(
+            [f["close"] for f in fig if f["close"] is not None]
+        ),
+        "by_threshold": [
+            {
+                "idle_seconds": idle,
+                **{
+                    name: stats(
+                        [
+                            f["by_threshold"][idle][name]
+                            for f in fig
+                            if name in f["by_threshold"].get(idle, {})
+                        ]
+                    )
+                    for name in FIGURES
+                },
+            }
+            for idle in thresholds
+        ],
+    }
+
+
+def figure_rows(c):
+    """(figure name, idle seconds or None, stats) of a class entry, in report order."""
+    return [
+        ("elapsed_merge_hours", None, c["elapsed_merge_hours"]),
+        ("elapsed_close_hours", None, c["elapsed_close_hours"]),
+    ] + [
+        ("active_hours", e["idle_seconds"], e["active_hours"])
+        for e in c["by_threshold"]
+    ]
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
+            out.append(
+                {
+                    "issue_type": c["issue_type"],
+                    "complexity": c["complexity"],
+                    "lower_complexity": lower,
+                    "figure": name,
+                    "idle_seconds": idle,
+                    "n": a["n"],
+                    "n_lower": b["n"],
+                    "ratio": (Decimal(a["p50"]) / Decimal(b["p50"])).quantize(Q)
+                    if ok
+                    else None,
+                }
+            )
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
+        return (
+            issue_type is None,
+            issue_type or "",
+            words.index(word) if word in words else len(words),
+            word or "",
+        )
+
+    classes = [
+        class_entry(t, w, groups[(t, w)], thresholds)
+        for t, w in sorted(groups, key=order)
+    ]
+    return classes, ratios(classes, words)
+
+
+def allowance(recs, thresholds, rule):
+    """The computed illustration of the standard allowance (A-5) by the rule stored in policy.json."""
+    idle = sorted(thresholds)[len(thresholds) // 2]
+    cells = [
+        c
+        for c in (figures(r, thresholds)["by_threshold"].get(idle) for r in recs)
+        if c and "overhead_share" in c
+    ]
+    out = {"idle_seconds": idle, "n": len(cells), "rule": rule}
+    if len(cells) < MIN_ILLUSTRATION:
+        return {**out, "text": NO_ILLUSTRATION}
+    medians = {
+        name: stats([c[f"{name}_share"] for c in cells])["p50"]
+        for name in (*COMPONENTS, "overhead")
+    }
+    return {
+        **out,
+        "median_share": medians,
+        "percent": {k: round_percent(v) for k, v in medians.items()},
+    }
+
+
+def build_table(recs, policy, manifest, families=FAMILIES):
+    if [q for q, _ in QUANTILES] != policy["range_quantiles"]["illustration"]:
+        raise TableError(
+            "policy.json range quantiles differ from the quantiles of this tool"
+        )
+    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
+    figs = [figures(r, thresholds) for r in recs]
+    complete = sum(r["active_coverage"] == "complete" for r in recs)
+    only = sum(
+        r["active_coverage"] != "complete"
+        and (f["merge"] is not None or f["close"] is not None)
+        for r, f in zip(recs, figs)
+    )
+    out_families = []
+    for family in families:
+        if "applies" in family and not family["applies"](recs):
+            continue
+        classes, ratio_rows = family_table(family, recs, thresholds)
+        out_families.append(
+            {
+                "name": family["name"],
+                "class_key": policy["class_keys"][family["name"]],
+                "words": list(family["words"]),
+                "classes": classes,
+                "ratios": ratio_rows,
+            }
+        )
+    return {
+        "schema_version": "1",
+        "snapshot_id": manifest["snapshot_id"],
+        "population": "public repositories only",
+        "idle_thresholds_seconds": thresholds,
+        "floors": list(policy["sample_floor"]["illustration"]),
+        "quantiles": [q for q, _ in QUANTILES],
+        "counts": {
+            "records": len(recs),
+            "active_authoritative": complete,
+            "elapsed_only": only,
+            "elapsed_merge": sum(f["merge"] is not None for f in figs),
+            "elapsed_close": sum(f["close"] is not None for f in figs),
+            "non_public_records_not_included": sum(
+                r["included"]
+                for r in manifest["repositories"]
+                if r["visibility"] != "public"
+            ),
+        },
+        "allowance_illustration": allowance(
+            recs, thresholds, policy["standard_allowance"]["illustration_rule"]
+        ),
+        "families": out_families,
+    }
+
+
+# ---- the report ----
+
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
+    return [
+        "| " + " | ".join(headers) + " |",
+        "| " + " | ".join("---" for _ in headers) + " |",
+        *("| " + " | ".join(str(x) for x in row) + " |" for row in rows),
+    ]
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
+        measures = (
+            (
+                "active hours (complete coverage)",
+                lambda c: c["by_threshold"][0]["active_hours"]["n"],
+            ),
+            ("elapsed hours at merge", lambda c: c["elapsed_merge_hours"]["n"]),
+            ("elapsed hours at close", lambda c: c["elapsed_close_hours"]["n"]),
+        )
+        lines += [
+            f"### {family_label(f)}",
+            "",
+            *md(
+                [
+                    "Class",
+                    "Records",
+                    "n active hours",
+                    "n elapsed at merge",
+                    "n elapsed at close",
+                ],
+                [
+                    [label(c), c["n_records"], *(m(c) for _, m in measures)]
+                    for c in classes
+                ],
+            ),
+            "",
+        ]
+        for floor in floors:
+            lines.append(
+                f"- Thin at floor {floor} (illustration of owner value O-3; thin means n below the floor):"
+            )
+            lines += [
+                f"  - by n of {name}: "
+                + ("; ".join(label(c) for c in classes if m(c) < floor) or "none")
+                for name, m in measures
+            ]
+        lines.append(
+            f"- Classes named `n only` (n of {N_ONLY} or less; no quantiles are printed for them):"
+        )
+        lines += [
+            f"  - by n of {name}: "
+            + (
+                "; ".join(f"{label(c)} (n {m(c)})" for c in classes if m(c) <= N_ONLY)
+                or "none"
+            )
+            for name, m in measures
+        ]
+        lines.append("")
+    return lines
+
+
+def figures_section(table):
+    lines = ["## Elapsed hours and active hours per class", ""]
+    for f in table["families"]:
+        rows = [
+            [label(c), figure_label(n, idle), s["n"], *cells(s)]
+            for c in f["classes"]
+            for n, idle, s in figure_rows(c)
+        ]
+        lines += [
+            f"### {family_label(f)}",
+            "",
+            *md(["Class", "Figure", "n", "p25", "p50", "p75", "min", "max"], rows),
+            "",
+        ]
+    return lines
+
+
+def complexity_section(table):
+    floors = table["floors"]
+    lines = [
+        "## How time varies with complexity",
+        "",
+        "Each row gives the p50 and p75 of one figure of a complexity class beside n, and the ratio of its p50 to the p50 of "
+        "the next-lower complexity class of the same issue type, with both n. A row is thin at a floor when the smaller of "
+        "its two n is below it.",
+        "",
+    ]
+    for f in table["families"]:
+        lines += [f"### {family_label(f)}", ""]
+        looked_up = {
+            (r["issue_type"], r["complexity"], r["figure"], r["idle_seconds"]): r
+            for r in f["ratios"]
+        }
+        for issue_type in dict.fromkeys(c["issue_type"] for c in f["classes"]):
+            rows = []
+            for c in (c for c in f["classes"] if c["issue_type"] == issue_type):
+                for name, idle, s in figure_rows(c):
+                    r = looked_up.get((issue_type, c["complexity"], name, idle))
+                    small = s["n"] if r is None else min(r["n"], r["n_lower"])
+                    show = "n only" if s["n"] <= N_ONLY else fmt(s["p50"])
+                    ratio = (
+                        "-"
+                        if r is None
+                        else "n only"
+                        if small <= N_ONLY
+                        else fmt(r["ratio"])
+                    )
+                    rows.append(
+                        [
+                            c["complexity"] or "none",
+                            figure_label(name, idle),
+                            s["n"],
+                            show,
+                            "n only" if s["n"] <= N_ONLY else fmt(s["p75"]),
+                            "-" if r is None else r["lower_complexity"],
+                            "-" if r is None else r["n_lower"],
+                            ratio,
+                            flag(small, floors),
+                        ]
+                    )
+            lines += [
+                f"#### {issue_type or 'no type'}",
+                "",
+                *md(
+                    [
+                        "Complexity",
+                        "Figure",
+                        "n",
+                        "p50",
+                        "p75",
+                        "Lower class",
+                        "n of lower class",
+                        "Ratio p50 / lower p50",
+                        "Thin",
+                    ],
+                    rows,
+                ),
+                "",
+            ]
+    return lines
+
+
+def overhead_section(table):
+    a = table["allowance_illustration"]
+    lines = [
+        "## Overhead on top of working time",
+        "",
+        "Overhead is time outside active time: waiting for a human reply, interruptions and downtime between sessions. It is "
+        "measured only for records with complete coverage, never folded into active hours, and n is given beside each figure. "
+        "Other idle time is not overhead and is not in this table. UNVERIFIED: a long wait for a tool can be counted as a "
+        "human wait, because message content may not be read. A share is the overhead hours divided by the active hours "
+        "of the same record, so a record with zero active hours has no share (its n is lower).",
+        "",
+    ]
+    for f in table["families"]:
+        lines += [f"### {family_label(f)}", ""]
+        rows, empty = [], []
+        for c in f["classes"]:
+            if c["by_threshold"][0]["active_hours"]["n"] == 0:
+                empty.append(label(c))
+                continue
+            for e in c["by_threshold"]:
+                rows += [
+                    [
+                        label(c),
+                        e["idle_seconds"],
+                        LABELS[name],
+                        e[name]["n"],
+                        *cells(e[name]),
+                    ]
+                    for name in OVERHEAD_FIGURES
+                ]
+        if rows:
+            lines += [
+                *md(
+                    [
+                        "Class",
+                        "Idle seconds",
+                        "Figure",
+                        "n",
+                        "p25",
+                        "p50",
+                        "p75",
+                        "min",
+                        "max",
+                    ],
+                    rows,
+                ),
+                "",
+            ]
+        if empty:
+            lines += ["No record with complete coverage (n 0): " + "; ".join(empty), ""]
+    lines += [
+        "### Illustration of the standard allowance (owner value A-5)",
+        "",
+        f"Rule stored in policy.json: {a['rule']}.",
+        "",
+    ]
+    if "text" in a:
+        lines.append(
+            f"{a['text']} (n {a['n']} qualifying records at idle {a['idle_seconds']} s)."
+        )
+    else:
+        pct = a["percent"]
+        lines.append(
+            f"Computed, not chosen: at idle {a['idle_seconds']} s, over n {a['n']} records with complete coverage, the median share "
+            f"of active hours is, rounded to the nearest 5 percentage points: human wait {pct['human_wait']} percent, "
+            f"interruption {pct['interruption']} percent, downtime {pct['downtime']} percent, all overhead {pct['overhead']} "
+            "percent. Each is its own median, so the parts need not add up to the total."
+        )
+    return [*lines, ""]
+
+
+def render(table):
+    n = k = table["counts"]
+    floors = table["floors"]
+    head = [
+        f"# Class table of snapshot {table['snapshot_id']}",
+        "",
+        f"This table is built from the {n['records']} records of public repositories of the snapshot; {k['non_public_records_not_included']} "
+        "records of non-public repositories are not in it, because a quantile of a class with one non-public record would expose that "
+        f"record, and their figures stay in local files that are never committed. {n['active_authoritative']} records have "
+        f"authoritative active hours (transcript coverage complete) and {n['elapsed_only']} have elapsed time only. Elapsed hours are "
+        f"reported at both clock ends: at merge (start to the merge of the last linked pull request, n {n['elapsed_merge']}) and at "
+        f"close (start to the close of the issue, n {n['elapsed_close']}).",
+        "",
+        "Every quantile is the nearest-rank element floor((n-1)p) of the sorted list, for p25, p50 and p75, beside the minimum and "
+        f"maximum. Idle thresholds ({', '.join(str(t) for t in table['idle_thresholds_seconds'])} s) are illustrations of owner value "
+        f"O-1, shown side by side and not chosen. The floors {', '.join(str(f) for f in floors)} are an illustration of owner value "
+        "O-3; no floor is applied. A class with n of 2 or less is printed as `n only`. Report figures are rounded to three decimals; "
+        "table.json holds six.",
+        "",
+    ]
+    return (
+        "\n".join(
+            [
+                *head,
+                *sample_section(table, floors),
+                *figures_section(table),
+                *complexity_section(table),
+                *overhead_section(table),
+            ]
+        ).rstrip("\n")
+        + "\n"
+    )
+
+
+# ---- files ----
+
+
+def load(path):
+    return [
+        json.loads(line, parse_float=Decimal)
+        for line in Path(path).read_text(encoding="utf-8").splitlines()
+        if line.strip()
+    ]
+
+
+def run(folder, families=FAMILIES):
+    """Build both files in a finalized snapshot folder (``<estimation root>/dataset/<id>``)."""
+    folder = Path(folder)
+    root = folder.resolve().parents[1]
+    policy, policy_sha, _ = build_dataset.check_policy(root)
+    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
+    if (
+        manifest["policy_sha256"] != policy_sha
+        or manifest["snapshot_id"] != folder.name
+    ):
+        raise TableError(
+            f"{folder}: the manifest does not match policy.json or the folder name"
+        )
+    if manifest.get("registry_sha256") and manifest[
+        "registry_sha256"
+    ] != build_dataset.file_hash(root / "subsystems.json"):
+        raise TableError(
+            f"{folder}: subsystems.json differs from the registry the snapshot was built with"
+        )
+    table = build_table(load(folder / "dataset.jsonl"), policy, manifest, families)
+    (folder / "table.json").write_text(
+        build_dataset.dumps(table) + "\n", encoding="utf-8"
+    )
+    (folder / "table-report.md").write_text(render(table), encoding="utf-8")
+    return table
+
+
+if __name__ == "__main__":
+    if len(sys.argv) != 2:
+        sys.exit("usage: table.py <snapshot folder>")
+    result = run(sys.argv[1])
+    print(
+        f"table of snapshot {result['snapshot_id']}: {result['counts']['records']} records, "
+        f"{result['counts']['active_authoritative']} with authoritative active hours"
+    )
diff --git a/src/superclaude/cli/estimate/transcripts.py b/src/superclaude/cli/estimate/transcripts.py
new file mode 100644
index 000000000..066caa501
--- /dev/null
+++ b/src/superclaude/cli/estimate/transcripts.py
@@ -0,0 +1,210 @@
+"""Read session transcripts for timestamps only and turn them into per-issue intervals.
+
+Run from the repository root: ``uv run python .dev/estimation/tools/transcripts.py``.
+
+Privacy: a transcript line is parsed, but only its ``timestamp``, ``sessionId``, ``cwd``, ``gitBranch`` and ``type``
+values are ever kept. No message text is stored or written. Output goes under ``.dev/estimation/local/`` only,
+because transcripts are private to this host.
+
+Events: the intervals run between consecutive *conversation* events, lines of type ``user`` or ``assistant``. Other
+line types (system turn markers, attachments, queue records, mode records) are bookkeeping written around the
+conversation; counting them would put a ``system`` line between almost every assistant line and the user line that
+answers it and hide every human reply wait (long gaps in the data: 1339 ``system``-to-``user`` and 229
+``assistant``-to-``user`` out of 4421 over 15 minutes).
+
+Attribution: a line belongs to issue N of repository R when a component of its ``cwd`` equals ``issue-<N>`` or
+starts with ``issue-<N>-`` (R is the component before it), else when its ``gitBranch`` ends in ``issue-<N>`` or
+contains ``issue-<N>-`` (R comes from the transcript folder name). A line without ``cwd`` and ``gitBranch`` keeps the
+attribution of the line before it. The repository name must match exactly one in-scope repository; zero or two
+matches are recorded as ``ambiguous`` and not attributed. An interval is kept only when both of its ends carry the
+same attribution.
+"""
+
+from __future__ import annotations
+
+import json
+import re
+from pathlib import Path
+
+from superclaude.cli.estimate import adapters, build_dataset, visibility
+
+CONVERSATION_TYPES = ("user", "assistant")
+_CWD_ISSUE = re.compile(r"^issue-(\d+)(?:-.*)?$")
+_BRANCH_ISSUE = re.compile(r"(?:^|[/_-])issue-(\d+)(?:-|$)")
+PROJECTS = Path.home() / ".claude" / "projects"
+
+
+def match_repo(name, repos):
+    """The full ``owner/repo`` whose repository part equals ``name`` exactly, or None for zero or several."""
+    hits = sorted({r for r in repos if r.split("/", 1)[1] == name})
+    return hits[0] if len(hits) == 1 else None
+
+
+def repo_from_folder(folder_name, repos):
+    """Repository named in a transcript folder (the project path with '/' turned into '-'), or None."""
+    names = sorted({r.split("/", 1)[1] for r in repos})
+    found = {n for n in names if re.search(rf"-{re.escape(n)}(?:-|$)", folder_name)}
+    return match_repo(next(iter(found)), repos) if len(found) == 1 else None
+
+
+def attribute(cwd, branch, folder_name, repos):
+    """Return (issue_key or None, ambiguous repository name or None) for one line's cwd and branch."""
+    number = repo_name = None
+    if cwd:
+        parts = [p for p in cwd.split("/") if p]
+        for i, part in enumerate(parts):
+            m = _CWD_ISSUE.match(part)
+            if m:
+                number, repo_name = int(m.group(1)), (parts[i - 1] if i > 0 else None)
+                break
+    if number is None and branch:
+        m = _BRANCH_ISSUE.search(branch)
+        if m:
+            number = int(m.group(1))
+    if number is None:
+        return None, None
+    repo = match_repo(repo_name, repos) if repo_name else None
+    if repo is None and repo_name is None:
+        repo = repo_from_folder(folder_name, repos)
+    if repo is None:
+        return None, repo_name or folder_name
+    return f"{repo}#{number}".lower(), None
+
+
+def read_events(path):
+    """Yield (timestamp, session_id, cwd, branch, type) for each line that has a timestamp; nothing else is kept."""
+    with open(path, encoding="utf-8", errors="replace") as fh:
+        for line in fh:
+            if '"timestamp"' not in line:
+                continue
+            try:
+                row = json.loads(line)
+            except ValueError:
+                continue
+            if not isinstance(row, dict) or not isinstance(row.get("timestamp"), str):
+                continue
+            yield (
+                row["timestamp"],
+                row.get("sessionId"),
+                row.get("cwd"),
+                row.get("gitBranch"),
+                row.get("type"),
+            )
+
+
+def transcript_files(projects):
+    """(path, agent_kind, folder name) for each main and each subagent transcript.
+
+    Names that start with a dot are skipped, as a shell glob does: macOS AppleDouble files (``._x.jsonl``) are
+    not transcripts and must not be counted.
+    """
+    projects = Path(projects)
+    for p in sorted(projects.glob("*/*.jsonl")):
+        if not p.name.startswith("."):
+            yield p, "main", p.parent.name
+    for p in sorted(projects.glob("*/*/subagents/*.jsonl")):
+        if not p.name.startswith("."):
+            yield p, "subagent", p.parent.parent.parent.name
+
+
+def scan(projects, repos):
+    """Return (intervals, coverage) for every transcript under ``projects``."""
+    intervals, ambiguous = [], set()
+    oldest, files, sub_files = None, 0, 0
+    sessions = {}  # issue_key -> set of session ids
+    for path, kind, folder in transcript_files(projects):
+        files += 1
+        sub_files += kind == "subagent"
+        cur_cwd = cur_branch = None
+        prev = None  # (timestamp, session, type, issue_key)
+        for ts, session, cwd, branch, typ in read_events(path):
+            if oldest is None or adapters.seconds(ts) < adapters.seconds(oldest):
+                oldest = ts
+            if cwd or branch:
+                cur_cwd, cur_branch = cwd or cur_cwd, branch or cur_branch
+            if typ not in CONVERSATION_TYPES:
+                continue
+            key, amb = attribute(cur_cwd, cur_branch, folder, repos)
+            if amb:
+                ambiguous.add(amb)
+            if (
+                prev is not None
+                and key is not None
+                and prev[3] == key
+                and adapters.seconds(ts) > adapters.seconds(prev[0])
+            ):
+                intervals.append(
+                    adapters.make_interval(
+                        "transcript",
+                        key,
+                        prev[0],
+                        ts,
+                        session,
+                        kind,
+                        prev[2],
+                        typ,
+                        prev[1],
+                        session,
+                    )
+                )
+            if key is not None:
+                sessions.setdefault(key, set()).add(session)
+            prev = (ts, session, typ, key)
+    per_repo = {}
+    for key, ids in sessions.items():
+        repo = key.split("#")[0]
+        per_repo[repo] = per_repo.get(repo, 0) + len(ids)
+    coverage = {
+        "oldest_transcript_timestamp": oldest,
+        "transcript_files": files - sub_files,
+        "subagent_files": sub_files,
+        "issues_with_attributed_sessions": len(sessions),
+        "attributed_sessions_per_repository": dict(sorted(per_repo.items())),
+        "ambiguous_repository_names": sorted(ambiguous),
+        "intervals": len(intervals),
+    }
+    return intervals, coverage
+
+
+def adapter(context):
+    """Registry entry: ``context`` carries ``projects`` and ``repos``."""
+    return scan(context["projects"], context["repos"])[0]
+
+
+adapters.register("transcript", adapter)
+
+
+def run(root=visibility.ROOT, projects=PROJECTS, survey_path=None):
+    """Scan the transcripts for the in-scope repositories and write the interval and coverage files."""
+    root = Path(root)
+    survey_path = Path(survey_path or root / "dataset" / "pending" / "survey.json")
+    repos = json.loads(survey_path.read_text(encoding="utf-8"))["in_scope"]
+    intervals, coverage = scan(projects, repos)
+    intervals.sort(
+        key=lambda i: (
+            i["issue_key"],
+            adapters.seconds(i["start"]),
+            adapters.seconds(i["end"]),
+            str(i["session_id"]),
+            i["agent_kind"],
+        )
+    )
+    pending = visibility.pending_root(visibility.NON_PUBLIC, root)
+    visibility.write_record(
+        visibility.NON_PUBLIC,
+        pending / "transcript-intervals.jsonl",
+        build_dataset.jsonl(intervals, adapters.FIELDS),
+        root,
+    )
+    visibility.write_record(
+        visibility.NON_PUBLIC,
+        pending / "transcript-coverage.json",
+        json.dumps(coverage, indent=2, sort_keys=True) + "\n",
+        root,
+    )
+    return coverage
+
+
+if __name__ == "__main__":
+    for key, value in run().items():
+        print(f"{key}: {value}")
diff --git a/tests/estimate/test_classify_paths.py b/tests/estimate/test_classify_paths.py
new file mode 100644
index 000000000..11be597f2
--- /dev/null
+++ b/tests/estimate/test_classify_paths.py
@@ -0,0 +1,643 @@
+import copy
+import json
+import re
+import shutil
+import subprocess
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.estimate import build_dataset as bd
+from superclaude.cli.estimate import classify_paths as cp
+from superclaude.cli.estimate import table as tb
+from tests.estimate.test_records import claim, issue, make_raw, pr
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+ESTIMATION = REPO_ROOT / ".dev" / "estimation"
+REGISTRY_FILE = ESTIMATION / "subsystems.json"
+POLICY_SRC = ESTIMATION / "policy.json"
+PLAIN = {
+    "id": 12,
+    "created_at": "2026-01-01T01:00:00Z",
+    "updated_at": "2026-01-01T01:00:00Z",
+    "body": "hello",
+    "user": {"type": "User"},
+}
+
+SAMPLE = {
+    "draft_notice": "DRAFT proposal for Clay to review; the granularity of the registry decides routes.",
+    "repository": "IronbellyOrg/IronClaude",
+    "ignore": [".dev/", ".claude/"],
+    "entries": [
+        {
+            "name": "skills",
+            "capability": "skill packages",
+            "boundary": "one SKILL.md each",
+            "prefixes": [
+                "src/superclaude/skills/",
+                "plugins/superclaude/skills/",
+                "tests/skills/",
+            ],
+        },
+        {
+            "name": "issue",
+            "capability": "issue claims",
+            "boundary": "the claim marker",
+            "prefixes": ["src/superclaude/cli/issue_pipeline/"],
+        },
+        {
+            "name": "cli",
+            "capability": "the command line",
+            "boundary": "the cli groups",
+            "prefixes": ["src/superclaude/cli/"],
+        },
+        {
+            "name": "docs",
+            "capability": "documents",
+            "boundary": "prose under docs/",
+            "prefixes": ["docs/"],
+        },
+    ],
+    "restates": [
+        {
+            "prefix": "docs/user-guide/commands.md",
+            "sources": ["src/superclaude/skills/"],
+            "entry": "docs",
+        }
+    ],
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
+
+def test_one_folder_under_one_entry_counts_one():
+    out = cp.classify(
+        [
+            "src/superclaude/cli/a.py",
+            "src/superclaude/cli/deep/b.py",
+            "src/superclaude/cli/a.py",
+        ],
+        REG,
+    )
+    assert out["entries"] == ["cli"] and out["entry_count"] == 1
+
+
+def test_a_source_its_test_its_sync_copy_and_its_plugin_mirror_count_one():
+    paths = [
+        "src/superclaude/skills/x/SKILL.md",
+        "tests/skills/test_x.py",
+        ".claude/skills/x/SKILL.md",
+        "plugins/superclaude/skills/x/SKILL.md",
+    ]
+    out = cp.classify(paths, REG)
+    assert out["entries"] == ["skills"] and out["entry_count"] == 1
+    assert out["ignored"] == [".claude/skills/x/SKILL.md"] and len(out["mapped"]) == 3
+
+
+def test_two_entries_in_one_folder_count_two_and_the_longest_prefix_wins():
+    out = cp.classify(
+        ["src/superclaude/cli/issue_pipeline/a.py", "src/superclaude/cli/doctor.py"],
+        REG,
+    )
+    assert out["entries"] == ["cli", "issue"] and out["entry_count"] == 2
+    assert REG.bucket("src/superclaude/cli/issue_pipeline/a.py")[1] == "issue"
+    assert REG.bucket("src/superclaude/cli/issue_watch/a.py")[1] == "cli"
+
+
+def test_an_unmatched_path_is_listed_as_unmapped_with_its_top_folder():
+    out = cp.classify(
+        ["scripts/x.py", "scripts/deep/y.py", "repro/z.py", "setup.cfg"], REG
+    )
+    assert out["unmapped"] == [
+        "scripts/x.py",
+        "scripts/deep/y.py",
+        "repro/z.py",
+        "setup.cfg",
+    ]
+    assert out["unmapped_labels"] == [
+        "unmapped:.",
+        "unmapped:repro",
+        "unmapped:scripts",
+    ]
+    assert out["entry_count"] == 0
+
+
+def test_the_ignore_list_is_applied_first():
+    assert (
+        REG.bucket(".dev/tasks/to-do/x.md")[0] == cp.IGNORED
+        and REG.bucket(".claude/skills/a")[0] == cp.IGNORED
+    )
+    assert cp.classify([".dev/a", ".claude/b"], REG)["entry_count"] == 0
+    with pytest.raises(
+        cp.RegistryError, match="ignored folder"
+    ):  # a prefix under an ignored folder could never match
+        registry(entries=[{**SAMPLE["entries"][0], "prefixes": [".dev/estimation/"]}])
+
+
+def test_a_restates_path_counts_zero_with_a_listed_source_and_one_without():
+    doc, source = "docs/user-guide/commands.md", "src/superclaude/skills/a/SKILL.md"
+    with_source = cp.classify([doc, source], REG)
+    assert with_source["entries"] == ["skills"] and with_source["restates"] == [
+        {"path": doc, "entry": "docs", "counts": 0}
+    ]
+    alone = cp.classify([doc], REG)
+    assert alone["entries"] == ["docs"] and alone["restates"][0]["counts"] == 1
+    other = cp.classify(
+        [doc, "src/superclaude/cli/a.py"], REG
+    )  # a source that is not listed does not count
+    assert other["entries"] == ["cli", "docs"]
+    assert cp.classify(["docs/other.md"], REG)["entries"] == [
+        "docs"
+    ]  # a plain path of the same entry is not restates
+
+
+def test_the_restates_source_is_looked_up_in_the_whole_change_not_one_pull_request():
+    prs = [
+        {"number": 1, "paths": ["docs/user-guide/commands.md"]},
+        {"number": 2, "paths": ["src/superclaude/skills/a.md"]},
+    ]
+    out = cp.classify_change(prs, REG)
+    assert out["entries"] == ["skills"]
+    assert (
+        out["prs"][0]["mapped"] == 1
+    )  # the restating path is still mapped in its own pull request
+
+
+@pytest.mark.parametrize("field", ["name", "capability", "boundary", "prefixes"])
+@pytest.mark.parametrize("empty", ["", "  ", None, []])
+def test_an_entry_with_an_empty_name_capability_boundary_or_prefix_list_fails_validation(
+    field, empty
+):
+    data = copy.deepcopy(SAMPLE)
+    data["entries"][1][field] = empty
+    with pytest.raises(
+        cp.RegistryError, match=field if field != "prefixes" else "prefix list"
+    ):
+        cp.Registry(data)
+
+
+def test_other_registry_defects_fail_validation():
+    for change, message in (
+        ({"draft_notice": ""}, "draft_notice"),
+        ({"ignore": [".dev/"]}, "ignore"),
+        ({"entries": []}, "no entries"),
+        (
+            {
+                "restates": [
+                    {"prefix": "docs/a.md", "sources": ["src/"], "entry": "nope"}
+                ]
+            },
+            "unknown entry",
+        ),
+        (
+            {"restates": [{"prefix": "docs/a.md", "sources": [], "entry": "docs"}]},
+            "sources",
+        ),
+        (
+            {"restates": [{"prefix": "docs/", "sources": ["src/"], "entry": "docs"}]},
+            "held by both",
+        ),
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
+    prs = [
+        {"number": 1, "paths": ["src/superclaude/cli/a.py"], "files_truncated": False}
+    ]
+    plain = cp.classify_change(prs, REG, ["enhancement"])
+    assert (
+        plain["entry_count"] == 1
+        and plain["structural"] == "not-complex"
+        and plain["flag_labels"] == []
+    )
+    flagged = cp.classify_change(prs, REG, ["Security"])  # case does not matter
+    assert (
+        flagged["entry_count"] == 1
+        and flagged["structural"] == "complex"
+        and flagged["flag_labels"] == ["security"]
+    )
+    assert cp.classify_change(prs, REG, ["data-migration"])["structural"] == "complex"
+    assert (
+        cp.classify_change(prs, REG, [])["structural"] == "not-complex"
+    )  # neither label: not flagged
+
+
+def test_the_structural_word_is_complex_from_two_entries():
+    one = [{"number": 1, "paths": ["src/superclaude/cli/a.py"]}]
+    two = [{"number": 1, "paths": ["src/superclaude/cli/a.py", "docs/a.md"]}]
+    assert [cp.classify_change(p, REG)["structural"] for p in (one, two)] == [
+        "not-complex",
+        "complex",
+    ]
+    assert (
+        cp.structural_word(2, False) == "complex"
+        and cp.structural_word(0, False) == "not-complex"
+    )
+    assert cp.structural_word(0, True) == "complex"
+
+
+def test_a_claim_without_a_pull_request_has_no_structural_word_unless_flagged():
+    none = cp.classify_change([], REG)
+    assert (
+        none["basis"] == "no-linked-pr"
+        and none["structural"] is None
+        and none["entry_count"] == 0
+    )
+    assert cp.classify_change([], REG, ["security"])["structural"] == "complex"
+    assert (
+        cp.structural_of(none) is None
+        and cp.structural_of(cp.classify_change([], REG, ["security"])) == "complex"
+    )
+
+
+# ---- accounting ----
+
+
+def test_three_accounting_outputs_total_the_acquired_paths():
+    paths = ["src/superclaude/cli/a.py", ".dev/x.md", "scripts/y.py", "docs/z.md"]
+    out = cp.classify(paths, REG)
+    acc = cp.accounting(out, paths)
+    assert (
+        acc["acquired"],
+        acc["mapped"],
+        acc["ignored"],
+        acc["unmapped"],
+        acc["ok"],
+    ) == (4, 2, 1, 1, True)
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
+    swapped = cp.classify(
+        paths, REG
+    )  # the same count with a different path is also a failure
+    swapped["ignored"] = [".dev/other.md"]
+    assert not cp.accounting(swapped, paths)["ok"]
+
+
+def test_a_truncated_pull_request_is_counted_separately_and_never_passes():
+    prs = [
+        {"number": 1, "paths": ["a.py", "b.py"], "files_truncated": True},
+        {"number": 2, "paths": ["src/superclaude/cli/a.py"], "files_truncated": False},
+    ]
+    out = cp.classify_change(prs, REG)
+    assert [p["check"] for p in out["prs"]] == [cp.TRUNCATED, cp.PASS]
+    assert (
+        out["basis"] == "files-truncated" and out["prs"][0]["files_truncated"] is True
+    )
+    assert (
+        out["prs"][0]["mapped"] + out["prs"][0]["ignored"] + out["prs"][0]["unmapped"]
+        == out["prs"][0]["acquired"]
+    )
+    assert cp.PASS not in [p["check"] for p in out["prs"] if p["files_truncated"]]
+
+
+def test_per_pull_request_counts_add_up_in_a_change_with_two_pull_requests():
+    prs = [
+        {"number": 1, "paths": ["src/superclaude/cli/a.py", ".dev/x"]},
+        {"number": 2, "paths": ["docs/a.md", "zz/y"]},
+    ]
+    out = cp.classify_change(prs, REG)
+    assert out["paths"] == {"acquired": 4, "mapped": 2, "ignored": 1, "unmapped": 1}
+    assert [
+        (p["acquired"], p["mapped"], p["ignored"], p["unmapped"], p["check"])
+        for p in out["prs"]
+    ] == [(2, 1, 1, 0, "pass"), (2, 1, 0, 1, "pass")]
+    assert out["unmapped_labels"] == ["unmapped:zz"]
+
+
+# ---- the draft registry file ----
+
+
+def test_the_draft_registry_validates_and_carries_the_proposal_header():
+    reg = cp.load_registry(REGISTRY_FILE)
+    notice = reg.data["draft_notice"]
+    assert (
+        "proposal" in notice.lower()
+        and "Clay reviews" in notice
+        and "granularity of the registry decides routes" in notice
+    )
+    assert reg.data["repository"] == "IronbellyOrg/IronClaude" and reg.data[
+        "ignore"
+    ] == [".dev/", ".claude/"]
+    assert len(reg.names) == len(set(reg.names)) >= 10
+    for entry in reg.data["entries"]:
+        assert all(entry[f].strip() for f in cp.ENTRY_FIELDS) and entry["prefixes"]
+    assert all(
+        link["sources"] and link["entry"] in reg.names for link in reg.data["restates"]
+    )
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
+    assert not [
+        k for k in keys(json.loads(REGISTRY_FILE.read_text())) if banned.search(k)
+    ]
+    text = REGISTRY_FILE.read_text()
+    assert (
+        text.endswith("}\n")
+        and not text.endswith("\n\n")
+        and not any(ln != ln.rstrip() for ln in text.splitlines())
+    )
+
+
+def test_the_draft_registry_maps_the_layout_it_describes():
+    reg = cp.load_registry(REGISTRY_FILE)
+    got = {
+        p: reg.bucket(p)
+        for p in (
+            "src/superclaude/skills/sc-issue-protocol/SKILL.md",
+            "tests/skills/test_issue_protocol.py",
+            "plugins/superclaude/skills/sc-workflow-protocol/SKILL.md",
+            ".claude/skills/sc-issue-protocol/SKILL.md",
+            ".dev/tasks/to-do/x.md",
+            "src/superclaude/cli/issue_watch/a.py",
+            "docs/user-guide/commands.md",
+            "CHANGELOG.md",
+        )
+    }
+    assert (
+        got["src/superclaude/skills/sc-issue-protocol/SKILL.md"][1]
+        == got["tests/skills/test_issue_protocol.py"][1]
+        == "issue-claims"
+    )
+    assert (
+        got["plugins/superclaude/skills/sc-workflow-protocol/SKILL.md"][1]
+        == "workflow-and-implementation"
+    )
+    assert (
+        got[".claude/skills/sc-issue-protocol/SKILL.md"][0] == cp.IGNORED
+        and got[".dev/tasks/to-do/x.md"][0] == cp.IGNORED
+    )
+    assert got["src/superclaude/cli/issue_watch/a.py"][1] == "issue-watcher"
+    assert (
+        got["docs/user-guide/commands.md"][2] is not None
+        and got["CHANGELOG.md"][2] is not None
+    )  # restates links
+    everything = cp.classify(
+        [
+            "src/superclaude/skills/sc-issue-protocol/SKILL.md",
+            "tests/skills/test_issue_protocol.py",
+            ".claude/skills/sc-issue-protocol/SKILL.md",
+        ],
+        reg,
+    )
+    assert everything["entries"] == [
+        "issue-claims"
+    ]  # a source, its test and its sync copy count one
+
+
+# ---- dataset-wide accounting ----
+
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
+                problems.append(
+                    f"{rec['record_key']}: {path} is neither mapped, ignored nor unmapped"
+                )
+            acc = cp.accounting(out, paths)
+            truncated = stored[pr_["number"]]["files_truncated"]
+            status = cp.TRUNCATED if truncated else cp.PASS if acc["ok"] else cp.FAIL
+            tally[status] += 1
+            if not acc["ok"]:
+                problems.append(f"{rec['record_key']}#{pr_['number']}: {acc}")
+            if stored[pr_["number"]]["check"] != status:
+                problems.append(
+                    f"{rec['record_key']}#{pr_['number']}: stored check {stored[pr_['number']]['check']} != {status}"
+                )
+    return problems, tally
+
+
+def synthetic_records():
+    def rec(key, prs, truncated=()):
+        classified = cp.classify_change(
+            [
+                {"number": n, "paths": p, "files_truncated": n in truncated}
+                for n, p in prs
+            ],
+            REG,
+        )
+        return {
+            "record_key": key,
+            "merged_prs": [{"number": n, "changed_paths": p} for n, p in prs],
+            "subsystems": classified,
+        }
+
+    return [
+        rec(
+            "a#1",
+            [(1, ["src/superclaude/cli/a.py", ".dev/x", "zz/y"]), (2, ["docs/a.md"])],
+        ),
+        rec(
+            "a#2",
+            [(3, ["src/superclaude/skills/a", "docs/user-guide/commands.md"])],
+            truncated=(3,),
+        ),
+    ]
+
+
+def test_the_dataset_wide_check_passes_on_a_consistent_dataset_and_counts_truncated_apart():
+    problems, tally = dataset_problems(synthetic_records(), REG)
+    assert problems == [] and tally == {cp.PASS: 2, cp.FAIL: 0, cp.TRUNCATED: 1}
+
+
+def test_the_dataset_wide_check_fails_when_a_path_is_in_no_accounting_output(
+    monkeypatch,
+):
+    recs = synthetic_records()
+    assert dataset_problems(recs, REG)[0] == []
+    original = cp.classify
+
+    def drop_one(paths, reg, change_paths=None):
+        out = original(paths, reg, change_paths)
+        for bucket in ("mapped", "ignored", "unmapped"):
+            if out[bucket]:
+                out[bucket] = out[bucket][
+                    1:
+                ]  # one path removed from the three outputs after classification
+                break
+        return out
+
+    monkeypatch.setattr(cp, "classify", drop_one)
+    problems, tally = dataset_problems(recs, REG)
+    assert problems and tally[cp.FAIL] >= 1
+    assert any("neither mapped, ignored nor unmapped" in p for p in problems)
+    monkeypatch.undo()
+    assert (
+        dataset_problems(recs, REG)[0] == []
+    )  # the check passes again once the removal is gone
+
+
+def live_snapshot():
+    """The newest committed snapshot built with the current subsystems.json, or None."""
+    if not REGISTRY_FILE.is_file():
+        return None
+    digest = bd.file_hash(REGISTRY_FILE)
+    for manifest in sorted((ESTIMATION / "dataset").glob("*/manifest.json")):
+        data = json.loads(manifest.read_text())
+        if (
+            data.get("registry_sha256") == digest
+            and (manifest.parent / "dataset.jsonl").is_file()
+        ):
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
+    assert tally[cp.FAIL] == 0 and tally[cp.PASS] + tally[cp.TRUNCATED] == sum(
+        len(r["merged_prs"]) for r in recs
+    )
+    for r in recs:  # the stored value is what the classifier gives today
+        prs = [
+            {
+                "number": p["number"],
+                "paths": p["changed_paths"],
+                "files_truncated": next(
+                    s for s in r["subsystems"]["prs"] if s["number"] == p["number"]
+                )["files_truncated"],
+            }
+            for p in r["merged_prs"]
+        ]
+        assert r["subsystems"] == cp.classify_change(
+            prs, reg, r["subsystems"]["flag_labels"]
+        ), r["record_key"]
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
+
+def first_snapshot(
+    tmp_path,
+    files=("src/superclaude/skills/a.md", "docs/a.md", "a.py"),
+    labels=(),
+    listed=(1,),
+):
+    issues = [issue(1), issue(2)]
+    issues[0]["labels"] = [{"name": n} for n in labels]
+    make_raw(
+        tmp_path,
+        issues,
+        comments={1: [claim(11)], 2: [PLAIN]},
+        pulls=[pr(10, ref="issue-1")],
+        files={10: list(files)},
+    )
+    root = tmp_path / "estimation"
+    shutil.copy(POLICY_SRC, root / "policy.json")
+    (root / "policy-hash.txt").write_text(
+        f"{bd.sha256_bytes((root / 'policy.json').read_bytes())} initial freeze\n"
+    )
+    survey = {
+        "in_scope": ["IronbellyOrg/IronClaude"],
+        "read_time": "2026-11-30T12:00:00Z",
+        "repositories": [
+            {
+                "repository": "IronbellyOrg/IronClaude",
+                "visibility": "public",
+                "claim_issue_numbers": list(listed),
+            }
+        ],
+    }
+    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
+    (root / "subsystems.json").write_text(json.dumps(SAMPLE, indent=2) + "\n")
+    bd.run(root, summary_dir=None)
+    return root, bd.finalize(root)
+
+
+def test_the_local_per_claim_file_is_ignored_by_git():
+    probe = ESTIMATION / "local" / "evidence" / "registry-per-claim-local.md"
+    try:
+        done = subprocess.run(
+            ["git", "check-ignore", "-q", str(probe)],
+            capture_output=True,
+            cwd=ESTIMATION,
+        )
+    except OSError:
+        pytest.skip("git is not available")
+    assert done.returncode == 0
+
+
+def test_the_live_committed_per_claim_file_names_no_non_public_claim():
+    committed = ESTIMATION / "evidence" / "registry-per-claim.md"
+    found = live_snapshot()
+    if not committed.is_file() or found is None:
+        pytest.skip(
+            "no committed per-claim file for a snapshot built with the current registry"
+        )
+    manifest = found[1]
+    text = committed.read_text()
+    assert f"snapshot {manifest['snapshot_id']}" in text
+    for repo in (
+        r["repository"] for r in manifest["repositories"] if r["visibility"] != "public"
+    ):
+        assert f"{repo.lower()}#" not in text.lower(), (
+            repo
+        )  # no claim key of a non-public repository
+        assert f"github.com/{repo}/issues" not in text
+    assert (
+        text.endswith("\n")
+        and not text.endswith("\n\n")
+        and not any(ln != ln.rstrip() for ln in text.splitlines())
+    )
+    assert (
+        "DIFFERS" in text or "n 0 of" in text
+    )  # a difference is flagged, never hidden
+    assert len(text.encode()) < 1000 * 1024
diff --git a/tests/estimate/test_table.py b/tests/estimate/test_table.py
new file mode 100644
index 000000000..10c5d5134
--- /dev/null
+++ b/tests/estimate/test_table.py
@@ -0,0 +1,863 @@
+import json
+import re
+import shutil
+from datetime import datetime, timedelta
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.estimate import build_dataset as bd
+from superclaude.cli.estimate import table as tb
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+ESTIMATION = REPO_ROOT / ".dev" / "estimation"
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
+    return (datetime(2026, 1, 1) + timedelta(hours=float(hours))).strftime(
+        "%Y-%m-%dT%H:%M:%SZ"
+    )
+
+
+def rec(
+    n,
+    itype="Feature",
+    word="simple",
+    merge=None,
+    close=1,
+    active=None,
+    wait=0,
+    intr=0,
+    down=0,
+):
+    """A record that starts at hour 0; ``merge`` None makes it a close-only record; ``active`` None is partial coverage."""
+    complete = active is not None
+
+    def per(field, value):
+        return [
+            {"idle_seconds": T, field: dec(value) if complete else None}
+            for T in THRESHOLDS
+        ]
+
+    return {
+        "record_key": f"ironbellyorg/ironclaude#{n}",
+        "issue_url": f"https://github.com/IronbellyOrg/IronClaude/issues/{n}",
+        "issue_number": n,
+        "issue_type": itype,
+        "claim_complexity": word,
+        "start_at": stamp(0),
+        "closed_at": stamp(close),
+        "end_at": stamp(close if merge is None else merge),
+        "end_kind": "close" if merge is None else "last-linked-pr-merge",
+        "elapsed_hours": dec(close if merge is None else merge),
+        "active_coverage": "complete" if complete else "partial",
+        "active_hours_by_threshold": [
+            {
+                "idle_seconds": T,
+                "union_hours": dec(active) if complete else None,
+                "summed_hours": dec(active) if complete else None,
+            }
+            for T in THRESHOLDS
+        ],
+        "human_wait_hours_by_threshold": per("hours", wait),
+        "interruption_hours_by_threshold": per("hours", intr),
+        "downtime_hours_by_threshold": per("hours", down),
+    }
+
+
+def population():
+    """Five simple and five medium Feature records with complete coverage (hand-computed below), three others."""
+    recs = []
+    for i in range(
+        1, 6
+    ):  # simple: merge i, close i + 0.5, active i, wait 25 %, interruption 10 %, downtime 5 %
+        recs.append(
+            rec(
+                i,
+                word="simple",
+                merge=i,
+                close=i + 0.5,
+                active=i,
+                wait=0.25 * i,
+                intr=0.1 * i,
+                down=0.05 * i,
+            )
+        )
+    for i in range(
+        1, 6
+    ):  # medium: merge 2i, close 2i + 1, active 3i, wait 50 %, interruption 10 %, downtime 0
+        recs.append(
+            rec(
+                5 + i,
+                word="medium",
+                merge=2 * i,
+                close=2 * i + 1,
+                active=3 * i,
+                wait=1.5 * i,
+                intr=0.3 * i,
+            )
+        )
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
+    manifest = {
+        "snapshot_id": SID,
+        "policy_sha256": digest,
+        "repositories": [
+            {"repository": "o/pub", "visibility": "public", "included": len(recs)},
+            {
+                "repository": "o/priv",
+                "visibility": "non_public",
+                "included": non_public,
+            },
+        ],
+    }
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
+    return {
+        (c["issue_type"], c["complexity"]): c
+        for c in table["families"][family]["classes"]
+    }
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
+    return [
+        [c.strip() for c in ln.strip("|").split("|")]
+        for ln in text.splitlines()
+        if ln.startswith("| ")
+        and not ln.startswith("| ---")
+        and not ln.startswith("| Class")
+        and not ln.startswith("| Complexity")
+    ]
+
+
+# ---- quantiles ----
+
+
+def test_quantiles_are_the_nearest_rank_elements_of_a_fixed_list():
+    s = tb.stats(
+        [17, 3, 9, 1, 13, 5, 11, 7, 15]
+    )  # sorted 1, 3, ..., 17; indices floor(8 * 0.25), floor(8 * 0.5), floor(8 * 0.75)
+    assert s == {"n": 9, "min": 1, "p25": 5, "p50": 9, "p75": 13, "max": 17}
+    s = tb.stats(
+        [60, 10, 50, 20, 40, 30]
+    )  # n 6: indices floor(5 * 0.25) = 1, floor(2.5) = 2, floor(3.75) = 3
+    assert (s["p25"], s["p50"], s["p75"]) == (20, 30, 40)
+
+
+def test_n_of_zero_one_and_two():
+    assert tb.stats([]) == {
+        "n": 0,
+        "min": None,
+        "max": None,
+        "p25": None,
+        "p50": None,
+        "p75": None,
+    }
+    assert tb.stats([8]) == {"n": 1, "min": 8, "max": 8, "p25": 8, "p50": 8, "p75": 8}
+    # n 2: floor(0.25) = floor(0.5) = floor(0.75) = 0, so every quantile is the smaller value
+    assert tb.stats([8, 4]) == {
+        "n": 2,
+        "min": 4,
+        "max": 8,
+        "p25": 4,
+        "p50": 4,
+        "p75": 4,
+    }
+
+
+def test_a_class_with_all_values_equal():
+    s = tb.stats([Decimal("2.500000")] * 7)
+    assert s["n"] == 7 and {s["min"], s["p25"], s["p50"], s["p75"], s["max"]} == {
+        Decimal("2.500000")
+    }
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
+
+def test_class_figures_equal_hand_computed_values(tmp_path):
+    _, table = built(tmp_path)
+    simple, medium = (
+        classes(table)[("Feature", "simple")],
+        classes(table)[("Feature", "medium")],
+    )
+    assert simple["n_records"] == 5
+    assert simple["elapsed_merge_hours"] == {
+        "n": 5,
+        "min": dec(1),
+        "p25": dec(2),
+        "p50": dec(3),
+        "p75": dec(4),
+        "max": dec(5),
+    }
+    assert simple["elapsed_close_hours"]["p50"] == dec("3.5") and medium[
+        "elapsed_close_hours"
+    ]["p50"] == dec(7)
+    assert at_idle(simple, 900)["active_hours"] == {
+        "n": 5,
+        "min": dec(1),
+        "p25": dec(2),
+        "p50": dec(3),
+        "p75": dec(4),
+        "max": dec(5),
+    }
+    assert at_idle(medium, 900)["active_hours"]["p50"] == dec(9)
+
+
+def test_the_class_to_class_p50_ratio_with_both_n(tmp_path):
+    _, table = built(tmp_path)
+    found = {
+        (r["complexity"], r["figure"], r["idle_seconds"]): r
+        for r in table["families"][0]["ratios"]
+        if r["issue_type"] == "Feature"
+    }
+    merge = found[("medium", "elapsed_merge_hours", None)]  # 6 / 3
+    assert merge["ratio"] == dec(2) and (
+        merge["n"],
+        merge["n_lower"],
+        merge["lower_complexity"],
+    ) == (5, 5, "simple")
+    assert found[("medium", "elapsed_close_hours", None)]["ratio"] == dec(2)  # 7 / 3.5
+    for idle in THRESHOLDS:
+        assert found[("medium", "active_hours", idle)]["ratio"] == dec(3)  # 9 / 3
+    top = found[
+        ("complex", "elapsed_merge_hours", None)
+    ]  # Feature / complex holds one record: 3 / 6, with n 1 beside n 5
+    assert top["ratio"] == dec("0.5") and (
+        top["n"],
+        top["n_lower"],
+        top["lower_complexity"],
+    ) == (1, 5, "medium")
+    assert not any(
+        r["complexity"] == "simple" for r in table["families"][0]["ratios"]
+    )  # the lowest word has no lower class
+
+
+def test_a_ratio_to_an_empty_or_zero_lower_p50_is_null(tmp_path):
+    recs = [
+        rec(1, word="simple", merge=0, close=1),
+        rec(2, word="medium", merge=4, close=5),
+    ]
+    _, table = built(tmp_path, recs)
+    merge = next(
+        r
+        for r in table["families"][0]["ratios"]
+        if r["figure"] == "elapsed_merge_hours"
+    )
+    assert merge["ratio"] is None and (merge["n"], merge["n_lower"]) == (1, 1)
+    active = next(
+        r for r in table["families"][0]["ratios"] if r["figure"] == "active_hours"
+    )
+    assert active["ratio"] is None and (active["n"], active["n_lower"]) == (0, 0)
+
+
+def test_overhead_share_is_overhead_hours_over_active_hours(tmp_path):
+    _, table = built(tmp_path)
+    simple, medium = (
+        classes(table)[("Feature", "simple")],
+        classes(table)[("Feature", "medium")],
+    )
+    e = at_idle(simple, 1800)
+    assert e["overhead_hours"]["p50"] == dec(
+        "1.2"
+    )  # (0.75 + 0.3 + 0.15) for the record with 3 active hours
+    assert e["overhead_share"] == {
+        "n": 5,
+        "min": dec("0.4"),
+        "p25": dec("0.4"),
+        "p50": dec("0.4"),
+        "p75": dec("0.4"),
+        "max": dec("0.4"),
+    }
+    assert (
+        e["human_wait_share"]["p50"],
+        e["interruption_share"]["p50"],
+        e["downtime_share"]["p50"],
+    ) == (dec("0.25"), dec("0.1"), dec("0.05"))
+    assert (
+        at_idle(medium, 300)["overhead_share"]["p50"] == dec("0.6")
+        and at_idle(medium, 300)["downtime_hours"]["p50"] == 0
+    )
+
+
+def test_share_is_computed_in_whole_seconds_and_a_zero_active_record_has_none():
+    assert tb.share(dec("0.333333"), dec(1)) == dec("0.333333")
+    assert tb.share(dec(1), dec(0)) is None
+    zero = tb.figures(rec(1, merge=1, close=1, active=0, wait=0), THRESHOLDS)[
+        "by_threshold"
+    ][900]
+    assert (
+        "overhead_share" not in zero
+        and zero["overhead_hours"] == 0
+        and zero["active_hours"] == 0
+    )
+
+
+def test_only_complete_records_enter_the_active_and_overhead_figures(tmp_path):
+    _, table = built(tmp_path)
+    bug = classes(table)[("Bug", "simple")]
+    assert (
+        bug["n_records"] == 1
+        and bug["elapsed_merge_hours"]["n"] == 1
+        and at_idle(bug, 900)["active_hours"]["n"] == 0
+    )
+    assert at_idle(bug, 900)["overhead_share"]["p50"] is None
+
+
+def test_close_only_records_have_the_close_end_but_not_the_merge_end(tmp_path):
+    _, table = built(tmp_path)
+    c = classes(table)[(None, "complex")]
+    assert c["elapsed_merge_hours"]["n"] == 0 and c["elapsed_close_hours"][
+        "p50"
+    ] == dec(9)
+    assert table["counts"] == {
+        "records": 13,
+        "active_authoritative": 10,
+        "elapsed_only": 3,
+        "elapsed_merge": 12,
+        "elapsed_close": 13,
+        "non_public_records_not_included": 4,
+    }
+
+
+def test_class_order_is_fixed_with_no_type_last_and_complexity_words_in_order(tmp_path):
+    recs = [
+        rec(1, None, "simple"),
+        rec(2, "Feature", "complex"),
+        rec(3, "Bug", "medium"),
+        rec(4, "Feature", "simple"),
+        rec(5, "Bug", "simple"),
+        rec(6, "Feature", None),
+    ]
+    _, table = built(tmp_path, recs)
+    assert [
+        (c["issue_type"], c["complexity"]) for c in table["families"][0]["classes"]
+    ] == [
+        ("Bug", "simple"),
+        ("Bug", "medium"),
+        ("Feature", "simple"),
+        ("Feature", "complex"),
+        ("Feature", None),
+        (None, "simple"),
+    ]
+
+
+# ---- the allowance illustration ----
+
+
+def test_the_allowance_illustration_follows_the_stored_rule(tmp_path):
+    _, table = built(tmp_path)
+    a = table["allowance_illustration"]
+    # 10 complete records at the middle threshold; sorted shares, element floor(9 * 0.5) = 4
+    assert (a["idle_seconds"], a["n"]) == (900, 10) and a["rule"] == POLICY[
+        "standard_allowance"
+    ]["illustration_rule"]
+    assert a["percent"] == {
+        "human_wait": 25,
+        "interruption": 10,
+        "downtime": 0,
+        "overhead": 40,
+    }
+    assert a["median_share"]["overhead"] == dec("0.4")
+
+
+def test_fewer_than_five_qualifying_records_give_no_illustration(tmp_path):
+    folder, table = built(tmp_path, population()[:4] + population()[10:])
+    assert (
+        table["allowance_illustration"]["text"]
+        == "no illustration: fewer than 5 records"
+    )
+    assert "percent" not in table["allowance_illustration"]
+    assert "no illustration: fewer than 5 records" in section(
+        (folder / "table-report.md").read_text(), "## Overhead on top of working time"
+    )
+
+
+def test_the_constants_match_the_stored_rule():
+    assert (
+        f"fewer than {tb.MIN_ILLUSTRATION} records"
+        in POLICY["standard_allowance"]["illustration_rule"]
+    )
+    assert (
+        tb.NO_ILLUSTRATION
+        == f"no illustration: fewer than {tb.MIN_ILLUSTRATION} records"
+    )
+
+
+def test_percent_rounds_to_the_nearest_five_points_halves_up():
+    assert [
+        tb.round_percent(Decimal(x))
+        for x in ("0.12", "0.125", "0.13", "0", "1.2", "0.024", "0.026")
+    ] == [10, 15, 15, 0, 120, 0, 5]
+
+
+# ---- files ----
+
+
+def test_table_json_holds_no_issue_number_and_no_record_key(tmp_path):
+    folder, _ = built(tmp_path)
+    text = (folder / "table.json").read_text()
+    assert (
+        not re.search(r"#\d", text)
+        and "record_key" not in text
+        and "issues/" not in text
+    )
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
+    assert first["table-report.md"].endswith(b"\n") and not first[
+        "table-report.md"
+    ].endswith(b"\n\n")
+    assert not any(
+        line != line.rstrip() for line in first["table-report.md"].decode().splitlines()
+    )
+    assert not re.search(
+        r"20\d\d-\d\d-\d\dT", first["table.json"].decode()
+    )  # no run timestamp
+
+
+def test_the_first_paragraph_states_the_counts_and_the_public_only_rule(tmp_path):
+    folder, _ = built(tmp_path)
+    first = (folder / "table-report.md").read_text().split("\n\n")[1]
+    assert (
+        "13 records of public repositories" in first
+        and "4 records of non-public repositories are not in it" in first
+    )
+    assert (
+        "10 records have authoritative active hours" in first
+        and "3 have elapsed time only" in first
+    )
+    assert (
+        "at merge" in first
+        and "at close" in first
+        and "n 12" in first
+        and "n 13" in first
+    )
+
+
+def test_the_report_states_n_for_every_class_and_both_clock_ends(tmp_path):
+    folder, table = built(tmp_path)
+    text = (folder / "table-report.md").read_text()
+    sizes = rows(section(text, "## Sample sizes and thin classes"))
+    assert len(sizes) == len(table["families"][0]["classes"]) and all(
+        r[1].isdigit() for r in sizes
+    )
+    figs = rows(section(text, "## Elapsed hours and active hours per class"))
+    assert all(r[2].isdigit() for r in figs)
+    names = {r[1] for r in figs}
+    assert {
+        "elapsed hours at merge",
+        "elapsed hours at close",
+        "active hours, idle 900 s",
+    } <= names
+
+
+def test_thin_lists_for_each_floor_and_n_only(tmp_path):
+    folder, _ = built(tmp_path)
+    text = section(
+        (folder / "table-report.md").read_text(), "## Sample sizes and thin classes"
+    )
+    lines = text.splitlines()
+
+    def active_line(header):
+        return next(lines[i + 1] for i, ln in enumerate(lines) if ln.startswith(header))
+
+    t5, t10, t15 = (active_line(f"- Thin at floor {f}") for f in (5, 10, 15))
+    assert (
+        "Feature / simple" not in t5
+        and "Bug / simple" in t5
+        and "Feature / complex" in t5
+    )  # n 5 is not below 5
+    assert "Feature / simple" in t10 and "Feature / medium" in t15
+    only = active_line("- Classes named `n only`")
+    assert "Bug / simple (n 0)" in only and "Feature / simple" not in only
+    merge_only = next(
+        ln
+        for ln in lines
+        if ln.startswith("  - by n of elapsed hours at merge") and "n 1" in ln
+    )
+    assert (
+        "Bug / simple (n 1)" in merge_only and "Feature / complex (n 1)" in merge_only
+    )
+
+
+def test_how_time_varies_with_complexity_states_n_ratio_and_thin_flags(tmp_path):
+    folder, _ = built(tmp_path)
+    text = section(
+        (folder / "table-report.md").read_text(), "## How time varies with complexity"
+    )
+    table_rows = rows(text)
+    assert table_rows and all(r[2].isdigit() for r in table_rows)
+    feature = text.split("#### Feature\n", 1)[1].split("\n#### ", 1)[0]
+    medium = next(
+        r
+        for r in rows(feature)
+        if r[0] == "medium" and r[1] == "active hours, idle 900 s"
+    )
+    assert medium[2:] == [
+        "5",
+        "9.000",
+        "12.000",
+        "simple",
+        "5",
+        "3.000",
+        "thin at 10, 15",
+    ]
+    merge = next(
+        r
+        for r in rows(feature)
+        if r[0] == "medium" and r[1] == "elapsed hours at merge"
+    )
+    assert merge[3:8] == ["6.000", "8.000", "simple", "5", "2.000"]
+    complex_row = next(
+        r
+        for r in rows(feature)
+        if r[0] == "complex" and r[1] == "elapsed hours at merge"
+    )
+    assert complex_row[3] == "n only" and complex_row[5:8] == [
+        "medium",
+        "5",
+        "n only",
+    ]  # n 1 beside a lower class with n 5
+    assert "#### no type" in text and "#### Bug" in text
+
+
+def test_the_overhead_section_states_n_beside_each_figure_and_the_illustration(
+    tmp_path,
+):
+    folder, _ = built(tmp_path)
+    text = section(
+        (folder / "table-report.md").read_text(), "## Overhead on top of working time"
+    )
+    body = rows(text.split("### Illustration")[0])
+    assert body and all(r[3].isdigit() for r in body)
+    assert {r[2] for r in body} >= {
+        "human wait hours",
+        "interruption hours",
+        "downtime hours",
+        "overhead hours",
+        "overhead share (overhead / active hours)",
+    }
+    share_row = next(
+        r
+        for r in body
+        if r[0] == "Feature / simple"
+        and r[1] == "900"
+        and r[2].startswith("overhead share")
+    )
+    assert share_row[3:7] == ["5", "0.400", "0.400", "0.400"]
+    assert "No record with complete coverage (n 0): Bug / simple; " in text
+    assert (
+        "human wait 25 percent, interruption 10 percent, downtime 0 percent, all overhead 40 percent"
+        in text
+    )
+    assert POLICY["standard_allowance"]["illustration_rule"] in text
+
+
+def test_a_second_class_key_family_gets_the_same_figures_and_sections(tmp_path):
+    def word(r):
+        return (
+            "complex"
+            if r["claim_complexity"] == "complex" or r["issue_number"] % 2 == 0
+            else "not-complex"
+        )
+
+    registry = {
+        "name": "draft_registry",
+        "words": ("not-complex", "complex"),
+        "class_of": lambda r: (r["issue_type"], word(r)),
+    }
+    folder, table = built(tmp_path, families=(*tb.FAMILIES, registry))
+    assert [f["name"] for f in table["families"]] == ["evidence_only", "draft_registry"]
+    second = classes(table, 1)
+    assert (
+        second[("Feature", "complex")]["n_records"]
+        + second[("Feature", "not-complex")]["n_records"]
+        == 11
+    )
+    assert at_idle(second[("Feature", "complex")], 900)["overhead_share"]["n"] > 0
+    ratio = next(
+        r
+        for r in table["families"][1]["ratios"]
+        if r["figure"] == "elapsed_merge_hours"
+    )
+    assert (ratio["complexity"], ratio["lower_complexity"]) == (
+        "complex",
+        "not-complex",
+    )
+    text = (folder / "table-report.md").read_text()
+    assert (
+        text.count("### issue type plus complex or not complex") == 4
+    )  # one per section
+    assert not re.search(r"#\d", (folder / "table.json").read_text())
+
+
+def test_a_manifest_that_does_not_match_the_folder_or_the_policy_is_refused(tmp_path):
+    folder = snapshot(tmp_path, population())
+    manifest = json.loads((folder / "manifest.json").read_text())
+    (folder / "manifest.json").write_text(
+        json.dumps({**manifest, "snapshot_id": "other"})
+    )
+    with pytest.raises(tb.TableError):
+        tb.run(folder)
+    (folder / "manifest.json").write_text(
+        json.dumps({**manifest, "policy_sha256": "0" * 64})
+    )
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
+
+def sub(entries, flags=(), basis="paths"):
+    from superclaude.cli.estimate import classify_paths as cp
+
+    word = (
+        cp.COMPLEX
+        if flags and basis == "no-linked-pr"
+        else None
+        if basis == "no-linked-pr"
+        else cp.structural_word(entries, bool(flags))
+    )
+    return {
+        "basis": basis,
+        "entry_count": entries,
+        "flag_labels": list(flags),
+        "structural": word,
+    }
+
+
+def with_subsystems(recs, plan):
+    """``plan`` gives the (entry count, flags, basis) of each record in order; a record keeps all else."""
+    return [{**r, "subsystems": sub(n, f, b)} for r, (n, f, b) in zip(recs, plan)]
+
+
+def registry_population():
+    recs = population()
+    plan = (
+        [(1, (), "paths")] * 3
+        + [(2, (), "paths")] * 2
+        + [(3, (), "paths")] * 5
+        + [(1, (), "paths"), (0, (), "no-linked-pr"), (1, ("security",), "paths")]
+    )
+    return with_subsystems(recs, plan)
+
+
+def test_the_registry_family_is_added_only_when_every_record_carries_subsystems(
+    tmp_path,
+):
+    _, plain = built(tmp_path)
+    assert [f["name"] for f in plain["families"]] == [
+        "evidence_only"
+    ]  # the first snapshot has no subsystems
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
+    assert set(by) == {
+        ("Feature", "not-complex"),
+        ("Feature", "complex"),
+        ("Bug", "not-complex"),
+        (None, "no-paths"),
+    }
+    simple = by[
+        ("Feature", "not-complex")
+    ]  # records 1 to 3 (merge 1, 2, 3) have one entry
+    assert simple["n_records"] == 3 and simple["elapsed_merge_hours"] == {
+        "n": 3,
+        "min": dec(1),
+        "p25": dec(1),
+        "p50": dec(2),
+        "p75": dec(2),
+        "max": dec(3),
+    }
+    assert at_idle(simple, 900)["active_hours"]["n"] == 3 and at_idle(simple, 900)[
+        "overhead_share"
+    ]["p50"] == dec("0.4")
+    assert at_idle(by[("Feature", "complex")], 900)["downtime_hours"]["n"] > 0
+    text = (folder / "table-report.md").read_text()
+    assert (
+        text.count("### issue type plus complex or not complex") == 4
+    )  # one per section
+    assert (
+        not re.search(r"#\d", (folder / "table.json").read_text())
+        and "record_key" not in (folder / "table.json").read_text()
+    )
+
+
+def test_a_claim_with_no_pull_request_and_no_flag_is_its_own_class_and_a_flag_alone_is_complex(
+    tmp_path,
+):
+    _, table = built(tmp_path, registry_population())
+    by = classes(table, 1)
+    assert (
+        by[(None, "no-paths")]["n_records"] == 1
+    )  # record 12: no linked pull request, no flag
+    assert (
+        by[("Feature", "complex")]["n_records"] == 8
+    )  # records 4 to 10 by two or more entries, record 13 by the flag alone
+    ratios = {
+        (r["issue_type"], r["complexity"]) for r in table["families"][1]["ratios"]
+    }
+    assert (None, "no-paths") not in ratios and (
+        "Feature",
+        "complex",
+    ) in ratios  # the extra class takes no ratio
+    flagged = registry_population()
+    flagged[11]["subsystems"] = sub(
+        0, ("security",), "no-linked-pr"
+    )  # a flag alone is complex even with no pull request
+    _, table = built(tmp_path / "other", flagged)
+    assert classes(table, 1)[(None, "complex")]["n_records"] == 1 and (
+        None,
+        "no-paths",
+    ) not in classes(table, 1)
+
+
+def test_a_stored_structural_word_that_the_rule_does_not_give_stops_the_table(tmp_path):
+    recs = registry_population()
+    recs[0]["subsystems"]["structural"] = (
+        "complex"  # one entry and no flag cannot be complex
+    )
+    folder = snapshot(tmp_path, recs)
+    with pytest.raises(tb.TableError, match="differs from the rule"):
+        tb.run(folder)
+
+
+def test_the_registry_class_order_puts_not_complex_before_complex_with_a_ratio(
+    tmp_path,
+):
+    _, table = built(tmp_path, registry_population())
+    ratio = next(
+        r
+        for r in table["families"][1]["ratios"]
+        if r["issue_type"] == "Feature" and r["figure"] == "elapsed_merge_hours"
+    )
+    assert (
+        ratio["complexity"],
+        ratio["lower_complexity"],
+        ratio["n"],
+        ratio["n_lower"],
+    ) == ("complex", "not-complex", 8, 3)
+    assert [
+        c["complexity"]
+        for c in table["families"][1]["classes"]
+        if c["issue_type"] == "Feature"
+    ] == ["not-complex", "complex"]
+
+
+def test_the_table_refuses_a_snapshot_whose_registry_file_changed(tmp_path):
+    folder = snapshot(tmp_path, registry_population())
+    root = folder.parents[1]
+    (root / "subsystems.json").write_text("{}\n")
+    manifest = json.loads((folder / "manifest.json").read_text())
+    (folder / "manifest.json").write_text(
+        json.dumps({**manifest, "registry_sha256": "0" * 64})
+    )
+    with pytest.raises(tb.TableError, match="subsystems.json"):
+        tb.run(folder)
+    (folder / "manifest.json").write_text(
+        json.dumps(
+            {**manifest, "registry_sha256": bd.file_hash(root / "subsystems.json")}
+        )
+    )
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
+
+
+# ---- the stored snapshot ----
+
+STORED_SNAPSHOT = ESTIMATION / "dataset" / "4ee616f7a807"
+
+
+def test_the_promoted_table_rebuilds_the_stored_snapshot_files_byte_for_byte(tmp_path):
+    if not (STORED_SNAPSHOT / "dataset.jsonl").is_file():
+        pytest.skip("the snapshot 4ee616f7a807 is not in this checkout")
+    root = tmp_path / "estimation"
+    folder = root / "dataset" / STORED_SNAPSHOT.name
+    folder.mkdir(parents=True)
+    for name in ("policy.json", "policy-hash.txt", "subsystems.json"):
+        shutil.copy(ESTIMATION / name, root / name)
+    for name in ("manifest.json", "dataset.jsonl"):
+        shutil.copy(STORED_SNAPSHOT / name, folder / name)
+    tb.run(folder)
+    for name in ("table.json", "table-report.md"):
+        assert (folder / name).read_bytes() == (STORED_SNAPSHOT / name).read_bytes(), (
+            name
+        )
diff --git a/tests/estimate/test_transcripts.py b/tests/estimate/test_transcripts.py
new file mode 100644
index 000000000..8cf6ff869
--- /dev/null
+++ b/tests/estimate/test_transcripts.py
@@ -0,0 +1,339 @@
+import json
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.estimate import adapters, transcripts
+
+REPOS = ["IronbellyOrg/IronClaude", "<non-public repository>", "<non-public repository>"]
+MARKER = "SECRET-MESSAGE-SENTENCE-XYZ"
+WT = "/home/coder/workspaces/worktrees"
+
+
+def line(ts, typ="user", cwd=None, branch=None, session="s1", **extra):
+    row = {
+        "timestamp": ts,
+        "type": typ,
+        "sessionId": session,
+        "message": {"content": MARKER},
+    }
+    if cwd:
+        row["cwd"] = cwd
+    if branch:
+        row["gitBranch"] = branch
+    row.update(extra)
+    return json.dumps(row)
+
+
+def write(projects, folder, name, lines, sub=None):
+    base = Path(projects) / folder
+    if sub:
+        base = base / sub / "subagents"
+    base.mkdir(parents=True, exist_ok=True)
+    path = base / name
+    path.write_text("\n".join(lines) + "\n")
+    return path
+
+
+def two_events(
+    cwd,
+    branch=None,
+    folder="-home-coder-workspaces-worktrees-IronClaude-issue-721",
+    **kw,
+):
+    return [
+        line("2026-01-01T10:00:00Z", "user", cwd, branch, **kw),
+        line("2026-01-01T10:05:00Z", "assistant", None, None, **kw),
+    ]
+
+
+def keys(projects, repos=REPOS):
+    intervals, coverage = transcripts.scan(projects, repos)
+    return sorted({i["issue_key"] for i in intervals}), intervals, coverage
+
+
+def test_attribution_by_a_cwd_component(tmp_path):
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
+    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]
+
+
+def test_attribution_by_branch_with_the_repository_from_the_folder_name(tmp_path):
+    write(
+        tmp_path,
+        "-home-coder-workspaces-IronClaude",
+        "a.jsonl",
+        two_events(
+            "/home/coder/workspaces/IronClaude", branch="clayphi/issue-721-estimate"
+        ),
+    )
+    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]
+
+
+def test_an_unrelated_session_is_not_attributed(tmp_path):
+    write(
+        tmp_path,
+        "-p",
+        "a.jsonl",
+        two_events(f"{WT}/IronClaude/other-folder", branch="main"),
+    )
+    found, intervals, coverage = keys(tmp_path)
+    assert (
+        found == []
+        and intervals == []
+        and coverage["issues_with_attributed_sessions"] == 0
+    )
+
+
+def test_a_session_started_in_a_subfolder_of_the_worktree_is_attributed(tmp_path):
+    write(
+        tmp_path,
+        "-p",
+        "a.jsonl",
+        two_events(f"{WT}/IronClaude/issue-721/.dev/estimation/tools"),
+    )
+    assert keys(tmp_path)[0] == ["ironbellyorg/ironclaude#721"]
+
+
+def test_a_worded_worktree_folder_is_attributed_to_its_issue(tmp_path):
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/<non-public repository>/issue-834-clean"))
+    assert keys(tmp_path)[0] == ["<non-public repository>#834"]
+
+
+def test_issue_72_is_not_issue_721(tmp_path):
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-72"))
+    found = keys(tmp_path)[0]
+    assert (
+        found == ["ironbellyorg/ironclaude#72"]
+        and "ironbellyorg/ironclaude#721" not in found
+    )
+    write(
+        tmp_path, "-q", "b.jsonl", two_events(f"{WT}/IronClaude/issue-721x")
+    )  # no separator after the number: not issue-721-
+    assert "ironbellyorg/ironclaude#721" not in keys(tmp_path)[0]
+
+
+def test_two_repositories_that_share_an_issue_number_are_kept_apart(tmp_path):
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-5"))
+    write(tmp_path, "-q", "b.jsonl", two_events(f"{WT}/<non-public repository>/issue-5"))
+    assert keys(tmp_path)[0] == ["<non-public repository>#5", "ironbellyorg/ironclaude#5"]
+
+
+def test_an_ambiguous_repository_name_is_not_attributed_and_is_recorded(tmp_path):
+    write(
+        tmp_path, "-p", "a.jsonl", two_events(f"{WT}/GFxAI/issue-9")
+    )  # in no in-scope repository
+    found, _, coverage = keys(tmp_path)
+    assert found == [] and coverage["ambiguous_repository_names"] == ["GFxAI"]
+    twin = REPOS + [
+        "Other/IronClaude"
+    ]  # the same repository name in two owners: two matches
+    found, _, coverage = keys(tmp_path, repos=twin)
+    write(tmp_path, "-q", "b.jsonl", two_events(f"{WT}/IronClaude/issue-9"))
+    found, _, coverage = keys(tmp_path, repos=twin)
+    assert found == [] and "IronClaude" in coverage["ambiguous_repository_names"]
+
+
+def test_a_subagent_transcript_is_read_and_marked(tmp_path):
+    write(
+        tmp_path,
+        "-p",
+        "agent-1.jsonl",
+        two_events(f"{WT}/IronClaude/issue-721", session="s9"),
+        sub="s9",
+    )
+    _, intervals, coverage = keys(tmp_path)
+    assert [i["agent_kind"] for i in intervals] == ["subagent"] and coverage[
+        "subagent_files"
+    ] == 1
+    assert coverage["transcript_files"] == 0
+
+
+def test_dot_files_are_not_transcripts_and_are_not_counted(
+    tmp_path,
+):  # macOS AppleDouble files: ._x.jsonl
+    write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
+    write(tmp_path, "-p", "._a.jsonl", ["\x00\x05\x16\x07 not a transcript"])
+    write(tmp_path, "-p", "._agent-1.jsonl", ["junk"], sub="s1")
+    _, intervals, coverage = keys(tmp_path)
+    assert (
+        coverage["transcript_files"] == 1
+        and coverage["subagent_files"] == 0
+        and len(intervals) == 1
+    )
+
+
+def test_a_line_without_a_timestamp_or_not_json_is_skipped(tmp_path):
+    rows = [
+        json.dumps({"type": "user", "cwd": f"{WT}/IronClaude/issue-721"}),
+        "not json",
+        "[1, 2]",
+        *two_events(f"{WT}/IronClaude/issue-721"),
+    ]
+    write(tmp_path, "-p", "a.jsonl", rows)
+    _, intervals, _ = keys(tmp_path)
+    assert len(intervals) == 1
+
+
+def test_a_twenty_minute_wait_keeps_the_types_and_sessions_of_its_two_ends(tmp_path):
+    rows = [
+        line("2026-01-01T10:00:00Z", "assistant", f"{WT}/IronClaude/issue-721"),
+        line("2026-01-01T10:00:01Z", "system"),  # bookkeeping line: not an event
+        line("2026-01-01T10:20:00Z", "user"),
+    ]
+    write(tmp_path, "-p", "a.jsonl", rows)
+    (i,) = keys(tmp_path)[1]
+    assert (i["prev_type"], i["next_type"]) == ("assistant", "user")
+    assert (i["start"], i["end"]) == ("2026-01-01T10:00:00Z", "2026-01-01T10:20:00Z")
+    assert i["prev_session_id"] == i["next_session_id"] == i["session_id"] == "s1"
+    assert set(i) == set(adapters.FIELDS) and i["source"] == "transcript"
+
+
+def test_a_line_without_cwd_keeps_the_attribution_of_the_line_before(tmp_path):
+    rows = [
+        line("2026-01-01T10:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
+        line("2026-01-01T10:01:00Z", "assistant"),
+        line("2026-01-01T10:02:00Z", "user"),
+    ]
+    write(tmp_path, "-p", "a.jsonl", rows)
+    assert len(keys(tmp_path)[1]) == 2
+
+
+def test_an_interval_across_a_change_of_issue_is_dropped(tmp_path):
+    rows = [
+        line("2026-01-01T10:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
+        line("2026-01-01T10:10:00Z", "assistant", f"{WT}/IronClaude/issue-5"),
+        line("2026-01-01T10:11:00Z", "user"),
+    ]
+    write(tmp_path, "-p", "a.jsonl", rows)
+    _, intervals, _ = keys(tmp_path)
+    assert [(i["issue_key"], i["start"]) for i in intervals] == [
+        ("ironbellyorg/ironclaude#5", "2026-01-01T10:10:00Z")
+    ]
+
+
+def test_a_stub_adapter_is_aggregated_without_changing_the_aggregation(tmp_path):
+    def stub(context):
+        return [
+            adapters.make_interval(
+                "stub",
+                "ironbellyorg/ironclaude#1",
+                "2026-01-01T00:00:00Z",
+                "2026-01-01T00:10:00Z",
+                "w1",
+                "worker",
+                "dispatch",
+                "worker_done",
+            )
+        ]
+
+    adapters.register("stub", stub)
+    try:
+        write(tmp_path, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
+        out = adapters.collect({"projects": tmp_path, "repos": REPOS})
+        assert {i["source"] for i in out} == {"transcript", "stub"}
+        assert out[0]["issue_key"] == "ironbellyorg/ironclaude#1"
+        assert adapters.collect({}, names=["stub"])[0]["agent_kind"] == "worker"
+    finally:
+        adapters.unregister("stub")
+    assert "stub" not in adapters.ADAPTERS
+
+
+def test_a_malformed_interval_is_refused():
+    with pytest.raises(adapters.AdapterError):
+        adapters.check({"source": "x"})
+    with pytest.raises(adapters.AdapterError):
+        adapters.check(
+            adapters.make_interval(
+                "x",
+                "k",
+                "2026-01-01T01:00:00Z",
+                "2026-01-01T00:00:00Z",
+                "s",
+                "main",
+                "a",
+                "b",
+            )
+        )
+
+
+def test_no_message_text_reaches_any_output_file(tmp_path):
+    projects = tmp_path / "projects"
+    write(projects, "-p", "a.jsonl", two_events(f"{WT}/IronClaude/issue-721"))
+    root = tmp_path / "estimation"
+    (root / "dataset" / "pending").mkdir(parents=True)
+    (root / "dataset" / "pending" / "survey.json").write_text(
+        json.dumps({"in_scope": REPOS})
+    )
+    coverage = transcripts.run(root=root, projects=projects)
+    outputs = [p for p in root.rglob("*") if p.is_file()]
+    assert {p.name for p in outputs} == {
+        "survey.json",
+        "transcript-intervals.jsonl",
+        "transcript-coverage.json",
+    }
+    assert all(MARKER not in p.read_text() for p in outputs)
+    assert all("local" in p.parts for p in outputs if p.name.startswith("transcript"))
+    assert coverage["intervals"] == 1
+
+
+def test_the_first_run_prints_the_coverage_figures_and_writes_them_under_local(
+    tmp_path,
+):
+    projects = tmp_path / "projects"
+    write(
+        projects,
+        "-p",
+        "a.jsonl",
+        [
+            line("2025-12-01T09:00:00Z", "user", f"{WT}/IronClaude/issue-721"),
+            line("2025-12-01T09:10:00Z", "assistant"),
+        ],
+        sub=None,
+    )
+    write(projects, "-p", "b.jsonl", two_events(f"{WT}/<non-public repository>/issue-5", session="s2"))
+    write(
+        projects,
+        "-p",
+        "agent-1.jsonl",
+        two_events(f"{WT}/<non-public repository>/issue-5", session="s2"),
+        sub="s2",
+    )
+    root = tmp_path / "estimation"
+    (root / "dataset" / "pending").mkdir(parents=True)
+    (root / "dataset" / "pending" / "survey.json").write_text(
+        json.dumps({"in_scope": REPOS})
+    )
+    transcripts.run(root=root, projects=projects)
+    stored = json.loads(
+        (root / "local" / "pending" / "transcript-coverage.json").read_text()
+    )
+    assert stored["oldest_transcript_timestamp"] == "2025-12-01T09:00:00Z"
+    assert (stored["transcript_files"], stored["subagent_files"]) == (2, 1)
+    assert stored["issues_with_attributed_sessions"] == 2
+    assert stored["attributed_sessions_per_repository"] == {
+        "<non-public repository>": 1,
+        "ironbellyorg/ironclaude": 1,
+    }
+    data = (root / "local" / "pending" / "transcript-intervals.jsonl").read_bytes()
+    assert data.endswith(b"\n") and not data.endswith(b"\n\n")
+    assert all(not ln.endswith((b" ", b"\t")) for ln in data.split(b"\n"))
+
+
+def test_the_scan_is_deterministic(tmp_path):
+    projects = tmp_path / "projects"
+    for i in range(3):
+        write(
+            projects,
+            f"-p{i}",
+            "a.jsonl",
+            two_events(f"{WT}/IronClaude/issue-{700 + i}", session=f"s{i}"),
+        )
+    root = tmp_path / "estimation"
+    (root / "dataset" / "pending").mkdir(parents=True)
+    (root / "dataset" / "pending" / "survey.json").write_text(
+        json.dumps({"in_scope": REPOS})
+    )
+    transcripts.run(root=root, projects=projects)
+    first = (root / "local/pending/transcript-intervals.jsonl").read_bytes()
+    transcripts.run(root=root, projects=projects)
+    assert (root / "local/pending/transcript-intervals.jsonl").read_bytes() == first

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t3-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/estimation/tools/test_classify_paths.py b/.dev/estimation/tools/test_classify_paths.py
index 8f445b7dc..5dd73ba4a 100644
--- a/.dev/estimation/tools/test_classify_paths.py
+++ b/.dev/estimation/tools/test_classify_paths.py
@@ -1,15 +1,9 @@
 import json
-import subprocess
 from decimal import Decimal
 
 import pytest
 
-from tests.estimate.test_classify_paths import (
-    ESTIMATION,
-    SAMPLE,
-    first_snapshot,
-    live_snapshot,
-)
+from tests.estimate.test_classify_paths import SAMPLE, first_snapshot
 from tools import build_dataset as bd
 from tools import per_claim, rebuild, records, visibility
 from tools import table as tb
@@ -80,31 +74,6 @@ def test_the_committed_file_holds_no_per_claim_row_of_a_non_public_repository_an
         visibility.write_record(visibility.NON_PUBLIC, root / "evidence" / "x.md", "x", root)
 
 
-def test_the_local_per_claim_file_is_ignored_by_git():
-    probe = ESTIMATION / "local" / "evidence" / "registry-per-claim-local.md"
-    try:
-        done = subprocess.run(["git", "check-ignore", "-q", str(probe)], capture_output=True, cwd=ESTIMATION)
-    except OSError:
-        pytest.skip("git is not available")
-    assert done.returncode == 0
-
-
-def test_the_live_committed_per_claim_file_names_no_non_public_claim():
-    committed = ESTIMATION / "evidence" / "registry-per-claim.md"
-    found = live_snapshot()
-    if not committed.is_file() or found is None:
-        pytest.skip("no committed per-claim file for a snapshot built with the current registry")
-    manifest = found[1]
-    text = committed.read_text()
-    assert f"snapshot {manifest['snapshot_id']}" in text
-    for repo in (r["repository"] for r in manifest["repositories"] if r["visibility"] != "public"):
-        assert f"{repo.lower()}#" not in text.lower(), repo  # no claim key of a non-public repository
-        assert f"github.com/{repo}/issues" not in text
-    assert text.endswith("\n") and not text.endswith("\n\n") and not any(ln != ln.rstrip() for ln in text.splitlines())
-    assert "DIFFERS" in text or "n 0 of" in text  # a difference is flagged, never hidden
-    assert len(text.encode()) < 1000 * 1024
-
-
 def test_the_per_claim_writer_refuses_a_snapshot_built_with_another_registry(tmp_path):
     root, first = first_snapshot(tmp_path)
     sid = rebuild.rebuild(first, root, summary_dir=None)
diff --git a/tests/estimate/test_classify_paths.py b/tests/estimate/test_classify_paths.py
index 2cfe449a1..11be597f2 100644
--- a/tests/estimate/test_classify_paths.py
+++ b/tests/estimate/test_classify_paths.py
@@ -2,6 +2,7 @@ import copy
 import json
 import re
 import shutil
+import subprocess
 from pathlib import Path
 
 import pytest
@@ -599,3 +600,44 @@ def first_snapshot(
     (root / "subsystems.json").write_text(json.dumps(SAMPLE, indent=2) + "\n")
     bd.run(root, summary_dir=None)
     return root, bd.finalize(root)
+
+
+def test_the_local_per_claim_file_is_ignored_by_git():
+    probe = ESTIMATION / "local" / "evidence" / "registry-per-claim-local.md"
+    try:
+        done = subprocess.run(
+            ["git", "check-ignore", "-q", str(probe)],
+            capture_output=True,
+            cwd=ESTIMATION,
+        )
+    except OSError:
+        pytest.skip("git is not available")
+    assert done.returncode == 0
+
+
+def test_the_live_committed_per_claim_file_names_no_non_public_claim():
+    committed = ESTIMATION / "evidence" / "registry-per-claim.md"
+    found = live_snapshot()
+    if not committed.is_file() or found is None:
+        pytest.skip(
+            "no committed per-claim file for a snapshot built with the current registry"
+        )
+    manifest = found[1]
+    text = committed.read_text()
+    assert f"snapshot {manifest['snapshot_id']}" in text
+    for repo in (
+        r["repository"] for r in manifest["repositories"] if r["visibility"] != "public"
+    ):
+        assert f"{repo.lower()}#" not in text.lower(), (
+            repo
+        )  # no claim key of a non-public repository
+        assert f"github.com/{repo}/issues" not in text
+    assert (
+        text.endswith("\n")
+        and not text.endswith("\n\n")
+        and not any(ln != ln.rstrip() for ln in text.splitlines())
+    )
+    assert (
+        "DIFFERS" in text or "n 0 of" in text
+    )  # a difference is flagged, never hidden
+    assert len(text.encode()) < 1000 * 1024

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/estimation/tools/test_classify_paths.py:83 anchor="the cases and helpers that use neither `rebuild` nor `per_claim`, including `first_snapshot` and the `SAMPLE` registry, move now to `tests/estimate/test_classify_paths.py`; the cases that use `rebuild` or `per_claim` stay" chk=amiss:n,false:n,harm:n,constraint:y family=split-scope fix=move the two cases that call neither rebuild nor per_claim into tests/estimate/test_classify_paths.py first=start origin=new: test_the_local_per_claim_file_is_ignored_by_git (line 83) and test_the_live_committed_per_claim_file_names_no_non_public_claim (line 92) call neither rebuild nor per_claim but stayed.

Saved-probe re-check hit locations (may be empty): 23:def test_launch_level_and_chain_row_follow_the_skill_rules():
24:    level = per_claim.launch_level
34:    assert per_claim.chain_row("Feature", "medium") == "Feature, medium" and per_claim.chain_row("Bug", "complex") == "Bug, complex"
35:    assert per_claim.chain_row("Feature", "not-complex").startswith("Feature, simple or medium")
36:    assert per_claim.chain_row("Task", "simple").startswith("no row")
39:def test_a_difference_is_complex_against_complex_and_simple_or_medium_against_not_complex():
40:    assert not per_claim.differs("complex", "complex") and not per_claim.differs("simple", "not-complex")
41:    assert not per_claim.differs("medium", "not-complex")
42:    assert per_claim.differs("medium", "complex") and per_claim.differs("complex", "not-complex")
45:def test_the_rebuild_gives_every_record_subsystems_and_the_per_claim_file_flags_a_difference(tmp_path):
47:    sid = rebuild.rebuild(first, root, summary_dir=None)
50:    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
58:def test_the_committed_file_holds_no_per_claim_row_of_a_non_public_repository_and_the_local_file_does(tmp_path):
60:    sid = rebuild.rebuild(first, root, summary_dir=None)
66:    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
77:def test_the_per_claim_writer_refuses_a_snapshot_built_with_another_registry(tmp_path):
79:    sid = rebuild.rebuild(first, root, summary_dir=None)
81:    with pytest.raises(per_claim.PerClaimError):
82:        per_claim.generate(root, sid, skill_dir(tmp_path))
87:def test_per_claim_reports_the_skill_as_unreadable_when_its_files_are_missing(tmp_path):
89:    sid = rebuild.rebuild(first, root, summary_dir=None)
90:    committed, _ = per_claim.generate(root, sid, tmp_path / "nowhere")
94:def test_the_flag_labels_of_the_issue_reach_the_record_and_the_per_claim_file(tmp_path):
96:    sid = rebuild.rebuild(first, root, summary_dir=None)
99:    text = per_claim.generate(root, sid, skill_dir(tmp_path))[0].read_text()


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
