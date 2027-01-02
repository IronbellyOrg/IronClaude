"""Rebuild a finished snapshot with the draft subsystem registry so every record carries ``subsystems`` (no network).

Run from the repository root: ``uv run superclaude estimate rebuild <first snapshot id> [--rescan-transcripts] [--projects <folder>]``.

The rebuild reads raw pages, the survey files and, without ``--rescan-transcripts``, the transcript interval file from the
folders of the first snapshot (``dataset/<id>/`` and ``local/<id>/``), runs no acquisition, writes the rebuilt records into the pending folders,
computes the new identifier (the registry hash is one of its inputs), finalizes so the new records sit under it, and runs
the table on the new snapshot. It copies none of its inputs: the new manifest names the first snapshot in
``input_snapshot`` and holds the same raw hashes, so the 69 MB raw folder stays in one place. The first snapshot is never
written to. With ``--rescan-transcripts`` the session transcripts are scanned again and the new interval file replaces the
first snapshot's; every other input hash must still equal the first snapshot's (see ``rebuild``).
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

from superclaude.cli.estimate import (
    acquire,
    build_dataset,
    classify_paths,
    survey,
    table,
    transcripts,
    visibility,
)


class RebuildError(build_dataset.BuildError):
    """A rebuild that stops before it publishes anything."""


def raw_folder(repo, vis, public_in, local_in):
    return (
        (Path(public_in) if vis == visibility.PUBLIC else Path(local_in))
        / "raw"
        / repo.replace("/", "__")
    )


def issue_labels(folder):
    """``{issue number: [label names]}`` of the stored issue pages of one repository."""
    out = {}
    for issue in acquire.load_pages(folder, "issues"):
        if "pull_request" not in issue:
            out[issue["number"]] = [
                lab["name"] if isinstance(lab, dict) else lab
                for lab in issue.get("labels") or []
            ]
    return out


def truncated_pull_requests(folder):
    """``{pull request number: files_truncated}`` from the stored index of one repository."""
    index = acquire.load_pages(folder, "index")[0]
    return {
        int(n): bool(v["files_truncated"]) for n, v in index["pull_requests"].items()
    }


def declared_file_counts(folder):
    """``{pull request number: changed_files}`` of the stored index (None when not stored)."""
    index = acquire.load_pages(folder, "index")[0]
    return {int(n): v.get("changed_files") for n, v in index["pull_requests"].items()}


def make_postprocess(registry, public_in, local_in):
    """The ``postprocess(record, repo, vis)`` hook that fills ``subsystems`` with the result of ``classify_paths``."""
    cache = {}

    def inputs(repo, vis):
        if repo not in cache:
            folder = raw_folder(repo, vis, public_in, local_in)
            cache[repo] = (
                issue_labels(folder),
                truncated_pull_requests(folder),
                declared_file_counts(folder),
            )
        return cache[repo]

    def fill(rec, repo, vis):
        labels, truncated, declared = inputs(repo, vis)
        prs = [
            {
                "number": p["number"],
                "paths": p["changed_paths"],
                "files_truncated": truncated.get(p["number"], False),
                "changed_files": declared.get(p["number"]),
            }
            for p in rec["merged_prs"]
        ]
        rec["subsystems"] = classify_paths.classify_change(
            prs, registry, labels.get(rec["issue_number"], [])
        )

    return fill


def rebuild(
    first_id,
    root=visibility.ROOT,
    registry_path=None,
    summary_dir=".dev/issues",
    projects=None,
):
    """Rebuild snapshot ``first_id`` with the registry; return the new snapshot identifier.

    With ``projects`` (a folder of session transcripts) the transcripts are scanned again for the repositories of the
    first snapshot's surveys and the new interval file replaces the one of the first snapshot; the raw-input hashes
    must still equal the first snapshot's, only the interval hash may differ. Without it nothing changes.
    """
    root = Path(root)
    public_in, local_in = root / "dataset" / first_id, root / "local" / first_id
    if (
        not (public_in / "manifest.json").is_file()
        or not (public_in / "survey.json").is_file()
    ):
        raise RebuildError(
            f"{public_in} is not a finished snapshot (manifest.json or survey.json missing)"
        )
    for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
        if visibility.pending_root(side, root).exists():
            raise RebuildError(
                f"{visibility.pending_root(side, root)} exists; a rebuild never overwrites a pending folder"
            )
    registry_path = Path(registry_path or root / "subsystems.json")
    registry = classify_paths.load_registry(registry_path)
    first = json.loads((public_in / "manifest.json").read_text(encoding="utf-8"))
    interval = local_in / "transcript-intervals.jsonl"
    try:
        if projects is not None:
            if not Path(projects).is_dir():
                raise RebuildError(f"{projects} is not a folder of session transcripts")
            # the public survey names the public repositories; the non-public ones are in the local file
            repos, _ = survey.scope_of(
                json.loads((public_in / "survey.json").read_text(encoding="utf-8")),
                local_in / "survey-local.json",
            )
            transcripts.scan_and_write(root, projects, repos)
            interval = (
                visibility.pending_root(visibility.NON_PUBLIC, root)
                / "transcript-intervals.jsonl"
            )
        manifest = build_dataset.run(
            root,
            public_in=public_in,
            local_in=local_in,
            postprocess=make_postprocess(registry, public_in, local_in),
            summary_dir=summary_dir,
            interval_path=interval,
            registry_path=registry_path,
            input_snapshot=first_id,
        )
        same = manifest["source_hashes"] == first["source_hashes"] and (
            projects is not None  # a rescan is meant to change the interval file
            or manifest["transcript_interval_sha256"]
            == first["transcript_interval_sha256"]
        )
        # the hashes of the non-public raw folders are in manifest-local.json, never committed
        first_local = local_in / "manifest-local.json"
        new_local = (
            visibility.pending_root(visibility.NON_PUBLIC, root) / "manifest-local.json"
        )
        if first_local.is_file() and new_local.is_file():
            before = json.loads(first_local.read_text(encoding="utf-8")).get(
                "source_hashes"
            )
            after = json.loads(new_local.read_text(encoding="utf-8")).get(
                "source_hashes"
            )
            same = same and (before is None or before == after)
        if not same:
            raise RebuildError(
                "the inputs read for the rebuild differ from the hashes of the first snapshot"
            )
        sid = build_dataset.finalize(root)
    except (
        BaseException
    ):  # nothing is published: remove the half-written pending folders this call made
        for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
            shutil.rmtree(visibility.pending_root(side, root), ignore_errors=True)
        raise
    table.run(root / "dataset" / sid)
    return sid


if __name__ == "__main__":
    from superclaude.cli.dev_submodule import guard

    with guard():
        if len(sys.argv) != 2:
            sys.exit("usage: rebuild.py <first snapshot id>")
        print(f"new snapshot {rebuild(sys.argv[1])}")
