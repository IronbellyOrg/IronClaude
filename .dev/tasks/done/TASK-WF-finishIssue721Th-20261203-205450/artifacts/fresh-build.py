"""Fresh dataset build over the raw pages of the first snapshot and a new scan of the session logs.

Does what ``rebuild.rebuild`` does (rebuild.py:97-175) minus its comparison of the input hashes with the first snapshot.
Run from the repository root: ``uv run python -I <this file>``. Nothing in the first snapshot is written to.
"""

import json
import shutil
from pathlib import Path

from superclaude.cli.estimate import (
    build_dataset,
    classify_paths,
    rebuild,
    survey,
    table,
    transcripts,
    visibility,
)

FIRST = "4af79006e845"
root = visibility.ROOT
public_in, local_in = root / "dataset" / FIRST, root / "local" / FIRST
for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
    if visibility.pending_root(side, root).exists():
        raise SystemExit(f"{visibility.pending_root(side, root)} exists; not overwriting")
registry_path = root / "subsystems.json"
registry = classify_paths.load_registry(registry_path)
try:
    repos, _ = survey.scope_of(
        json.loads((public_in / "survey.json").read_text(encoding="utf-8")),
        local_in / "survey-local.json",
    )
    transcripts.scan_and_write(root, transcripts.PROJECTS, repos)
    interval = (
        visibility.pending_root(visibility.NON_PUBLIC, root)
        / "transcript-intervals.jsonl"
    )
    manifest = build_dataset.run(
        root,
        public_in=public_in,
        local_in=local_in,
        postprocess=rebuild.make_postprocess(registry, public_in, local_in),
        interval_path=interval,
        registry_path=registry_path,
        input_snapshot=FIRST,
    )
except BaseException:  # nothing is published: remove the half-written pending folders
    for side in (visibility.PUBLIC, visibility.NON_PUBLIC):
        shutil.rmtree(visibility.pending_root(side, root), ignore_errors=True)
    raise
sid = build_dataset.finalize(root)
table.run(root / "dataset" / sid)
print(f"new snapshot {sid}; included {manifest['included']}, excluded {manifest['excluded']}")
