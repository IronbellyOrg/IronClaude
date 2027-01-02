"""Build dataset.jsonl, rejects.jsonl and manifest.json from the acquired raw pages (no network).

Run from the repository root: ``uv run python .dev/estimation/tools/build_dataset.py``.

Outputs go to ``dataset/pending/`` (public repositories, committed) and ``local/pending/`` (per-record data of
non-public repositories, never committed). The builder refuses to run unless ``policy.json`` still matches the
last line of ``policy-hash.txt``. Tasks 8 and 11 reuse ``run`` (with their own inputs and ``postprocess``) and
``snapshot_id``; ``snapshot_id`` in the manifest stays null until a task finalizes the snapshot.
"""

from __future__ import annotations

import hashlib
import json
from decimal import Decimal
from pathlib import Path

from superclaude.cli.estimate import active_time, records, visibility
from superclaude.cli.estimate.survey import scope_of

EXTRACTOR_VERSION = "build_dataset-1/records-1"
CHECKOUT_REPO = "IronbellyOrg/IronClaude"  # the repository this checkout holds (its .dev/issues summaries are cross-checks)


class BuildError(Exception):
    """Base class of named build stops."""


class PolicyMismatch(BuildError):
    """policy.json is missing or differs from the last line of policy-hash.txt."""


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def check_policy(root):
    """Return (policy dict, policy sha256, last policy-hash.txt line); refuse on any mismatch."""
    root = Path(root)
    policy_path, hash_path = root / "policy.json", root / "policy-hash.txt"
    if not policy_path.is_file():
        raise PolicyMismatch(f"{policy_path} is missing; the build refuses to run")
    if not hash_path.is_file():
        raise PolicyMismatch(f"{hash_path} is missing; the build refuses to run")
    lines = [
        ln for ln in hash_path.read_text(encoding="utf-8").splitlines() if ln.strip()
    ]
    if not lines:
        raise PolicyMismatch(f"{hash_path} holds no line")
    actual = sha256_bytes(policy_path.read_bytes())
    if lines[-1].split(" ", 1)[0] != actual:
        raise PolicyMismatch(
            f"policy.json (sha256 {actual}) differs from the last line of policy-hash.txt; "
            "append a line with the reason for the change, then build again"
        )
    return json.loads(policy_path.read_text(encoding="utf-8")), actual, lines[-1]


def dumps(obj, order=None):
    """Deterministic compact JSON: ``order`` fixes the top-level key order, other dicts sort their keys.

    Decimals print as plain numbers; a float is an error (every number is an int or a Decimal).
    """
    if obj is None:
        return "null"
    if isinstance(obj, bool):
        return "true" if obj else "false"
    if isinstance(obj, int):
        return str(obj)
    if isinstance(obj, Decimal):
        return format(obj, "f")
    if isinstance(obj, float):
        raise BuildError(f"float in a record: {obj!r}")
    if isinstance(obj, str):
        return json.dumps(obj, ensure_ascii=False)
    if isinstance(obj, (list, tuple)):
        return "[" + ",".join(dumps(x) for x in obj) + "]"
    if isinstance(obj, dict):
        keys = order if order is not None else sorted(obj)
        return "{" + ",".join(json.dumps(k) + ":" + dumps(obj[k]) for k in keys) + "}"
    raise BuildError(f"cannot serialise {type(obj).__name__}")


def jsonl(rows, order=None):
    return "".join(dumps(r, order) + "\n" for r in rows)


def tree_hash(folder):
    """One hash over every stored page hash of a raw folder (``<relative path> <sha256>`` lines, sorted)."""
    folder = Path(folder)
    lines = sorted(
        f"{p.relative_to(folder).as_posix()[: -len('.sha256')]} {p.read_text().strip()}"
        for p in folder.rglob("*.sha256")
    )
    if not lines:
        raise BuildError(f"no stored pages under {folder}")
    return sha256_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def file_hash(path):
    path = Path(path)
    return sha256_bytes(path.read_bytes()) if path.is_file() else None


def local_sources_hash(local_hashes):
    """One digest of the hashes of the non-public sources (None when there are none).

    The committed manifest keeps no hash that names a non-public repository, but a change
    of a non-public page must still change the snapshot identifier; the digest carries no name.
    """
    if not local_hashes:
        return None
    lines = [f"{k}={v}" for k, v in sorted(local_hashes.items())]
    return sha256_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def snapshot_id(
    policy_line,
    source_hashes,
    interval_hash=None,
    registry_hash=None,
    local_hash=None,
):
    """First 12 hex characters of the SHA-256 of the policy line, source hashes, interval hash, registry hash and, when there are non-public sources, their digest."""
    parts = [
        policy_line,
        *[f"{k}={v}" for k, v in sorted(source_hashes.items())],
        f"intervals={interval_hash or 'none'}",
        f"registry={registry_hash or 'none'}",
    ]
    if (
        local_hash
    ):  # left out when empty, so an identifier of public sources only is unchanged
        parts.append(f"non-public-sources={local_hash}")
    return sha256_bytes("\n".join(parts).encode("utf-8"))[:12]


