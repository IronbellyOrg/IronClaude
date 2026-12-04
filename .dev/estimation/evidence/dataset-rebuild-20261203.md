# Dataset rebuild of 3 Dec 2026: refused

Status: the rebuild was refused. No new snapshot exists. Nothing was worked around.

## Command

`uv run superclaude estimate rebuild 4af79006e845 --rescan-transcripts` (run from the repository root, 3 Dec 2026, about 20:49 UTC).

## Refusal text (verbatim)

```
superclaude.cli.estimate.rebuild.RebuildError: the inputs read for the rebuild differ from the hashes of the first snapshot
```

The refusal is `rebuild.py:163-166`. The half-written pending folders were removed by the code (`rebuild.py:167-172`); `.dev/estimation/dataset/` still holds only `4af79006e845` and `4ee616f7a807`, and `git status --short .dev/estimation` shows only the two Task 1 policy files.

## Which input differs

A read-only diagnostic (a copy of the same call with a wrapper that prints each hash; script `/tmp/ironclaude-impl/diag_rebuild.py`, not kept in the repository) compared the hashes of the rebuild's inputs with `source_hashes` of `.dev/estimation/dataset/4af79006e845/manifest.json`:

| Input | First snapshot | This run |
|---|---|---|
| `survey.json` | `748f2ce2aff4` | same |
| `raw/IronbellyOrg/IronClaude` | `966c00563dff` | same |
| `issue-summaries/IronbellyOrg/IronClaude` | `7df0f3cafc4a` | same (all 8 summary files hash as recorded) |
| `survey-local.json` (in `.dev/estimation/local/4af79006e845/`, git-ignored) | `1ae0fc77fb53` | `118de318d600` **differs** |
| `transcript_interval_sha256` | `46db00f5b1d7` | `88fdfae1f47d` (expected: a rescan is meant to change it; not the cause) |

The raw hashes of the non-public folders in `manifest-local.json` were not the cause: the refusal needs only the one differing file above.

## Probable cause (not proven)

`survey-local.json` was last written on 2026-12-01 08:32:38 UTC, in the same second as the committed `survey.json` and the manifests. Commit `6e3cad939` (1 Dec 2026, "remove non-public repositories from every committed file (issue 721)") moved the named non-public rows out of the committed survey into this local file and rewrote the manifests. The committed manifest of `4af79006e845` still records the hash `1ae0fc77fb53` for the local file, the file on disk now hashes to `118de318d600`, so the manifest and the file disagree. The old content of the local file is not stored anywhere, so the difference cannot be inspected.

## What was not done

- The first snapshot, its manifests and `survey-local.json` were not touched.
- No coverage counts exist: the counts asked for (complete, partial, unavailable for public, non-public and all records) need the new `dataset.jsonl`, which was never written. The old counts stay those of `4ee616f7a807`: 7, 16 and 32 of its 55 public records.
- `transcript-coverage.json` of a new run does not exist either.

## Fresh build

The owner's coordinator decided on 3 Dec 2026 that a fresh build over the same raw pages is allowed. The refusal record above is kept as it was written (its "No coverage counts exist" line was true when written and is replaced by the counts below). The first snapshot, its manifests and `survey-local.json` were not edited.

The `build-dataset` command of the CLI calls the same `build_dataset.run` but passes no registry hook, so its snapshot would carry no `subsystems` and `estimate build-table` would refuse it (`estimate_table.py:93-96`). The script below therefore does what `rebuild.rebuild` does (`rebuild.py:97-175`) minus its comparison of input hashes. It reads the survey files and raw pages of the first snapshot in place and scans every session log under `~/.claude/projects/` again.

Command: `uv run python -I ./artifacts/fresh-build.py` of the plan package (`.dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py`), run from the repository root, 3 Dec 2026 about 21:00 UTC. It exited 0 and printed `new snapshot 941292874988; included 62, excluded 229`. It printed no refusal and no skipped-input message.

