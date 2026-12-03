review: 1 of 3

# Review of the plan TASK-WF-finishIssue721Th-20261203-202429 after Task 3 was run

This report is written by the coordinator session (not by a reflect run). It records the one defect that running the plan exposed, so that the plan is repaired on a copy by the `--revise` route of `/sc:workflow`. The owner's coordinator approved the repair in chat on 3 Dec 2026: "Yes, allow the fresh build. Revise the plan so Task 3 uses `superclaude estimate build-dataset` over the same raw pages with the rescanned session logs, drop the check that the new snapshot names 4af79006e845, and keep the refusal record you wrote. Do not edit the first snapshot's manifest or any committed provenance."

Evidence: `.dev/estimation/evidence/dataset-rebuild-20261203.md` holds the refusal text of the real run and the hash table.

## Blocking findings

Blocking (Missing): F1. Task 3 tells the executor to run `uv run superclaude estimate rebuild 4af79006e845 --rescan-transcripts`. An implementer who follows the text builds nothing, because the command is refused with `RebuildError: the inputs read for the rebuild differ from the hashes of the first snapshot` (the manifest of `4af79006e845` records the hash `1ae0fc77fb53` for `survey-local.json`, the file on disk hashes to `118de318d600`), and the plan's own text forbids working around the refusal. Every later task (4 to 9) needs the new snapshot, so the plan cannot be completed as written.

Blocking (Decision): F2. Acceptance criterion 1 of Task 3 requires the new manifest to name `4af79006e845` as `input_snapshot`. The fresh build the owner's coordinator approved is not a `rebuild` of that snapshot, so the owner dropped this check; a check that the approved build is not required to pass is an unpassable or misleading acceptance check.

## Required repair (exact edits; nothing else in the plan changes)

The coordinator's facts for the edits: `superclaude estimate build-dataset` as a CLI command reads the pending folders and passes no subsystem registry hook, so its snapshot would have no `subsystems` and no `registry_sha256` and `estimate build-table` would refuse it (`estimate_table.py:93-96`). The approved fresh build therefore calls the same function `build_dataset.run` that the command calls, with the registry hook `rebuild.make_postprocess`, reading the first snapshot's survey files and raw pages in place (copying none), as `rebuild.rebuild` does at `rebuild.py:97-175` but without its comparison of the input hashes.

Edit E1 (finding F1). In the body of Task 3, replace the text

`Run \`uv run superclaude estimate rebuild 4af79006e845 --rescan-transcripts\` from the repository root. The first snapshot is`

with

`The command \`uv run superclaude estimate rebuild 4af79006e845 --rescan-transcripts\` was run once on 3 Dec 2026 and is refused with \`RebuildError\`: the first snapshot's manifest records the hash \`1ae0fc77fb53\` for \`survey-local.json\` and the file on disk hashes to \`118de318d600\`. That refusal is already recorded in \`.dev/estimation/evidence/dataset-rebuild-20261203.md\` and stays there unchanged; the first snapshot, its manifests and \`survey-local.json\` are never edited. The owner's coordinator decided on 3 Dec 2026 that a fresh build over the same raw pages is allowed. Write \`./artifacts/fresh-build.py\` (a short script, run with \`uv run python -I\` from the repository root) that does what \`rebuild.rebuild\` does (\`rebuild.py:97-175\`) minus its comparison of input hashes: it reads \`survey.json\`, \`survey-local.json\` and the raw folders from \`.dev/estimation/dataset/4af79006e845/\` and \`.dev/estimation/local/4af79006e845/\` in place; scans \`~/.claude/projects/\` with \`transcripts.scan_and_write(root, projects, repos)\` (\`repos\` from \`survey.scope_of\`, as \`rebuild.py:126-130\`); calls \`build_dataset.run\` with \`postprocess=rebuild.make_postprocess(registry, public_in, local_in)\`, the pending non-public \`transcript-intervals.jsonl\` as \`interval_path\`, \`registry_path\` of \`.dev/estimation/subsystems.json\` and \`input_snapshot="4af79006e845"\`; then calls \`build_dataset.finalize(root)\` and \`table.run\` on the new snapshot folder; and on any exception removes both pending folders (\`visibility.pending_root\`) and re-raises. (The \`build-dataset\` command of the CLI calls the same \`build_dataset.run\` without the registry hook, so its snapshot would carry no \`subsystems\` and \`estimate build-table\` would refuse it.) Run the script once. The first snapshot is`

Edit E2 (finding F1). In the body of Task 3, replace the text

`The rebuild is refused with \`RebuildError\` when an input it hashes differs from the first snapshot (among them the issue summaries it reads, \`build_dataset.py:239-248\`, \`rebuild.py:121-142\`): in that case stop, write the refusal text into \`.dev/estimation/evidence/dataset-rebuild-20261203.md\` with the names of the files that differ, and do not work around it. Write \`.dev/estimation/evidence/dataset-rebuild-20261203.md\` with: the new snapshot id;`

with

`If the script raises, stop, add its error text to \`.dev/estimation/evidence/dataset-rebuild-20261203.md\` below the existing record, and do not work around it. Append to \`.dev/estimation/evidence/dataset-rebuild-20261203.md\` (below the existing refusal record, which stays as it is) a section \`## Fresh build\` with: the text of \`./artifacts/fresh-build.py\`; the new snapshot id;`

Edit E3 (finding F2). In the first bullet of the acceptance criteria of Task 3, replace the text

`, and its \`manifest.json\` names \`4af79006e845\` as \`input_snapshot\`.`

with

`, and its \`manifest.json\` carries a \`policy_sha256\` equal to the first token of the last line of \`.dev/estimation/policy-hash.txt\` and a non-null \`registry_sha256\`.`

Edit E4 (finding F2). In the second bullet of the acceptance criteria of Task 3, replace the text

`- \`.dev/estimation/evidence/dataset-rebuild-20261203.md\` states the three coverage counts`

with

`- \`.dev/estimation/evidence/dataset-rebuild-20261203.md\` still begins with its refusal record (the heading \`# Dataset rebuild of 3 Dec 2026: refused\`) and states the three coverage counts`

## Medium and Note findings

None are reported; no text is to be changed for them.

## Coverage

Only Task 3 was looked at: it is the task that was run. Tasks 1 and 2 are done and reviewed; Tasks 4 to 9 take the new snapshot id from Task 3 and need no text change.

finding_counts: {blocking: 2, label_high: 0, medium: 0, note: 0}

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "Run `uv run superclaude estimate rebuild 4af79006e845 --rescan-transcripts` from the repository root.", "refs": ["Task 3", "estimate_table.py:93"], "claim": "The command Task 3 prescribes is refused with RebuildError (survey-local.json hash differs from the first manifest) and the plan forbids a workaround, so no new snapshot can exist and Tasks 4 to 9 cannot run."}
{"id": "F2", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "and its `manifest.json` names `4af79006e845` as `input_snapshot`", "refs": ["Task 3"], "claim": "The first acceptance bullet requires a check that the approved fresh build is not required to satisfy; it must be replaced by checks the fresh build can pass."}
```