def public_rows(repo_rows):
    """The manifest rows of the committed file: the public repositories by name, then one
    row without a name that adds up all the non-public ones (their rows are in
    ``manifest-local.json``)."""
    kept = [r for r in repo_rows if r["visibility"] == visibility.PUBLIC]
    private = [r for r in repo_rows if r["visibility"] != visibility.PUBLIC]
    if not private:
        return kept
    return [
        *kept,
        {
            "repository": visibility.NON_PUBLIC_AGGREGATE,
            "visibility": visibility.NON_PUBLIC,
            "included": sum(r["included"] for r in private),
            "excluded": sum(r["excluded"] for r in private),
            "claimed_acquired_not_listed": sum(
                r["claimed_acquired_not_listed"] for r in private
            ),
        },
    ]


def run(
    root=visibility.ROOT,
    public_in=None,
    local_in=None,
    postprocess=None,
    summary_dir=".dev/issues",
    interval_path=None,
    registry_path=None,
    input_snapshot=None,
):
    """Build the pending dataset. Returns the manifest dict (public part).

    ``public_in`` / ``local_in`` are the folders holding ``survey.json`` + ``raw/`` and ``survey-local.json`` + ``raw/``
    (default: the pending folders). ``interval_path`` is the transcript interval file (its hash is a snapshot source);
    every record gets its start resolved and its active-time fields filled from it (``unavailable`` when it has no
    intervals for the record). ``postprocess(record, repo, vis)`` may fill more fields (Task 11). A rebuild reads its
    inputs from a finished snapshot and copies none of them; ``input_snapshot`` names that snapshot in the manifest,
    so the raw hashes in ``source_hashes`` can be checked against the raw folder it holds.
    """
    root = Path(root)
    policy, policy_sha, policy_line = check_policy(root)
    has_intervals = bool(interval_path) and Path(interval_path).is_file()
    intervals_by_issue = (
        active_time.load_intervals(interval_path) if has_intervals else {}
    )
    interval_path = interval_path if has_intervals else None
    public_in = Path(public_in or visibility.pending_root(visibility.PUBLIC, root))
    local_in = Path(local_in or visibility.pending_root(visibility.NON_PUBLIC, root))
    survey_path, local_survey = (
        public_in / "survey.json",
        local_in / "survey-local.json",
    )
    survey = json.loads(survey_path.read_text(encoding="utf-8"))
    # the public survey names public repositories; the non-public ones are in the local file
    in_scope, vis_of = scope_of(survey, local_survey)
    per_side = {
        visibility.PUBLIC: {"records": [], "ledger": []},
        visibility.NON_PUBLIC: {"records": [], "ledger": []},
    }
    repo_rows, source_hashes = [], {"survey.json": file_hash(survey_path)}
    local_hashes = {}  # the hashes that name a non-public repository stay in manifest-local.json
    if local_survey.is_file():
        source_hashes["survey-local.json"] = file_hash(local_survey)
    for repo in in_scope:
        vis = vis_of[repo]
        folder = (
            (public_in if vis == visibility.PUBLIC else local_in)
            / "raw"
            / repo.replace("/", "__")
        )
        numbers = records.read_survey_numbers(repo, vis, survey_path, local_survey)
        out = records.build(
            repo,
            folder,
            numbers,
            policy,
            summary_dir=summary_dir if repo == CHECKOUT_REPO else None,
        )
        for rec in out["records"]:
            active_time.apply(
                rec, intervals_by_issue.get(rec["record_key"], []), policy
            )
            if postprocess is not None:
                postprocess(rec, repo, vis)
        per_side[vis]["records"] += out["records"]
        per_side[vis]["ledger"] += out["ledger"]
        repo_rows.append(
            {
                "repository": repo,
                "visibility": vis,
                "included": out["report"]["included"],
                "excluded": out["report"]["excluded"],
                "claimed_acquired_not_listed": len(
                    out["report"]["claimed_acquired_not_listed"]
                ),
            }
        )
        hashes = source_hashes if vis == visibility.PUBLIC else local_hashes
        hashes[f"raw/{repo}"] = tree_hash(folder)
        summaries = sorted(
            f"{s['locator']} {s['content_hash']}"
            for rec in out["records"]
            for s in rec["sources"]
            if s["kind"] == "issue_summary_file"
        )
        if summaries:  # the summary files of this checkout that records.build read as a cross-check
            source_hashes[f"issue-summaries/{repo}"] = sha256_bytes(
                ("\n".join(summaries) + "\n").encode("utf-8")
            )
    included = sum(r["included"] for r in repo_rows)
    excluded = sum(r["excluded"] for r in repo_rows)
    if included + excluded == 0:
        raise records.PopulationGuardError(
            "the run holds no included and no excluded records"
        )
    interval_hash = file_hash(interval_path) if interval_path else None
    registry_hash = file_hash(registry_path) if registry_path else None
    queries = {}
    for name, folder in (("queries.json", public_in), ("queries-local.json", local_in)):
        if (folder / name).is_file():
            queries.update(json.loads((folder / name).read_text(encoding="utf-8")))
    manifest = {
        "schema_version": records.SCHEMA_VERSION,
        "snapshot_id": None,
        "extractor_version": EXTRACTOR_VERSION,
        "policy_sha256": policy_sha,
        "policy_line": policy_line,
        "gap_rule": policy["gap_rule"]["rule"],
        "idle_thresholds_seconds": policy["idle_thresholds_seconds"]["illustration"],
        "source_hashes": dict(sorted(source_hashes.items())),
        "transcript_interval_sha256": interval_hash,
        "registry_sha256": registry_hash,
        "raw_data_captured": (survey.get("read_time") or "")[:10] or None,
        "included": included,
        "excluded": excluded,
        "repositories": public_rows(repo_rows),
        "queries": {
            r: q
            for r, q in sorted(queries.items())
            if vis_of.get(r) == visibility.PUBLIC
        },
    }
    if input_snapshot:
        manifest["input_snapshot"] = input_snapshot
    pending = {
        visibility.PUBLIC: visibility.pending_root(visibility.PUBLIC, root),
        visibility.NON_PUBLIC: visibility.pending_root(visibility.NON_PUBLIC, root),
    }
    for vis, side in per_side.items():
        recs = sorted(side["records"], key=lambda r: r["record_key"])
        records.validate_dataset(recs)
        ledger = sorted(
            side["ledger"], key=lambda e: (e["record_key"], e["kind"], e["reason"])
        )
        visibility.write_record(
            vis, pending[vis] / "dataset.jsonl", jsonl(recs, records.FIELDS), root
        )
        visibility.write_record(
            vis,
            pending[vis] / "rejects.jsonl",
            jsonl(ledger, ("record_key", "kind", "reason", "detail", "locator")),
            root,
        )
    visibility.write_record(
        visibility.PUBLIC,
        pending[visibility.PUBLIC] / "manifest.json",
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        root,
    )
    local_queries = {
        r: q for r, q in sorted(queries.items()) if vis_of.get(r) != visibility.PUBLIC
    }
    visibility.write_record(
        visibility.NON_PUBLIC,
        pending[visibility.NON_PUBLIC] / "manifest-local.json",
        json.dumps(
            {
                "queries": local_queries,
                "repositories": [
                    r for r in repo_rows if r["visibility"] != visibility.PUBLIC
                ],
                "source_hashes": dict(sorted(local_hashes.items())),
            },
            indent=2,
            sort_keys=True,
        )
        + "\n",
        root,
    )
    return manifest