New snapshot: `941292874988` (`.dev/estimation/dataset/941292874988/`, with `.dev/estimation/local/941292874988/`, git-ignored). Its manifest names `4af79006e845` as `input_snapshot` because the raw pages are read from there (the script passes `input_snapshot="4af79006e845"`, as the plan text prescribes; no acceptance check depends on it).

### Script text

```python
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
```

### Counts (generated by a `uv run python -I` call over the new `dataset.jsonl` files; output pasted unedited)

The script was kept at `/tmp/ironclaude-impl/counts.py`; it reads `dataset.jsonl` and `manifest.json` of the new snapshot, the transcript coverage file, and the old public records of `4ee616f7a807` for the comparison line. It prints no repository name.

```text
snapshot 941292874988 input_snapshot 4af79006e845
public records 55 manifest included 55 {'complete': 7, 'partial': 16, 'unavailable': 32}
non-public records 7 manifest included 7 {'complete': 0, 'partial': 1, 'unavailable': 6}
all records 62 manifest included 62 {'complete': 7, 'partial': 17, 'unavailable': 38}
old snapshot 4ee616f7a807 public records 55 {'complete': 7, 'partial': 16, 'unavailable': 32}
transcript_files now 394 first snapshot 311
subagent_files now 5641 first snapshot 2919
intervals now 324805 first snapshot 176501
issues_with_attributed_sessions now 57 first snapshot 40
oldest_transcript_timestamp now 2026-04-23T23:48:37.970000+00:00 first snapshot 2026-04-23T23:48:37.970000+00:00
repository names that matched more than one repository: 1 (first snapshot: 0 )
policy_sha256 equals last policy-hash.txt line: True registry_sha256 non-null: True
```

### What the numbers say

- Public records: 55 included; `complete` 7, `partial` 16, `unavailable` 32. These are the same three counts as the old snapshot `4ee616f7a807` (7, 16, 32).
- Non-public records (bare counts, no repository named): 7 included; `complete` 0, `partial` 1, `unavailable` 6.
- All records: 62 included (55 public and 7 non-public, as in the old manifest); `complete` 7, `partial` 17, `unavailable` 38.
- The scan read more logs than the first one: 394 main session logs (311 before), 5641 subagent logs (2919 before), 324,805 intervals (176,501 before), 57 issues with an attributed session (40 before). The oldest transcript timestamp did not move (2026-04-23).
- A field-by-field comparison of the 55 public records of the new snapshot with those of `4ee616f7a807` (`/tmp/ironclaude-impl/cmp.py`, same `record_key` set) found 0 records with a changed coverage class, 0 with changed active hours, and 0 with any other changed field outside the hours and sources. The added logs therefore changed no public record. Why: not established here. The record set is the survey of 30 Nov 2026, so claims made since then are not in it. By file time the oldest main log on disk is dated 10 Nov 2026, so logs of older work may no longer exist; that is a reading of the file dates, not a checked cause for any record.
- One repository name now matches more than one repository in the scan (the coverage file lists it as ambiguous; it was 0 before). It is not named here because it may be non-public.

## Decision (issue 1183)

Recorded on 2026-12-04, from the owner's answer to the coordinator in chat.

- **The refusal is the guard working as designed.** The rebuild compares the hashes of its inputs with the hashes the first snapshot's committed manifest records (`src/superclaude/cli/estimate/rebuild.py`, lines 145 to 166) and refuses when they differ. Exactly one input differs: the git-ignored `survey-local.json` no longer hashes to the value the manifest records (see "Which input differs" above). The code, its message and its tests are not changed.
- **The cause is a hypothesis, not proven.** Commit `6e3cad939` rewrote the local file on 2026-12-01 (see "Probable cause" above), but the old content of the file is not stored anywhere, so the difference cannot be inspected.
- **The owner's decision (2026-12-04).** The cause is to be investigated as separate work, which the coordinator authorizes and files; it is not done in issue 1183. Until that investigation concludes, snapshot `941292874988` is the dataset of record, a rebuild of `4af79006e845` keeps refusing, and the fresh build described under "Fresh build" above is the supported way to make a new snapshot.