def finalize(root=visibility.ROOT):
    """Compute the snapshot identifier, write it into the manifests and move both pending roots to folders named by it."""
    root = Path(root)
    public_pending = visibility.pending_root(visibility.PUBLIC, root)
    local_pending = visibility.pending_root(visibility.NON_PUBLIC, root)
    manifest = json.loads(
        (public_pending / "manifest.json").read_text(encoding="utf-8")
    )
    local_path = local_pending / "manifest-local.json"
    local = (
        json.loads(local_path.read_text(encoding="utf-8"))
        if local_path.is_file()
        else None
    )
    sid = snapshot_id(
        manifest["policy_line"],
        manifest["source_hashes"],
        manifest["transcript_interval_sha256"],
        manifest["registry_sha256"],
        local_sources_hash((local or {}).get("source_hashes")),
    )
    manifest["snapshot_id"] = sid
    visibility.write_record(
        visibility.PUBLIC,
        public_pending / "manifest.json",
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        root,
    )
    if local is not None:
        local["snapshot_id"] = sid
        visibility.write_record(
            visibility.NON_PUBLIC,
            local_path,
            json.dumps(local, indent=2, sort_keys=True) + "\n",
            root,
        )
    visibility.finalize(sid, root)
    return sid


if __name__ == "__main__":
    from superclaude.cli.dev_submodule import guard

    with guard():
        interval = (
            visibility.pending_root(visibility.NON_PUBLIC, visibility.ROOT)
            / "transcript-intervals.jsonl"
        )
        result = run(interval_path=interval)
        print(
            f"included {result['included']}, excluded {result['excluded']}; manifest policy {result['policy_sha256'][:12]}"
        )
        print(f"snapshot {finalize()}")
